import allure
import pytest
from api.user_api import UserApi
from common.models_util import verify_model
from common.yaml_util import read_yaml
from common.assert_util import AssertUtil
from common.api_executor import ApiExecutor

# @pytest.mark.skip
@pytest.mark.run(order=1)
class TestLogin:
    @pytest.mark.parametrize("case_info", read_yaml("login_data.yaml"))
    def test_login(self, case_info, base_url):
        allure.dynamic.epic(case_info["epic"])
        allure.dynamic.feature(case_info["feature"])
        allure.dynamic.story(case_info["story"])
        allure.dynamic.title(case_info["title"])
        case_info = ApiExecutor().replace(case_info)
        data_obj = verify_model(case_info)
        response = UserApi().login(data_obj.request, base_url)
        if data_obj.extract:
            for value_name, rules in data_obj.extract.items():
                ApiExecutor().extract(response, value_name, *rules)
        for assert_type, assertion in data_obj.validator.items():
            AssertUtil().validate(response, assert_type, assertion)