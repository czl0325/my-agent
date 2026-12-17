import os
from dataclasses import asdict

from flask import Response as FlaskResponse
from flask import jsonify, request
from openai import OpenAI, OpenAIError
from werkzeug.datastructures import MultiDict

from internal.schema.app_schema import CompletionReq
from pkg.response import Response, HttpCode
from response import success_json, error_json


def to_flask_response(result: Response) -> tuple[FlaskResponse, int]:
    """将项目自定义 Response 转换为 Flask 可返回的 JSON 响应。

    Args:
        result: 项目自定义的统一响应对象。

    Returns:
        Flask JSON 响应及 HTTP 状态码。
    """
    status_code = int(result.code.value.split(" ", maxsplit=1)[0])
    return jsonify(asdict(result)), status_code


OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://127.0.0.1:11434/v1")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "qwen3:8b")

# Ollama 的 OpenAI 兼容接口不校验 API Key，但 OpenAI SDK 要求提供非空字符串。
client = OpenAI(
    api_key=os.getenv("OLLAMA_API_KEY", "ollama"),
    base_url=OLLAMA_BASE_URL,
    timeout=60.0,
)


class AppHandler:
    def ping(self):
        return "pong"

    def completion(self) -> tuple[FlaskResponse, int]:
        """调用本地 Ollama 模型，并返回用户问题对应的回复。"""
        payload = request.get_json(silent=True)
        form = CompletionReq(
            MultiDict(payload),
            meta={"csrf": False},
        )
        if not form.validate():
            return error_json("参数校验失败")

        query = form.query.data

        try:
            completion = client.chat.completions.create(
                model=OLLAMA_MODEL,
                messages=[
                    {
                        "role": "system",
                        "content": "你是一个聊天机器人，请根据用户输入回复对应的消息。",
                    },
                    {"role": "user", "content": query},
                ],
                temperature=0.7,
            )
        except OpenAIError:
            # 不直接把上游异常细节暴露给调用方，避免泄露本地服务信息。
            return to_flask_response(Response(code=HttpCode.FAIL, message="模型调用失败"))

        content = completion.choices[0].message.content
        if not content:
            return error_json("模型未返回文本内容")

        return success_json({"content": content})
