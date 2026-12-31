import typing
from typing import Any

from sqlalchemy import Text, String, Boolean, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core.db import Base

if typing.TYPE_CHECKING:
    from src.projects.model import Project


class Task(Base):
    __tablename__ = "tasks"
    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str | None] = mapped_column(Text(), nullable=True)
    is_completed: Mapped[bool] = mapped_column(Boolean(), nullable=False)
    project_id: Mapped[int] = mapped_column(
        ForeignKey(
            "projects.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        index=True,
    )
    project: Mapped["Project"] = relationship(
        "Project",
        back_populates="tasks",
    )

    def __init__(
        self,
        name: str,
        description: str,
        is_completed: bool,
        **kw: Any,
    ):
        super().__init__(**kw)
        self.name = name
        self.description = description
        self.is_completed = is_completed
