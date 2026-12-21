import os

class Config:
    def __init__(self):
        self.WTF_CSRF_ENABLED = os.getenv("WTF_CSRF_ENABLED", False)

        self.SQLALCHEMY_DATABASE_URI = os.getenv("SQLALCHEMY_DATABASE_URI")
        self.SQLALCHEMY_ENGINE_OPTIONS = {
            "pool_size": os.getenv("SQLALCHEMY_POOL_SIZE", 30),
            "pool_recycle": os.getenv("SQLALCHEMY_POOL_RECYCLE", 3600),
        }
        self.SQLALCHEMY_ECHO = os.getenv("SQLALCHEMY_ECHO", True)