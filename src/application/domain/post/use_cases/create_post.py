from application.core.exceptions.domain_exceptions import ImageNotFoundException
from application.infrastructure.postgres.database import database
from application.infrastructure.postgres.repositories.posts import PostsRepository
from application.infrastructure.s3.storage import storage
from application.resources.posts import build_post_response
from application.schemas.posts import PostCreateSchema, PostResponseSchema
from application.schemas.users import User as UserSchema


class CreatePostUseCase:
    def __init__(self) -> None:
        self._database = database
        self._repo = PostsRepository()
        self._storage = storage

    async def execute(self, create_post: PostCreateSchema, author: UserSchema) -> PostResponseSchema:
        # Ключ картинки приходит от клиента, поэтому проверяем, что такой файл действительно загружен.
        # Делаем это до открытия сессии: незачем держать соединение с базой, пока идёт запрос в хранилище
        if create_post.image_key is not None:
            if not await self._storage.exists(key=create_post.image_key):
                raise ImageNotFoundException()

        async with self._database.session() as session:
            # Автор берётся из токена (параметр author), а не из тела запроса
            post = await self._repo.create(session=session, author_id=author.id, create_post=create_post)

        return build_post_response(post=post, author=author)
