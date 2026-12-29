from typing import Annotated

from fastapi import Path
from pydantic import BaseModel

from src.core.base_models.base_models import NonEmptyStr

TaskIdPath = Annotated[int, Path(ge=0)]


class TaskResponse(BaseModel):
    id: int
    title: NonEmptyStr
    description: NonEmptyStr