from datetime import datetime, timedelta, timezone

from jose import jwt

from application.core.config import settings


class CreateAccessTokenUseCase:
    async def execute(self, user_id: int, expires_delta: timedelta | None = None) -> str:
        if expires_delta is None:
            expires_delta = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)

        to_encode = {
            "sub": str(user_id),  # кто владелец токена; по стандарту JWT это строка
            "exp": datetime.now(timezone.utc) + expires_delta,  # когда токен перестаёт действовать
        }

        return jwt.encode(
            claims=to_encode,
            key=settings.SECRET_AUTH_KEY.get_secret_value(),
            algorithm=settings.AUTH_ALGORITHM,
        )
