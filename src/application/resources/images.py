import io

from PIL import Image, UnidentifiedImageError


def detect_image(data: bytes) -> str | None:
    """Возвращяет строку в качестве MIME типа ('image/gif', 'image/png', ...) или шлёт вас на None если этот слон оказался не картинкой..."""
    try:
        with Image.open(io.BytesIO(data)) as image:
            image_format = image.format
            image.verify()
    except (UnidentifiedImageError, OSError, SyntaxError, ValueError):
        return None

    return Image.MIME.get(image_format)

# Почему именно таааак??? папамучта SVG Pillow не открывает. SVG может содержать JavaScript x_x