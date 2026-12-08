from typing import Annotated

from fastapi import Depends
from jose import JWTError, jwt

from application.core.config import settings
from application.core.exceptions.auth_exceptions import CredentialsException
from application.core.exceptions.database_exceptions import EntityNotFoundException
from application.infrastructure.postgres.database import database
from application.infrastructure.postgres.repositories.users import UserRepository
from application.resources.auth import oauth2_scheme
from application.schemas.users import User as UserSchema

_AUTH_EXCEPTION_MESSAGE = "Невозможно проверить данные авторизации"


class AuthService:
    @staticmethod
    async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)]) -> UserSchema:
        """Зависимость для ручек: по токену из заголовка Authorization возвращает пользователя.

        Любая проблема с токеном или пользователем -> CredentialsException (ответ 401).
        """
        # 1. Проверяем подпись и срок действия токена, достаём из него id пользователя
        try:
            payload = jwt.decode(
                token=token,
                key=settings.SECRET_AUTH_KEY.get_secret_value(),
                algorithms=[settings.AUTH_ALGORITHM],
            )
            user_id = int(payload["sub"])
        except (JWTError, KeyError, ValueError, TypeError):
            # JWTError  - подпись не сошлась, токен просрочен или это вообще не токен
            # KeyError  - в токене нет поля sub
            # ValueError / TypeError - в sub лежит не число
            raise CredentialsException(detail=_AUTH_EXCEPTION_MESSAGE)

        # 2. Токен настоящий, но пользователя могли удалить после его выдачи
        try:
            async with database.session() as session:
                user = await UserRepository().get_by_id(session=session, id=user_id)
        except EntityNotFoundException:
            raise CredentialsException(detail=_AUTH_EXCEPTION_MESSAGE)

        return UserSchema.model_validate(obj=user)
