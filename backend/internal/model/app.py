import uuid
from datetime import datetime
from sqlalchemy import Column, UUID, String, Text, DateTime, PrimaryKeyConstraint, Index

from internal.model.base import BaseModel


def now_seconds() -> datetime:
    """返回精确到秒的当前时间，去掉微秒部分。"""
    return datetime.now().replace(microsecond=0)


class App(BaseModel):
    __tablename__ = "app"
    __table_args__ = (
        PrimaryKeyConstraint("id", name="pk_app_id"),
        Index("ix_app_account_id", "account_id")
    )

    id = Column(UUID, default=uuid.uuid4, primary_key=True, nullable=False)
    account_id = Column(UUID, nullable=False)
    name = Column(String(255), default="", nullable=False)
    icon = Column(String(255), default="", nullable=False)
    description = Column(Text, default="", nullable=False)
    status = Column(String(255), default="", nullable=False)
    created_at = Column(DateTime, default=now_seconds, nullable=False)
    updated_at = Column(DateTime, default=now_seconds, onupdate=now_seconds, nullable=False)
