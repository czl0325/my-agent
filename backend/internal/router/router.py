from dataclasses import dataclass

from flask import Flask, Blueprint
from injector import inject

from internal.handler import AppHandler


@inject
@dataclass
class Router:
    app_handler: AppHandler
    def register_router(self, app: Flask):
        bp = Blueprint("agent", __name__, url_prefix="")
        bp.add_url_rule("/ping", view_func=self.app_handler.ping)
        bp.add_url_rule("/app/completion", view_func=self.app_handler.completion, methods=["POST"])
        app.register_blueprint(bp)