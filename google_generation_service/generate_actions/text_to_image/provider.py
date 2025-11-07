import base64
from typing import List, Dict, Any

from google.genai.types import GenerateImagesConfig

from google_generation_service.generate_actions.base_model import GoogleModel
from google_generation_service.generate_actions.text_to_image.schema import TextToImageSchema
from google_generation_service.generate_actions.constants import GoogleSafetySettings, GoogleImagenPersonGenerationMode
from google_generation_service.utils.image import image_to_base64
from google_generation_service.utils import get_logger

logger = get_logger(__name__)


class GoogleTextToImageAction(GoogleModel):
    """Google GenAI text-to-image provider using Imagen models."""

    def __init__(self, model_name: str = "imagen-4.0-generate-preview-06-06"):
        super().__init__(model_name)

    async def generate(self, schema: TextToImageSchema) -> List[Dict[str, Any]]:
        """Generate images from text prompt using Google GenAI SDK."""
        try:

            config = GenerateImagesConfig(
                negative_prompt=schema.negative_prompt,
                number_of_images=schema.num_images,
                aspect_ratio=schema.aspect_ratio,
                guidance_scale=schema.guidance_scale,
                seed=schema.seed,
                enhance_prompt=schema.enhance_prompt,
                safety_filter_level=GoogleSafetySettings.BLOCK_NONE,
                person_generation=GoogleImagenPersonGenerationMode.ALLOW_ALL,
                include_rai_reason=True,
                include_safety_attributes=True,
                output_mime_type=schema.output_mime_type,
            )
            logger.info(f"Generating images with model: {self.model_name}, prompt: {schema.prompt}, config: {config}")
            response = self._client.models.generate_images(
                model=self.model_name,
                prompt=schema.prompt,
                config=config,
            )

            results = []
            images = getattr(response, "images", None) or getattr(response, "generated_images", [])

            for i, image in enumerate(images):

                if hasattr(image, "image_bytes"):
                    from PIL import Image
                    import io

                    pil_image = Image.open(io.BytesIO(image.image_bytes))
                    image_base64 = image_to_base64(pil_image)
                elif hasattr(image, "image"):
                    if hasattr(image.image, "image_bytes"):
                        image_base64 = base64.b64encode(image.image.image_bytes).decode("utf-8")
                    else:
                        image_base64 = str(image.image)
                else:
                    image_base64 = image_to_base64(image)

                result = {
                    "image": image_base64,
                    "model": self.model_name,
                    "prompt": schema.prompt,
                    "negative_prompt": schema.negative_prompt,
                    "width": schema.width,
                    "height": schema.height,
                    "aspect_ratio": schema.aspect_ratio,
                    "seed": schema.seed,
                    "quality": schema.quality,
                    "style": schema.style,
                    "tracking_id": schema.tracking_id,
                    "metadata": schema.metadata or {},
                    "image_index": i,
                }
                results.append(result)

            return results

        except Exception as e:
            raise self._handle_sdk_error(e, "generate text-to-image")
