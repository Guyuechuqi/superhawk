import logging

from pydantic import BaseModel, field_validator, Field
from typing import Optional, Dict, Any, Literal

class RequestModel(BaseModel):
    method: Literal['get', 'post', 'put', 'delete', 'patch']
    url: str
    params: Optional[Dict[str, Any]] = None
    data: Optional[Dict[str, Any]] = None
    # json: Optional[Dict[str, Any]] = None UserWarning: Field name "json" in "RequestModel" shadows an attribute in parent "BaseModel"
    files: Optional[Dict[str, Any]] = None
    headers: Optional[Dict[str, Any]] = None

    # 验证器：自动将 method 转换为小写（以防 yaml 写成 GET）
    @field_validator('method', mode='before')
    def normalize_method(cls, v):
        return v.lower() if isinstance(v, str) else v

class CaseModel(BaseModel):
    epic: str = Field(..., description="项目名称")
    feature: str = Field(..., description="模块名称")
    story: str = Field(..., description="子功能名称")
    title: str = Field(..., description="用例标题")
    # 嵌套 RequestModel
    request: RequestModel

    # extract 和 validate 在 YAML 中是 null，所以这里必须允许 None
    extract: Optional[Any] = None
    validator: Optional[Any] = None

def verify_model(case_info):
    try:
        # 数据校验+清洗
        logging.info(f"对数据进行校验、清洗：{case_info}")
        case_obj = CaseModel(**case_info)
        case_obj.request = case_obj.request.model_dump(exclude_none=True)
        return case_obj
    except Exception as e:
        logging.error(f"测试数据格式错误：{case_info}: {e}")
        raise e