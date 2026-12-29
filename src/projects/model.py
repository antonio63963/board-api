from typing import Any

from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column, MappedAsDataclass

from src.core.db import Base


class Project(MappedAsDataclass, Base):
    __tablename__ = "projects"

    id: Mapped[int] = mapped_column(
        init=False,
        primary_key=True,
        autoincrement=True,
    )
    key: Mapped[str] = mapped_column(
        String(64),
        unique=True,
        nullable=False,
        index=True,
    )
    name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)

    def __init__(self, key: str, name: str | None, description: str | None, **kw: Any):
        super().__init__(**kw)
        self.key = key
        self.name = name
        self.description = description
