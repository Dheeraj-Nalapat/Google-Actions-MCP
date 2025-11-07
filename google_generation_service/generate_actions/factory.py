from abc import ABC, abstractmethod
from enum import Enum
from typing import Dict, Any, List

from google_generation_service.common import ModelName
from google_generation_service.parameters.text_to_image import TextToImageSchema
from .text_to_image.provider import GoogleTextToImageAction


class Action(Enum):
    """Available generation actions."""

    TEXT_TO_IMAGE = "text_to_image"
    PACKSHOT_TO_IMAGE = "packshot_to_image"


class GoogleGenerateActionFactory:
    """Factory for creating Google GenAI generation actions."""

    def __init__(self):
        self._providers = {
            Action.TEXT_TO_IMAGE: GoogleTextToImageAction,
        }

    def get_provider(self, action: Action):
        """Get the provider for the specified action."""
        if action not in self._providers:
            raise ValueError(f"Action {action} not supported")
        return self._providers[action]

    async def generate_text_to_image(
        self,
        prompt: str,
        negative_prompt: str = None,
        width: int = 1024,
        height: int = 1024,
        aspect_ratio: str = "1:1",
        num_images: int = 1,
        seed: int = None,
        quality: str = "standard",
        style: str = None,
        enhance_prompt: bool = True,
        tracking_id: str = None,
        metadata: Dict[str, Any] = None,
    ) -> List[Dict[str, Any]]:
        """Generate images from text using Google GenAI."""
        schema = TextToImageSchema(
            prompt=prompt,
            negative_prompt=negative_prompt,
            width=width,
            height=height,
            aspect_ratio=aspect_ratio,
            num_images=num_images,
            seed=seed,
            quality=quality,
            style=style,
            enhance_prompt=enhance_prompt,
            tracking_id=tracking_id,
            metadata=metadata,
        )
        provider_class = self.get_provider(Action.TEXT_TO_IMAGE)
        provider = provider_class()
        return await provider.generate(schema)
