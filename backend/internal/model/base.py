# backend/internal/model/base.py
from datetime import date, datetime
from decimal import Decimal
from enum import Enum
from uuid import UUID

from sqlalchemy import inspect

from internal.extension.database_extension import db


class BaseModel(db.Model):
    __abstract__ = True

    def to_dict(self, *, include: set[str] | None = None, exclude: set[str] | None = None) -> dict[str, object]:
        """将模型所有普通字段转换为可 JSON 序列化的字典。"""
        exclude = exclude or set()
        data: dict[str, object] = {}

        mapper = inspect(type(self))
        for attr in mapper.column_attrs:
            key = attr.key

            if include is not None and key not in include:
                continue
            if key in exclude:
                continue

            value = getattr(self, key)

            # datetime 是 date 的子类，必须先判断 datetime
            if isinstance(value, datetime):
                value = value.isoformat(timespec="seconds")
            elif isinstance(value, date):
                value = value.isoformat()
            elif isinstance(value, UUID):
                value = str(value)
            elif isinstance(value, Enum):
                value = value.value
            elif isinstance(value, Decimal):
                value = str(value)

            data[key] = value

        return data
