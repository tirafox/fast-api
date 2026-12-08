from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from application.api.auth import router as auth_router
from application.api.user import router as user_router

from contextlib import asynccontextmanager
from application.infrastructure.s3.storage import storage

from application.api.images import router as image_router

from application.api.posts import router as post_router

# Что-бы бакет создался как я понял автоматически при старте
@asynccontextmanager
async def lifespan(app: FastAPI):
    await storage.ensure_bucket() # Выходит что это выполнится во время создания приложения
    yield                         # А здесь что-то после но нам это не нужнооо

def create_app() -> FastAPI:
    app = FastAPI(lifespan=lifespan) # Вот тут присоедниняемс

    app.add_middleware(
        CORSMiddleware,  # type: ignore
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(user_router, prefix="/api/v1/user", tags=["User"])
    app.include_router(auth_router, prefix="/api/v1", tags=["Auth"])
    app.include_router(image_router, prefix="/api/v1", tags=["Image"])
    app.include_router(post_router, prefix="/api/v1", tags=["Post"])

    return app
