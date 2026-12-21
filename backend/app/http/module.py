from pkg.database.database import SQLAlchemy
from injector import Module
from flask_migrate import Migrate

from internal.extension.database_extension import db
from internal.extension.migrate_extension import migrate


class ExtensionModule(Module):
    """扩展模块的依赖注入"""
    def configure(self, binder):
        binder.bind(SQLAlchemy, to=db)
        binder.bind(Migrate, to=migrate)