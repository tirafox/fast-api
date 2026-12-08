from application.infrastructure.postgres.models.posts import Post as PostModel
from application.schemas.posts import AuthorSchema, PostResponseSchema


def build_post_response(
    post: PostModel,
    author,
    likes_count: int = 0,
    comments_count: int = 0,
    liked_by_me: bool = False,
) -> PostResponseSchema:
    """Собирает ответ с постом из строки таблицы posts и её автора.

    author - модель пользователя или схема User: у обеих есть нужные поля
    (id, login, display_name, avatar_key).
    Счётчики пока передаются по умолчанию; настоящие значения появятся на этапах 5 и 6.
    """
    return PostResponseSchema(
        id=post.id,
        title=post.title,
        text=post.text,
        image_key=post.image_key,
        created_at=post.created_at,
        author=AuthorSchema.model_validate(obj=author),
        likes_count=likes_count,
        comments_count=comments_count,
        liked_by_me=liked_by_me,
    )
