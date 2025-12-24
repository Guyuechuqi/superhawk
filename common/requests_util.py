import logging

import requests
from pathlib import Path
from config.path import DATA_PATH


class RequestsUtil:
    def __init__(self):
        self.session = requests.Session()

    def send_request(self, method, url, params=None, data=None, json=None, files=None, headers=None, **kwargs):
        """

        :param method: 请求方法
        :param url: 请求路径
        :param params: 查询参数，常用于get请求，拼接在url后面 url?key=value&key=value&key=value
        :param data: 表单参数，content-type=application/x-www-form-urlencoded，本质上是字符串采用url编码，数据放在请求体中
        :param json: json参数，content-type=application/json，支持多种数据类型，utf-8编码，数据放在请求体中
        :param files: 文件上传，content-type=multipart/form-data，用于上传文件
        :param headers: 请求头
        :param kwargs: 其他参数
        :return: 返回响应体
        """
        method = str(method).lower()
        try:
            # 需从kwargs中 提取并移除 base_url，防止污染后续传给 requests 的参数
            base_url = kwargs.pop('base_url', None)
            logging.info(f"向{base_url + url}发送{method}请求，请求参数为params={params}，data={data}，json={json}，files={files}")
            if files is not None:
                for key, value in files.items():
                    path = DATA_PATH / value
                    files[key] = open(path, "rb")

            response = self.session.request(
                method=method,
                url=base_url + url,
                params=params,
                data=data,
                json=json,
                files=files,
                headers=headers,
                **kwargs
            )
            return response
        except Exception as e:
            logging.error(f"向{base_url + url}发送{method}请求失败：{e}")
            raise e