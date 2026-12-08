class BaseDomainException(Exception):
    def __init__(self, detail: str) -> None:
        self._detail = detail

    def get_detail(self) -> str:
        return self._detail

class InvalidCredentialsException(BaseDomainException):
    _exception_text = "Неверный логин или пароль"

    def __init__(self) -> None:
        super().__init__(detail=self._exception_text)

class UserLoginIsNotUniqueException(BaseDomainException):
    _exception_text_template = "Пользователь с логином='{login}' уже существует"

    def __init__(self, login: str) -> None:
        super().__init__(detail=self._exception_text_template.format(login=login))

# Файликиии
class UploadFileIsNotImageException(BaseDomainException):
    _exception_text = "Загруженный файл не является изображением"

    def __init__(self) -> None:
        super().__init__(detail=self._exception_text)

class ImageTooLargeException(BaseDomainException):
    _exception_text = "Изображение слишком большое"

    def __init__(self) -> None:
        super().__init__(detail=self._exception_text)

class ImageNotFoundException(BaseDomainException):
    _exception_text = "Изображение не найдено"

    def __init__(self) -> None:
        super().__init__(detail=self._exception_text)