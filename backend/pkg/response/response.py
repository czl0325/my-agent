from dataclasses import dataclass, field
from typing import Any

from .http_code import HttpCode
from flask import jsonify


@dataclass
class Response:
    code: HttpCode = HttpCode.SUCCESS
    message: str = ""
    data: Any = field(default_factory=dict)

def json(data: Response):
    return jsonify(data), 200

def success_json(data: Any):
    return json(Response(code=HttpCode.SUCCESS, message="OK", data=data))

def error_json(msg: str):
    return json(Response(code=HttpCode.FAIL, message=msg))

def validation_error_json(errors: dict | None = None):
    """构造参数校验失败响应，兼容空的 errors 字典。

    Args:
        errors: 表单或请求参数校验错误，格式为 ``{字段名: [错误信息, ...]}``。

    Returns:
        Flask JSON 响应及 HTTP 状态码。
    """
    errors = errors or {}
    first_messages = next(iter(errors.values()), [])
    msg = first_messages[0] if first_messages else "参数校验失败"
    return json(Response(code=HttpCode.VALIDATION_ERROR, message=msg, data=errors))

# 基础消息响应
def message(code: HttpCode, msg: str = ""):
    return json(Response(code=code, message=msg, data={}))


def success_message(msg: str = ""):
    return json(Response(code=HttpCode.SUCCESS, message=msg))

def error_message(msg: str):
    return json(Response(code=HttpCode.FAIL, message=msg))