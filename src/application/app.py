from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from application.api.auth import router as auth_router
from application.api.user import router as user_router


def create_app() -> FastAPI:
    app = FastAPI()

    app.add_middleware(
        CORSMiddleware,  # type: ignore
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(user_router, prefix="/api/v1/user", tags=["User"])
    app.include_router(auth_router, prefix="/api/v1", tags=["Auth"])

    return app
