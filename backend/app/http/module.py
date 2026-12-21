from flask_sqlalchemy import SQLAlchemy
from injector import Module

from internal.extension.database_extension import db


class ExtensionModule(Module):
    """扩展模块的依赖注入"""
    def configure(self, binder):
        binder.bind(SQLAlchemy, to=db)