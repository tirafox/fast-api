from application.domain.auth.use_cases.authenticate_user import AuthenticateUserUseCase
from application.domain.auth.use_cases.create_access_token import CreateAccessTokenUseCase
from application.domain.user.use_cases.create_user import CreateUserUseCase

# Фабрики юзкейсов. Ручки получают юзкейс через Depends(<фабрика>),
# а не создают его сами - так в тестах юзкейс можно подменить.


def create_user_use_case() -> CreateUserUseCase:
    return CreateUserUseCase()


def authenticate_user_use_case() -> AuthenticateUserUseCase:
    return AuthenticateUserUseCase()


def create_access_token_use_case() -> CreateAccessTokenUseCase:
    return CreateAccessTokenUseCase()
