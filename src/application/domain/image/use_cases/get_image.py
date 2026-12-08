from application.core.exceptions.domain_exceptions import ImageNotFoundException
from application.core.exceptions.storage_exceptions import FileNotFoundInStorageException
from application.infrastructure.s3.storage import storage


class GetImageUseCase:
    def __init__(self) -> None:
        self._storage = storage

    async def execute(self, image_key: str) -> tuple[bytes, str]:
        try:
            file = await self._storage.download(key=image_key)
        except FileNotFoundInStorageException:
            raise ImageNotFoundException()
        
        return file