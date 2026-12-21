import uuid

from pkg.database.database import SQLAlchemy
from dataclasses import dataclass
from injector import inject
from internal.model.app import App

@inject
@dataclass
class AppService:
    """应用服务逻辑"""
    db: SQLAlchemy

    def create_app(self) -> App:
        with self.db.auto_commit():
            app = App(
                name="聊天机器人",
                account_id=uuid.uuid4(),
                icon="",
                description="这是一个简单的聊天机器人",
            )
            self.db.session.add(app)
        return app

    def get_app(self, id: uuid.UUID) -> App | None:
        """按 ID 查询应用。"""
        return self.db.session.get(App, id)

    def delete_app(self, id: uuid.UUID) -> App | None:
        with self.db.auto_commit():
            app = self.db.session.get(App, id)
            self.db.session.delete(app)
        return app
