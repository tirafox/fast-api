from fastapi import APIRouter, Depends, HTTPException, status

from application.api.depends import create_user_use_case
from application.core.exceptions.domain_exceptions import UserLoginIsNotUniqueException
from application.domain.user.use_cases.create_user import CreateUserUseCase
from application.schemas.users import CreateUser, User
from application.services.auth import AuthService

router = APIRouter()


@router.get("/me", status_code=status.HTTP_200_OK, response_model=User)
async def get_me(user: User = Depends(AuthService.get_current_user)) -> User:
    # Юзкейс не нужен: зависимость get_current_user уже нашла пользователя по токену
    return user


@router.post("", status_code=status.HTTP_201_CREATED, response_model=User)
async def create_user(
    user: CreateUser,
    use_case: CreateUserUseCase = Depends(create_user_use_case),
) -> User:
    try:
        return await use_case.execute(user=user)
    except UserLoginIsNotUniqueException as exc:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=exc.get_detail())
