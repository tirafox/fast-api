from typing import Type

from sqlalchemy import insert, select
from sqlalchemy.ext.asyncio import AsyncSession

from application.infrastructure.postgres.models.posts import Post as PostModel
from application.schemas.posts import PostCreateSchema
from application.core.exceptions.database_exceptions import EntityNotFoundException
from application.infrastructure.postgres.models.users import User as UserModel


class PostsRepository:
    def __init__(self):
        self._model: Type[PostModel] = PostModel

    async def get(self, session: AsyncSession, id: int) -> PostModel:
        query = (
            select(self._model)
            .where(self._model.id == id)
        )

        post = await session.scalar(query)
        if not post:
            raise EntityNotFoundException()

        return post

    async def create(self, session: AsyncSession, author_id: int, create_post: PostCreateSchema) -> PostModel:
        query = (
            insert(self._model)
            .values(author_id=author_id, **create_post.model_dump())
            .returning(self._model)
        )

        post = await session.scalar(query)

        return post

    async def get_feed(self, session: AsyncSession, limit: int, offset: int):
        query = (
            select(self._model, UserModel)
            .join(UserModel, UserModel.id == self._model.author_id)
            .order_by(self._model.created_at.desc(), self._model.id.desc())
            .limit(limit)
            .offset(offset)
        )
        result = await session.execute(query)

        return result.all()
