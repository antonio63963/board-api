from pydantic import BaseModel, Field


class RandQuery(BaseModel):
    rand_from: int = Field(0, ge=0, le=99)
    rand_to: int = Field(1, ge=1, le=100)