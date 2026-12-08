from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator


class CreateUser(BaseModel):
    login: str = Field(pattern=r"^[a-z0-9_]{3,32}$")
    display_name: str = Field(min_length=1, max_length=64)
    password: str = Field(min_length=8, max_length=72)
    
    @field_validator("password")
    @classmethod
    def check_password_bytes(cls, value: str) -> str:
        if len(value.encode("utf-8")) > 72:
            raise ValueError("Пароль слишком длинный: максимум 72 байта")
        return value

    @field_validator("login", mode="before")
    @classmethod
    def lower_login(cls, value: str) -> str:
        return value.lower() if isinstance(value, str) else value


class User(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    login: str
    display_name: str
    avatar_key: str | None
    created_at: datetime