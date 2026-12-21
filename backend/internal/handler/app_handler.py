import os
import uuid
from dataclasses import dataclass

from flask import Response as FlaskResponse
from injector import inject
from openai import OpenAI, OpenAIError
from internal.service.app_service import AppService
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser


from internal.schema.app_schema import CompletionReq
from pkg.response import error_json, success_json, validation_error_json

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://127.0.0.1:11434/v1")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "qwen3:8b")

# Ollama 的 OpenAI 兼容接口不校验 API Key，但 OpenAI SDK 要求提供非空字符串。
client = OpenAI(
    api_key=os.getenv("OLLAMA_API_KEY", "ollama"),
    base_url=OLLAMA_BASE_URL,
    timeout=60.0,
)


@inject
@dataclass
class AppHandler:
    app_service: AppService
    def ping(self):
        return "pong"

    def create_app(self):
        app = self.app_service.create_app()
        return success_json({"name": app.name})

    def get_app(self, id: uuid.UUID):
        app = self.app_service.get_app(id)
        if app is None:
            return error_json("应用不存在")
        return success_json(app.to_dict())

    def delete_app(self, id: uuid.UUID):
        app = self.app_service.delete_app(id)
        return success_json(app.to_dict())


    def completion(self) -> tuple[FlaskResponse, int]:
        """调用本地 Ollama 模型，并返回用户问题对应的回复。"""
        # payload = request.get_json(silent=True)
        form = CompletionReq()
        if not form.validate():
            return validation_error_json(form.errors)

        query = form.query.data

        try:
            prompt = ChatPromptTemplate.from_messages([
                ("system", "你是一个聊天机器人，请根据用户输入回复对应的消息。"),
                ("human", "请回答：{query}")
            ])
            model = ChatOllama(base_url="http://localhost:11434", model="qwen3:8b", reasoning=False)
            parser = StrOutputParser()
            chain = prompt | model | parser
            content = chain.invoke({"query": query})
        except OpenAIError:
            return error_json("模型调用失败")
        if not content:
            return error_json("模型未返回文本内容")
        return success_json({"content": content})
