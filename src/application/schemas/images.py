from pydantic import BaseModel, Field, ConfigDict

class ImageResponse(BaseModel):
    image_key: str