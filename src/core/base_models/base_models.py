from typing import Annotated, Any

from pydantic import model_validator, Field, ConfigDict, BaseModel


# Удобный переиспользуемый тип для непустых опциональных строк
NonEmptyStr = Annotated[str, Field(min_length=1)]

class PatchBaseModel(BaseModel):
    model_config = ConfigDict(
        extra="ignore",
        str_strip_whitespace=True,
        frozen=True,
    )

    @model_validator(mode="after")
    def check_at_least_one_field(self) -> "PatchBaseModel":
        # Запрещаем пустой JSON {} в любом PATCH-запросе
        if not self.model_fields_set:
            raise ValueError("At least one field must be provided for update")
        return self

    def to_update_dict(self) -> dict[str, Any]:
        # Готовый метод, чтобы не забывать писать exclude_unset=True
        return self.model_dump(exclude_unset=True)


