from typing import Annotated

from fastapi import HTTPException, Path

from pydantic import Field
from pydantic import BaseModel, ConfigDict, model_validator

from core.my_errors import MyHttpExceptions
from src.core.base_models.base_models import PatchBaseModel, NonEmptyStr

project_id_path_schema = Annotated[int, Path(ge=0)]


class ProjectGetResponse(BaseModel):
    id: int
    key: str
    name: str | None = None
    description: str | None = None


class ProjectPatchRequest(PatchBaseModel):
    key: NonEmptyStr | None = None
    name: NonEmptyStr | None = None
    description: NonEmptyStr | None = None

    @model_validator(mode="after")
    def validate_patch(self) -> "ProjectPatchRequest":
        # Если ключ передали явно как null — сразу ошибка (в БД он NOT NULL)
        if "key" in self.model_fields_set and self.key is None:
            raise ValueError("key cannot be null")
        # Если вообще ничего не передали
        if not self.model_fields_set:
            raise ValueError("Nothing to update")

        return self


class ProjectPatchResponse(BaseModel):
    id: int
    key: str
    name: str
    description: str


class ProjectCreateRequest(BaseModel):
    model_config = ConfigDict(
        extra="ignore",
        str_strip_whitespace=True,
    )

    key: str = Field(min_length=1)
    name: str = Field(min_length=1)
    description: str | None = Field(default=None)


class ProjectCreateResponse(BaseModel):
    id: int
    name: str | None


class RandQuery(BaseModel):
    rand_from: int = Field(0, ge=0, le=99)
    rand_to: int = Field(1, ge=1, le=100)

    @model_validator(mode="after")
    def check_from_to(self):
        if self.rand_from > self.rand_to:
            raise HTTPException(
                400,
                "rand_from must be less than rand_to",
            )
        return self
