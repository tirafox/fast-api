import asyncio

from application.core.exceptions.database_exceptions import EntityAlreadyExistsException
from application.core.exceptions.domain_exceptions import UserLoginIsNotUniqueException
from application.infrastructure.postgres.database import database
from application.infrastructure.postgres.repositories.users import UserRepository
from application.resources.auth import get_password_hash
from application.schemas.users import CreateUser, User as UserSchema


class CreateUserUseCase:
    def __init__(self) -> None:
        self._database = database
        self._repo = UserRepository()

    async def execute(self, user: CreateUser) -> UserSchema:
        # bcrypt считает хэш ~0,2 с и блокирует поток, поэтому уносим его из event loop
        user.password = await asyncio.to_thread(get_password_hash, user.password)

        try:
            async with self._database.session() as session:
                created_user = await self._repo.create(session=session, user=user)
        except EntityAlreadyExistsException:
            raise UserLoginIsNotUniqueException(login=user.login)

        return UserSchema.model_validate(obj=created_user)
