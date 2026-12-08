import asyncio
from uuid import uuid4

from fastapi import UploadFile

from application.core.config import settings
from application.core.exceptions.domain_exceptions import ImageTooLargeException, UploadFileIsNotImageException
from application.infrastructure.s3.storage import storage
from application.resources.images import detect_image
from application.schemas.images import ImageResponse


class UploadImageUseCase:
    def __init__(self) -> None:
        self._storage = storage
        self._max_size = settings.MAX_IMAGE_SIZE_MB * 1024 * 1024

    async def execute(self, image: UploadFile) -> ImageResponse:
        # 1. Читаем файл кусками по 1 МБ и следим за размером
        data = bytearray()
        while chunk := await image.read(1024 * 1024):
            data.extend(chunk)
            if len(data) > self._max_size:
                raise ImageTooLargeException()

        content_type = await asyncio.to_thread(detect_image, bytes(data))

        if content_type is None:
            raise UploadFileIsNotImageException()

        key = uuid4().hex
        await self._storage.upload(key=key, data=bytes(data), content_type=content_type)
        
        return ImageResponse(image_key=key)