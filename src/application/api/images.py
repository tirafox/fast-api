from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status
from fastapi.responses import Response

from application.api.depends import get_image_use_case, upload_image_use_case
from application.core.exceptions.domain_exceptions import (
    ImageNotFoundException,
    ImageTooLargeException,
    UploadFileIsNotImageException,
)
from application.domain.image.use_cases.get_image import GetImageUseCase
from application.domain.image.use_cases.upload_image import UploadImageUseCase
from application.schemas.images import ImageResponse
from application.schemas.users import User
from application.services.auth import AuthService

router = APIRouter()


@router.post("/images", status_code=status.HTTP_201_CREATED, response_model=ImageResponse)
async def upload_image(
    image: UploadFile = File(...),
    user: User = Depends(AuthService.get_current_user),
    use_case: UploadImageUseCase = Depends(upload_image_use_case),
) -> ImageResponse:
    try:
        return await use_case.execute(image=image)
    except ImageTooLargeException as exc:
        raise HTTPException(status_code=status.HTTP_413_CONTENT_TOO_LARGE, detail=exc.get_detail())
    except UploadFileIsNotImageException as exc:
        raise HTTPException(status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE, detail=exc.get_detail())

@router.get("/images/{image_key}", status_code=status.HTTP_200_OK)
async def get_image(
    image_key: str,
    use_case: GetImageUseCase = Depends(get_image_use_case),
):
    try:
        data, content_type = await use_case.execute(image_key=image_key)

        return Response(
            content=data,
            media_type=content_type,
            headers={
                "Cache-Control": "public, max-age=31536000, immutable",
                "X-Content-Type-Options": "nosniff",
            },
        )
    
    except ImageNotFoundException as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=exc.get_detail())
