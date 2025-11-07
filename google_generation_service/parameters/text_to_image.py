from pydantic import BaseModel, Field
from typing import Optional, Dict, Any


class TextToImageSchema(BaseModel):
    """Schema for text-to-image generation using Google GenAI."""

    # Core generation parameters
    prompt: str = Field(..., min_length=1, max_length=1000, description="The text prompt describing what to generate")
    negative_prompt: Optional[str] = Field(
        None, min_length=1, max_length=1000, description="Negative prompt specifying what to avoid"
    )

    # Image configuration
    width: int = Field(1024, ge=512, le=2048, description="Width of the generated image")
    height: int = Field(1024, ge=512, le=2048, description="Height of the generated image")
    aspect_ratio: str = Field("1:1", description="Aspect ratio of the generated image (e.g., '1:1', '16:9', '4:3')")

    # Generation settings
    num_images: int = Field(1, ge=1, le=4, description="Number of images to generate")
    seed: Optional[int] = Field(None, description="Random seed for reproducible generation")

    # Quality and style parameters
    quality: str = Field("standard", description="Quality setting: 'standard', 'hd'")
    style: Optional[str] = Field(None, description="Style preset to apply")
    enhance_prompt: bool = Field(True, description="Whether to automatically enhance the prompt")

    # Metadata
    tracking_id: Optional[str] = Field(None, description="Unique identifier for tracking this generation")
    metadata: Optional[Dict[str, Any]] = Field(None, description="Additional metadata for the generation")

    class Config:
        """Pydantic configuration."""

        extra = "forbid"  # Don't allow extra fields
        validate_assignment = True
