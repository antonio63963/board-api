from functools import lru_cache
from typing import Annotated
from urllib.parse import urlparse

from fastapi import Depends, Request
from pydantic import Field, BaseModel, field_validator, ValidationError
from pydantic_settings import BaseSettings, SettingsConfigDict


class AppSettings(BaseModel):
    name: str = "Board API"
    debug: bool = False


class DatabaseSettings(BaseModel):
    url: str


class AuthSettings(BaseModel):
    jwt_secret: str


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    database_url: str = Field(validation_alias="DATABASE_URL")
    jwt_secret: str = Field(alias="JWT_SECRET")

    @property
    def app(self) -> AppSettings:
        return AppSettings()

    @property
    def db(self) -> DatabaseSettings:
        return DatabaseSettings(url=self.database_url)

    @property
    def auth(self) -> AuthSettings:
        return AuthSettings(jwt_secret=self.jwt_secret)

    @field_validator("database_url")
    @classmethod
    def validate_database_url(cls, value: str) -> str:
        parsed = urlparse(value)
        if not parsed.scheme in {"postgresql", "postgresql+asyncpg"}:
            raise ValueError("database_url must be a postgresql or postgresql+asyncpg")
        if not parsed.hostname:
            raise ValueError("database_url must have a hostname")
        dbname = (parsed.path or "").lstrip("/")
        if not dbname:
            raise ValueError("database_url must have a path")
        if parsed.port is not None and not (1 <= parsed.port <= 65535):
            raise ValueError("database_url must have a port number 1..65535")
        return value

    @field_validator("jwt_secret")
    @classmethod
    def validate_jwt_secret(cls, value: str) -> str:
        if not value:
            raise ValidationError("JWT_SECRET must be provided")
        return value


def get_settings(request: Request) -> Settings:
    return request.app.state.settings


SettingsDeps = Annotated[
    Settings,
    Depends(get_settings),
]


@lru_cache
def get_settings() -> Settings:
    return Settings()  # type: ignore[call-arg]
