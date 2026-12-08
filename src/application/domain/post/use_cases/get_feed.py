from application.infrastructure.postgres.database import database
from application.infrastructure.postgres.repositories.posts import PostsRepository
from application.resources.posts import build_post_response
from application.schemas.posts import PostResponseSchema


class GetFeedUseCase:
    def __init__(self) -> None:
        self._database = database
        self._repo = PostsRepository()

    async def execute(self, limit: int, offset: int) -> list[PostResponseSchema]:
        async with self._database.session() as session:
            # Каждая строка результата - пара (пост, автор)
            rows = await self._repo.get_feed(session=session, limit=limit, offset=offset)

        return [build_post_response(post=post, author=author) for post, author in rows]
