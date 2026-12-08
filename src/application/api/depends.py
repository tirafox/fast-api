from application.domain.auth.use_cases.authenticate_user import AuthenticateUserUseCase
from application.domain.auth.use_cases.create_access_token import CreateAccessTokenUseCase
from application.domain.user.use_cases.create_user import CreateUserUseCase
from application.domain.image.use_cases.get_image import GetImageUseCase
from application.domain.image.use_cases.upload_image import UploadImageUseCase
from application.domain.post.use_cases.create_post import CreatePostUseCase
from application.domain.post.use_cases.get_feed import GetFeedUseCase

# Фабрики юзкейсов. Ручки получают юзкейс через Depends(<фабрика>),
# а не создают его сами - так в тестах юзкейс можно подменить.


def create_user_use_case() -> CreateUserUseCase:
    return CreateUserUseCase()


def authenticate_user_use_case() -> AuthenticateUserUseCase:
    return AuthenticateUserUseCase()


def create_access_token_use_case() -> CreateAccessTokenUseCase:
    return CreateAccessTokenUseCase()

def upload_image_use_case() -> UploadImageUseCase:
    return UploadImageUseCase()

def get_image_use_case() -> GetImageUseCase:
    return GetImageUseCase()


def create_post_use_case() -> CreatePostUseCase:
    return CreatePostUseCase()


def get_feed_use_case() -> GetFeedUseCase:
    return GetFeedUseCase()
