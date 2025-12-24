import allure
import pytest

from api.user_api import UserApi
from common.api_executor import ApiExecutor
from common.assert_util import AssertUtil
from common.models_util import verify_model
from common.yaml_util import read_yaml, read_config


# @pytest.mark.skip
@pytest.mark.run(order=3)
class TestIdentify:
    @pytest.mark.parametrize("case_info", read_yaml("identify_data.yaml"))
    def test_identify(self, case_info):
        allure.dynamic.epic(case_info["epic"])
        allure.dynamic.feature(case_info["feature"])
        allure.dynamic.story(case_info["story"])
        allure.dynamic.title(case_info["title"])
        case_info = ApiExecutor().replace(case_info)
        data_obj = verify_model(case_info)
        base_url = read_config()["base_url"]["identify"]
        response = UserApi().identify(data_obj.request, base_url)
        for assert_type, assertion in data_obj.validator.items():
            AssertUtil().validate(response, assert_type, assertion)