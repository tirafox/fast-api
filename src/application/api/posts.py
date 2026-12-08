from fastapi import APIRouter, Depends, HTTPException, Query, status

from application.api.depends import create_post_use_case, get_feed_use_case
from application.core.exceptions.domain_exceptions import ImageNotFoundException
from application.domain.post.use_cases.create_post import CreatePostUseCase
from application.domain.post.use_cases.get_feed import GetFeedUseCase
from application.schemas.posts import PostCreateSchema, PostResponseSchema
from application.schemas.users import User
from application.services.auth import AuthService

# В примере токен требуют все ручки роутера сразу: APIRouter(dependencies=[...]).
# Здесь лента открыта всем, поэтому токен требует только создание поста.
router = APIRouter()


@router.post("/posts", status_code=status.HTTP_201_CREATED, response_model=PostResponseSchema)
async def create_post(
    post: PostCreateSchema,
    user: User = Depends(AuthService.get_current_user),
    use_case: CreatePostUseCase = Depends(create_post_use_case),
) -> PostResponseSchema:
    try:
        # Автор - пользователь из токена; в теле запроса поля автора нет
        return await use_case.execute(create_post=post, author=user)
    except ImageNotFoundException as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=exc.get_detail())


@router.get("/posts", status_code=status.HTTP_200_OK, response_model=list[PostResponseSchema])
async def get_feed(
    # ge / le - "не меньше" / "не больше": limit от 1 до 100, offset от 0
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    use_case: GetFeedUseCase = Depends(get_feed_use_case),
) -> list[PostResponseSchema]:
    return await use_case.execute(limit=limit, offset=offset)
