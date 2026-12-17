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

def validation_error_json(errors: dict):
    first_key = next(iter(errors))
    if first_key is not None:
        msg = errors.get(first_key)[0]
    else:
        msg = ""
    return json(Response(code=HttpCode.VALIDATION_ERROR, message=msg, data=errors))

# 基础消息响应
def message(code: HttpCode, msg: str = ""):
    return json(Response(code=code, message=msg, data={}))


def success_message(msg: str = ""):
    return json(Response(code=HttpCode.SUCCESS, message=msg))

def error_message(msg: str):
    return json(Response(code=HttpCode.FAIL, message=msg))