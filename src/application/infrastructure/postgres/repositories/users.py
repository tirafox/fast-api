from typing import Type

from sqlalchemy import insert, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from application.core.exceptions.database_exceptions import EntityAlreadyExistsException, EntityNotFoundException
from application.infrastructure.postgres.models.users import User as UserModel
from application.schemas.users import CreateUser as CreateUserSchema


class UserRepository:
    def __init__(self) -> None:
        self._model: Type[UserModel] = UserModel

    async def get(self, session: AsyncSession, login: str) -> UserModel:
        """Найти пользователя по логину."""
        query = (
            select(self._model)
            .where(self._model.login == login)
        )

        user = await session.scalar(query)
        if not user:
            raise EntityNotFoundException()

        return user

    async def get_by_id(self, session: AsyncSession, id: int) -> UserModel:
        """Найти пользователя по id."""
        query = (
            select(self._model)
            .where(self._model.id == id)
        )

        user = await session.scalar(query)
        if not user:
            raise EntityNotFoundException()

        return user

    async def create(self, session: AsyncSession, user: CreateUserSchema) -> UserModel:
        """Вставить пользователя. Повторный логин -> EntityAlreadyExistsException."""
        query = (
            insert(self._model)
            .values(user.model_dump())
            .returning(self._model)
        )

        try:
            created_user = await session.scalar(query)
        except IntegrityError as err:
            # База отказала во вставке: сработало ограничение уникальности на login
            raise EntityAlreadyExistsException(detail=str(err.orig))

        return created_user
