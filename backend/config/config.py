import os


def _env_bool(name: str, default: bool = False) -> bool:
    """把环境变量解析为真正的 bool。

    os.getenv 返回的是字符串，非空字符串（如 "False"）在 Python 中为真，
    直接放进 Flask 配置会让 flask_wtf 误判为开启 CSRF。这里显式转换。
    """
    value = os.getenv(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


class Config:
    def __init__(self):
        self.WTF_CSRF_ENABLED = _env_bool("WTF_CSRF_ENABLED", False)

        self.SQLALCHEMY_DATABASE_URI = os.getenv("SQLALCHEMY_DATABASE_URI")
        self.SQLALCHEMY_ENGINE_OPTIONS = {
            "pool_size": os.getenv("SQLALCHEMY_POOL_SIZE", 30),
            "pool_recycle": os.getenv("SQLALCHEMY_POOL_RECYCLE", 3600),
        }
        self.SQLALCHEMY_ECHO = _env_bool("SQLALCHEMY_ECHO", True)