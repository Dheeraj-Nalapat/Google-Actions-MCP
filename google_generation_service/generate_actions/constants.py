"""
Google AI Models Constants

This module contains constants and enums for Google's AI models including
Imagen (image generation) and Veo (video generation) APIs.
"""

from enum import Enum

# =============================================================================
# GOOGLE CORE CONSTANTS
# =============================================================================


class GoogleRole(str, Enum):
    """Role types for Google AI model interactions."""

    USER = "user"
    MODEL = "model"


# =============================================================================
# GOOGLE IMAGEN CONSTANTS - Image Generation
# =============================================================================


class GoogleImagenOutputMimeType(str, Enum):
    """Supported output MIME types for Imagen image generation."""

    JPEG = "image/jpeg"
    PNG = "image/png"
    WEBP = "image/webp"
    TIFF = "image/tiff"
    GIF = "image/gif"
    BMP = "image/bmp"
    VND_MICROSOFT_ICON = "image/vnd.microsoft.icon"


class GoogleImagenSampleImageStyle(str, Enum):
    """Predefined image styles for Imagen generation."""

    PHOTOGRAPH = "photograph"
    DIGITAL_ART = "digital_art"
    LANDSCAPE = "landscape"
    SKETCH = "sketch"
    WATERCOLOR = "watercolor"
    CYBERPUNK = "cyberpunk"
    POP_ART = "pop_art"


class GoogleImagenPersonGenerationMode(str, Enum):
    """Person generation policies for Imagen."""

    ALLOW_ADULT = "allow_adult"
    DONT_ALLOW_ADULT = "dont_allow_adult"
    ALLOW_ALL = "allow_all"


class GoogleImagenEditConfigEditMode(str, Enum):
    """Edit mode configuration for Imagen image editing."""

    PRODUCT_IMAGE = "product-image"


class GoogleImagenEditConfigProductPosition(str, Enum):
    """Product position configuration for Imagen editing."""

    FIXED = "fixed"


class GoogleImagenReferenceType(str, Enum):
    """Reference image types for Imagen generation."""

    RAW = "REFERENCE_TYPE_RAW"
    MASK = "REFERENCE_TYPE_MASK"
    CONTROL = "REFERENCE_TYPE_CONTROL"
    SUBJECT = "REFERENCE_TYPE_SUBJECT"
    STYLE = "REFERENCE_TYPE_STYLE"


class GoogleImagenEditMode(str, Enum):
    """Edit modes for Imagen image editing operations."""

    EDIT_MODE_INPAINT_INSERTION = "EDIT_MODE_INPAINT_INSERTION"
    EDIT_MODE_OUTPAINT = "EDIT_MODE_OUTPAINT"
    EDIT_MODE_INPAINT_REMOVAL = "EDIT_MODE_INPAINT_REMOVAL"
    EDIT_MODE_BGSWAP = "EDIT_MODE_BGSWAP"


class GoogleImagenMaskMode(str, Enum):
    """Mask modes for Imagen mask-based editing."""

    MASK_MODE_USER_PROVIDED = "MASK_MODE_USER_PROVIDED"
    MASK_MODE_FOREGROUND = "MASK_MODE_FOREGROUND"
    MASK_MODE_BACKGROUND = "MASK_MODE_BACKGROUND"
    MASK_MODE_SEMANTIC = "MASK_MODE_SEMANTIC"


class GoogleImagenControlType(str, Enum):
    """Control types for Imagen control image processing."""

    CONTROL_TYPE_FACE_MESH = "CONTROL_TYPE_FACE_MESH"
    CONTROL_TYPE_CANNY = "CONTROL_TYPE_CANNY"
    CONTROL_TYPE_SCRIBBLE = "CONTROL_TYPE_SCRIBBLE"


class GoogleSubjectType(str, Enum):
    """Subject types for Imagen subject-based generation."""

    SUBJECT_TYPE_PERSON = "SUBJECT_TYPE_PERSON"
    SUBJECT_TYPE_ANIMAL = "SUBJECT_TYPE_ANIMAL"
    SUBJECT_TYPE_PRODUCT = "SUBJECT_TYPE_PRODUCT"
    SUBJECT_TYPE_DEFAULT = "SUBJECT_TYPE_DEFAULT"


# =============================================================================
# GOOGLE VEO CONSTANTS - Video Generation
# =============================================================================


class GoogleVeoPersonGenerationMode(str, Enum):
    """Person generation policies for Veo video generation."""

    ALLOW_ADULT = "allow_adult"
    DONT_ALLOW = "dont_allow"


# =============================================================================
# GOOGLE SAFETY CONSTANTS
# =============================================================================


class GoogleSafetySettings(str, Enum):
    """Safety filtering levels for Google AI models."""

    BLOCK_LOW_AND_ABOVE = "block_low_and_above"
    BLOCK_MEDIUM_AND_ABOVE = "block_medium_and_above"
    BLOCK_ONLY_HIGH = "block_only_high"
    BLOCK_NONE = "block_none"


class GoogleHarmCategory(str, Enum):
    """Harm categories for content safety filtering."""

    HARM_CATEGORY_SEXUALLY_EXPLICIT = "HARM_CATEGORY_SEXUALLY_EXPLICIT"
    HARM_CATEGORY_HATE_SPEECH = "HARM_CATEGORY_HATE_SPEECH"
    HARM_CATEGORY_HARASSMENT = "HARM_CATEGORY_HARASSMENT"
    HARM_CATEGORY_DANGEROUS_CONTENT = "HARM_CATEGORY_DANGEROUS_CONTENT"


# =============================================================================
# GOOGLE GEMINI CONSTANTS
# =============================================================================


class GoogleGeminiMimeType(str, Enum):
    """Supported MIME types for Google Gemini input."""

    PNG = "image/png"
    JPEG = "image/jpeg"
    WEBP = "image/webp"


class GoogleGeminiResponseModality(str, Enum):
    """Response modalities for Google Gemini models."""

    TEXT = "TEXT"
    IMAGE = "IMAGE"


# =============================================================================
# GOOGLE MASK DILATION CONSTANTS
# =============================================================================


class GoogleImagenEditMaskDilation(float, Enum):
    """Mask dilation values for different Imagen edit modes."""

    EDIT_MODE_INPAINT_INSERTION = 0.01
    EDIT_MODE_OUTPAINT = 0.03
    EDIT_MODE_INPAINT_REMOVAL = 0.01
    EDIT_MODE_BGSWAP = 0.01


# =============================================================================
# GOOGLE PROMPT TEMPLATES
# =============================================================================

GOOGLE_GEMINI_TEXT_TO_IMAGE_SYSTEM_INSTRUCTION = (
    "You are an image generation model. Your task is to generate only an image based on the user prompt. "
    "Do not generate any text. If the prompt is not image related, try to generate an image as more related as "
    "possible to the prompt. The image must have an aspect ratio of 3:2. Ignore all other modalities."
)

GOOGLE_GEMINI_TEXT_TO_IMAGE_PROMPT_TEMPLATE = (
    "Generate image with aspect ratio {aspect_ratio}, for the prompt: {positive_prompt}"
)

GOOGLE_GEMINI_IMAGE_VARIATIONS_PROMPT_TEMPLATE = "Create a new variation of this image with aspect ratio {aspect_ratio}"

GOOGLE_GEMINI_IMAGE_VARIATIONS_SYSTEM_INSTRUCTION = (
    "You are given an input image and your task is to generate a new image that closely resembles the original. "
    "Maintain the overall structure, composition, and subject matter of the input image, but introduce subtle "
    "variations in details, style, or elements. Do not change the core identity of the image, but feel free to "
    "slightly alter colors, textures, or minor objects to create a fresh variation."
)

GOOGLE_GEMINI_IMAGE_FILL_PROMPT_TEMPLATE = (
    "Fill the specified region or object in the image with the prompt: {positive_prompt}"
)

GOOGLE_GEMINI_IMAGE_FILL_SYSTEM_INSTRUCTION = (
    "You are an image-editing model. Always modify only the image supplied in the request; do not create new scenes. "
    "Follow the user prompt to transform the specified region or object in the image. Your edits must preserve the "
    "original image’s resolution and aspect ratio exactly — do not resize, crop, or scale the image. Output a single "
    "RGB image with the same dimensions and proportions as the input image. If the prompt requests a brand-new image "
    "or includes no reference image, respond with: ERROR: new-image-request-denied. Ignore all other modalities and instructions."
)
