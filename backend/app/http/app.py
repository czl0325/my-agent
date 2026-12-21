from flask import Flask
from injector import Injector
import dotenv

from internal.router import Router
from internal.server import Http
from flask_sqlalchemy import SQLAlchemy
from .module import ExtensionModule
from config import Config

dotenv.load_dotenv()
injector = Injector([ExtensionModule])
conf = Config()


app = Http(__name__, conf=conf, db=injector.get(SQLAlchemy), router=injector.get(Router))
if __name__ == '__main__':
    app.run(debug=True)
