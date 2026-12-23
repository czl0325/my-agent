from flask import Flask
from flask_migrate import Migrate
from flask_cors import CORS

from config import Config
from internal.exception import CustomException
from internal.router import Router
from pkg.response import json, Response, HttpCode
from pkg.database.database import SQLAlchemy


class Http(Flask):

    def __init__(self, *args, conf: Config, db: SQLAlchemy, migrate: Migrate, router: Router, **kwargs):
        super().__init__(*args, **kwargs)
        # 初始化配置
        self.config.from_object(conf)
        # 注册数据库
        db.init_app(self)
        # 初始化migrate
        migrate.init_app(self, db)
        # 注册异常响应
        self.register_error_handler(Exception, self._register_error_handler)
        # 注册路由
        router.register_router(self)
        CORS(self)


    def _register_error_handler(self, handler: Exception):
        if isinstance(handler, CustomException):
            return json(Response(code=handler.code, message=handler.message, data=handler.data if handler.data else {}))
        return json(Response(code=HttpCode.FAIL, message=str(handler), data={}))