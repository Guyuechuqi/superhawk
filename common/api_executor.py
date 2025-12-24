import json
import logging
import re, jsonpath
from string import Template

import yaml

from common.hot_load import HotLoad
from common.yaml_util import write_yaml, read_yaml


class ApiExecutor:
    def extract(self, resp, value_name, method, expr, index):
        if method == "json":
            match = jsonpath.jsonpath(resp.json(), expr)
        else:
            content = getattr(resp, method)
            match = re.findall(expr, content)
        if match:
            logging.info(f"提取到变量{value_name}的值为{match[index]}")
            write_yaml("extract_data.yaml", {value_name: match[index]})

    def replace(self, case_info):
        case_str = json.dumps(case_info, ensure_ascii=False)
        mid = read_yaml("extract_data.yaml")
        temp = Template(case_str).safe_substitute(mid)
        pattern = r"\$\{(.*?)\((.*?)\)\}"
        match = re.findall(pattern, temp)
        if match:
            hot_load = HotLoad()
            for func in match:
                value = getattr(hot_load, func[0])(*func[1].split(","))
                temp.replace("${" + func[0] + "(" + func[1] + ")" + "}", value)
        return json.loads(temp)
