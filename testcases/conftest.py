import pytest
from common.requests_util import RequestsUtil

@pytest.fixture(scope="function")
def pre_login(base_url):
    url = "/user/login"
    data = {
        "user": "username",
        "pass": "password",
        "act": 1
    }
    reqs = RequestsUtil()
    reqs.send_request("post", url, data=data, base_url=base_url)
    return reqs