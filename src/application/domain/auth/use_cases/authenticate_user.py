import asyncio
import logging

from application.core.exceptions.database_exceptions import EntityNotFoundException
from application.core.exceptions.domain_exceptions import InvalidCredentialsException
from application.infrastructure.postgres.database import database
from application.infrastructure.postgres.repositories.users import UserRepository
from application.resources.auth import verify_password
from application.schemas.users import User as UserSchema

logger = logging.getLogger(__name__)


class AuthenticateUserUseCase:
    def __init__(self) -> None:
        self._database = database
        self._repo = UserRepository()

    async def execute(self, login: str, password: str) -> UserSchema:
        # Логин хранится в нижнем регистре (см. CreateUser), приводим и при входе
        login = login.lower()

        try:
            async with self._database.session() as session:
                user = await self._repo.get(session=session, login=login)
        except EntityNotFoundException:
            logger.warning("Попытка входа с несуществующим логином")
            raise InvalidCredentialsException()

        password_is_correct = await asyncio.to_thread(verify_password, password, user.password)
        if not password_is_correct:
            logger.warning("Неверный пароль для пользователя id=%s", user.id)
            # То же исключение, что и выше: снаружи нельзя отличить «нет логина» от «не тот пароль»
            raise InvalidCredentialsException()

        return UserSchema.model_validate(obj=user)
