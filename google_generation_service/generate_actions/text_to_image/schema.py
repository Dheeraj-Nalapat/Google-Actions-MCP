from pydantic import BaseModel, Field


class TextToImageSchema(BaseModel):
    prompt: str = Field(..., description="The prompt to generate the image")
    negative_prompt: str | None = Field(None, description="The negative prompt to generate the image")
    num_images: int = Field(1, description="The number of images to generate")
    aspect_ratio: str = Field(..., description="The aspect ratio of the image")
    guidance_scale: float = Field(..., description="The guidance scale of the image")
    seed: int = Field(..., description="The seed of the image")
    enhance_prompt: str = Field(..., description="The enhance prompt of the image")
    output_mime_type: str = Field(..., description="The output mime type of the image")
