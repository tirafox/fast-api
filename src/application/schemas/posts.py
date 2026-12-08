from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, model_validator


class PostCreateSchema(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    title: str = Field(min_length=1, max_length=200)
    text: str | None = None
    image_key: str | None = Field(default=None, pattern=r"^[0-9a-f]{32}$")

    @model_validator(mode="after")
    def check_has_content(self):
        # Пустой текст и отсутствующий текст - одно и то же, храним как None
        if self.text == "":
            self.text = None
        
        if self.text is None and self.image_key is None:
            raise ValueError("Нужен текст или изображение")

        return self


class AuthorSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    login: str
    display_name: str
    avatar_key: str | None


class PostResponseSchema(BaseModel):
    id: int
    title: str
    text: str | None
    image_key: str | None
    created_at: datetime
    author: AuthorSchema
    likes_count: int = 0
    comments_count: int = 0
    liked_by_me: bool = False