import base64
import io
from PIL import Image


def base64_to_image(
    image_base64: str,
) -> Image.Image:
    binary_data = base64.b64decode(image_base64)
    original_image = Image.open(io.BytesIO(binary_data))
    return original_image


def image_to_base64(image: Image.Image, format: str = "PNG") -> str:
    """Convert a PIL Image to base64 string."""
    buffer = io.BytesIO()
    if hasattr(image, "save"):
        image.save(buffer, format=format)
    else:
        buffer.write(image)
    buffer.seek(0)
    image_base64 = base64.b64encode(buffer.getvalue()).decode("utf-8")
    return image_base64
