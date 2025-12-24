import logging

import jsonpath
from requests import Response


class AssertUtil:
    def validate(self, resp: Response, assert_type: str, assertion: dict):
        """
        :param resp: requests.Response 响应对象
        :param assert_type: 断言类型 equals contains etc.
        :param assertion: YAML中的断言字典 {"msg": [key, expect_value]}
        """
        """
          validator:
            equals:
              "断言状态码为200": [status_code, 200]
            contains:
              "断言包含name": [json, name]
        """
        for msg, rules in assertion.items():
            extract_rule, expect_value = rules[0], rules[1]
            # 获取实际值
            actual_value = self._get_actual_value(resp, extract_rule)

            # 断言
            try:
                logging.info(f"正在进行断言：{msg}，期望值：{expect_value}")
                self._do_assert(assert_type, actual_value, expect_value, msg)
            except AssertionError as e:
                logging.error(f"断言失败：{e}")
                raise e


    def _get_actual_value(self, resp: Response, rule: str):
        if rule == "status_code":
            return resp.status_code

        if hasattr(resp, rule):
            return getattr(resp, rule)

        if rule.startswith("$"):
            try:
                json_data = resp.json()
                match = jsonpath.jsonpath(json_data, rule)
                if match:
                    return match[0]
                else:
                    raise AssertionError(f"JSONPath extraction failed for: {rule}")
            except Exception as e:
                raise AssertionError(f"Failed to extract JSON data using {rule}. Error: {e}")

        return resp.text

    def _do_assert(self, assert_type, actual, expect, msg: str):
        match assert_type:
            case "equals":
                assert actual == expect, msg
            case "contains":
                assert expect in actual, msg