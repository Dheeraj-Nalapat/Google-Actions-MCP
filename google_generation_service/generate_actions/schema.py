"""
Google AI Models Schemas

This module contains Pydantic models for Google's Imagen and Veo AI models,
defining the request/response structures for image and video generation.
"""

from pydantic import BaseModel, Field

from .constants import (
    GoogleGeminiMimeType,
    GoogleGeminiResponseModality,
    GoogleHarmCategory,
    GoogleImagenControlType,
    GoogleImagenEditConfigEditMode,
    GoogleImagenEditConfigProductPosition,
    GoogleImagenEditMode,
    GoogleImagenMaskMode,
    GoogleImagenOutputMimeType,
    GoogleImagenPersonGenerationMode,
    GoogleImagenReferenceType,
    GoogleImagenSampleImageStyle,
    GoogleRole,
    GoogleSafetySettings,
    GoogleSubjectType,
    GoogleVeoPersonGenerationMode,
)

# =============================================================================
# GOOGLE IMAGEN MODELS - Image Generation
# =============================================================================


class GoogleImagenBase64Image(BaseModel):
    """Base64 encoded image data for Imagen API."""

    bytes_base64_encoded: str = Field(description="Base64 encoded image bytes")


class GoogleImagenGCSUriImage(BaseModel):
    """Google Cloud Storage URI for image data."""

    gcs_uri: str = Field(description="Google Cloud Storage URI pointing to the image file")


class GoogleImagenMaskImageConfig(BaseModel):
    """Configuration for mask-based image editing."""

    mask_mode: GoogleImagenMaskMode = Field(
        default=GoogleImagenMaskMode.MASK_MODE_BACKGROUND, description="Mode for mask-based editing operations"
    )
    dilation: float | None = Field(
        None, ge=0.0, le=1.0, description="Dilation factor for the mask (expands mask boundaries)"
    )
    mask_classes: list[int] | None = Field(
        default=None, description="List of class IDs for semantic mask mode (MASK_MODE_SEMANTIC) "
    )


class GoogleImagenEditConfig(BaseModel):
    """Configuration for image editing operations."""

    edit_mode: GoogleImagenEditConfigEditMode = Field(
        default=GoogleImagenEditConfigEditMode.PRODUCT_IMAGE, description="Mode for image editing operations"
    )
    product_position: GoogleImagenEditConfigProductPosition = Field(
        default=GoogleImagenEditConfigProductPosition.FIXED,
        description="Position configuration for product image editing",
    )


class GoogleImagenOutputOptions(BaseModel):
    """Output configuration for generated images."""

    mime_type: GoogleImagenOutputMimeType = Field(description="MIME type for the output image format")
    compression_quality: int = Field(
        ge=0, le=100, description="Compression quality from 0-100 (higher = better quality)"
    )


class GoogleImagenControlImageConfig(BaseModel):
    """Configuration for control image processing."""

    control_type: GoogleImagenControlType | None = Field(
        default=None, description="Type of control image processing to apply"
    )
    enable_control_image_computation: bool = Field(
        default=False, description="Whether to enable control image computation"
    )


class GoogleSubjectImageConfig(BaseModel):
    """Configuration for subject-based image generation."""

    subject_description: str | None = Field(default=None, description="Text description of the subject to generate")
    subject_type: GoogleSubjectType = Field(
        default=GoogleSubjectType.SUBJECT_TYPE_DEFAULT, description="Type of subject for generation"
    )


class GoogleStyleImageConfig(BaseModel):
    """Configuration for style-based image generation."""

    style_description: str | None = Field(default=None, description="Text description of the style to apply")


class GoogleImagenReferenceImage(BaseModel):
    """Reference image configuration for generation."""

    reference_type: GoogleImagenReferenceType = Field(
        description="Type of reference image (mask, subject, style, etc.)"
    )
    reference_id: int = Field(description="Unique identifier for the reference image")
    reference_image: GoogleImagenBase64Image | None = Field(
        default=None, description="Base64 encoded reference image data"
    )
    mask_image_config: GoogleImagenMaskImageConfig | None = Field(
        default=None, description="Configuration for mask-based editing"
    )
    subject_image_config: GoogleSubjectImageConfig | None = Field(
        default=None, description="Configuration for subject-based generation"
    )
    style_image_config: GoogleStyleImageConfig | None = Field(
        default=None, description="Configuration for style-based generation"
    )


class GoogleImagenGeneralParameters(BaseModel):
    """Parameters for Imagen image generation/ image editing/ image customizing."""

    sample_count: int = Field(gt=0, description="Number of images to generate")
    seed: int | None = Field(
        default=None, description="Random seed for reproducible generation (not compatible with enhanced prompt)"
    )
    enhance_prompt: bool = Field(default=True, description="Whether to enhance the input prompt automatically")
    negative_prompt: str | None = Field(
        default=None,
        description="Text describing what to avoid in generation (not supported by imagen4 and image-3.0-generate-002)",
    )
    aspect_ratio: str | None = Field(
        default=None, description="Aspect ratio for the generated image (e.g., '1:1', '16:9')"
    )
    output_options: GoogleImagenOutputOptions | None = Field(
        default=None, description="Output format and quality configuration"
    )
    sample_image_style: GoogleImagenSampleImageStyle | None = Field(
        default=None, description="Style preset for generation (supported only by imagegeneration002)"
    )
    person_generation: GoogleImagenPersonGenerationMode | None = Field(
        default=GoogleImagenPersonGenerationMode.ALLOW_ADULT, description="Person generation policy"
    )
    language: str | None = Field(default=None, description="Language for prompt processing")
    safety_settings: GoogleSafetySettings = Field(
        default=GoogleSafetySettings.BLOCK_MEDIUM_AND_ABOVE, description="Safety filtering level for generated content"
    )
    add_watermark: bool = Field(default=False, description="Whether to add watermark to generated images")
    storage_uri: str | None = Field(default=None, description="Google Cloud Storage URI for storing generated images")
    include_rai_reason: bool = Field(
        default=False, description="Whether to include responsible AI reasoning in response"
    )
    include_safety_attributes: bool = Field(
        default=True, description="Whether to include safety attributes in response"
    )
    guidance_scale: int = Field(
        default=75, ge=1, le=100, description="Guidance scale for generation (higher = more prompt adherence)"
    )
    edit_mode: GoogleImagenEditMode | None = Field(default=None, description="Mode for image editing operations")
    edit_config: GoogleImagenEditConfig | None = Field(
        default=None, description="Configuration for image editing operations"
    )


class GoogleImagenUpscaleConfig(BaseModel):
    """Configuration for image upscaling."""

    upscale_factor: str = Field(description="Upscaling factor (e.g., '2x', '4x')")


class GoogleImagenUpscaleParameters(BaseModel):
    """Parameters for Imagen image upscaling."""

    sample_count: int = Field(default=1, description="Number of images to generate")
    mode: str = Field(default="upscale", description="Operation mode (upscale)")
    upscale_config: GoogleImagenUpscaleConfig = Field(description="Configuration for upscaling operation")
    output_options: GoogleImagenOutputOptions | None = Field(
        default=None, description="Output format and quality configuration"
    )
    storage_uri: str | None = Field(default=None, description="Google Cloud Storage URI for storing upscaled images")


class GoogleImagenInstance(BaseModel):
    """Input instance for Imagen generation."""

    prompt: str | None = Field(default=None, description="Text prompt describing what to generate")
    image: GoogleImagenBase64Image | GoogleImagenGCSUriImage | None = Field(
        default=None, description="Input image for editing or reference"
    )
    reference_images: list[GoogleImagenReferenceImage] | None = Field(
        default=None, description="List of reference images for generation"
    )


class GoogleImagenAPIPayload(BaseModel):
    """Request payload for Imagen API."""

    instances: list[GoogleImagenInstance] = Field(description="List of input instances for generation")
    parameters: GoogleImagenGeneralParameters | GoogleImagenUpscaleParameters = Field(
        description="Generation parameters (generation or upscaling)"
    )


# =============================================================================
# GOOGLE IMAGEN RESPONSE MODELS
# =============================================================================


class GoogleImagenSafetyAttributes(BaseModel):
    """Safety attributes for generated images."""

    categories: list[str] | None = Field(default=None, description="List of safety categories that were flagged")
    scores: list[float] | None = Field(default=None, description="Safety score (0.0 = safe, 1.0 = unsafe)")
    thresholds: list[float] | None = Field(default=None, description="Safety threshold used for filtering")
    reasons: list[str] | None = Field(default=None, description="Reason for safety filtering decision")


class GoogleImagenImageResponse(BaseModel):
    """Response for a single generated image."""

    bytes_base64_encoded: str | None = Field(default=None, description="Base64 encoded image data")
    mime_type: str | None = Field(default=None, description="MIME type of the generated image")
    rai_filtered_reason: str | None = Field(default=None, description="Reason if image was filtered by responsible AI")
    safety_attributes: GoogleImagenSafetyAttributes | None = Field(
        default=None, description="Safety attributes for the generated image"
    )


class GoogleImagenAPIResponse(BaseModel):
    """Response from Imagen API."""

    predictions: list[GoogleImagenImageResponse] = Field(description="List of generated image responses")


# =============================================================================
# GOOGLE GEMINI MODELS - Image Generation
# =============================================================================


class GoogleGeminiInlineData(BaseModel):
    """Inline data for the Gemini message."""

    mime_type: GoogleGeminiMimeType = Field(description="MIME type of the inline data")
    data: str = Field(description="Inline data for Gemini message")


class GoogleGeminiPart(BaseModel):
    """Part of the Gemini message."""

    text: str | None = Field(default=None, description="Text part of the Gemini message")
    inline_data: GoogleGeminiInlineData | None = Field(
        default=None, description="Inline data part of the Gemini message"
    )


class GoogleGeminiParts(BaseModel):
    """Parts of the Gemini message."""

    parts: list[GoogleGeminiPart] = Field(description="Parts of the Gemini message")


class GoogleGeminiContent(GoogleGeminiParts):
    """Content of the Gemini message."""

    role: GoogleRole = Field(default=GoogleRole.USER, description="Role of the Gemini message")


class GoogleGeminiSafetySetting(BaseModel):
    """Safety setting for the Gemini model."""

    category: GoogleHarmCategory = Field(
        default=GoogleHarmCategory.HARM_CATEGORY_SEXUALLY_EXPLICIT, description="Category of the safety setting"
    )
    threshold: GoogleSafetySettings = Field(
        default=GoogleSafetySettings.BLOCK_MEDIUM_AND_ABOVE, description="Threshold of the safety setting"
    )


class GoogleGeminiGenerationConfig(BaseModel):
    """Configuration for the Gemini model."""

    response_modalities: list[GoogleGeminiResponseModality] = Field(
        default=[GoogleGeminiResponseModality.TEXT, GoogleGeminiResponseModality.IMAGE],
        description="Response modalities for the Gemini model",
    )


class GoogleGeminiAPIPayload(BaseModel):
    """Request payload for the Gemini text to image API."""

    contents: GoogleGeminiContent = Field(description="Contents of the Gemini message")
    system_instruction: GoogleGeminiParts = Field(description="System instruction for the Gemini model")
    safety_settings: list[GoogleGeminiSafetySetting] = [
        GoogleGeminiSafetySetting(
            category=GoogleHarmCategory.HARM_CATEGORY_SEXUALLY_EXPLICIT,
            threshold=GoogleSafetySettings.BLOCK_MEDIUM_AND_ABOVE,
        ),
        GoogleGeminiSafetySetting(
            category=GoogleHarmCategory.HARM_CATEGORY_HATE_SPEECH,
            threshold=GoogleSafetySettings.BLOCK_MEDIUM_AND_ABOVE,
        ),
        GoogleGeminiSafetySetting(
            category=GoogleHarmCategory.HARM_CATEGORY_HARASSMENT,
            threshold=GoogleSafetySettings.BLOCK_MEDIUM_AND_ABOVE,
        ),
        GoogleGeminiSafetySetting(
            category=GoogleHarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT,
            threshold=GoogleSafetySettings.BLOCK_MEDIUM_AND_ABOVE,
        ),
    ]
    generation_config: GoogleGeminiGenerationConfig = Field(
        default=GoogleGeminiGenerationConfig(), description="Generation configuration for the Gemini model"
    )


# =============================================================================
# GOOGLE GEMINI MODEL RESPONSE
# =============================================================================


class GoogleGeminiError(BaseModel):
    """Error information from the Gemini model."""

    code: int = Field(description="Error code from the Gemini model")
    message: str = Field(description="Error message from the Gemini model")


class GoogleGeminiCandidate(BaseModel):
    """Candidate for the Gemini model."""

    content: GoogleGeminiContent = Field(description="Content of the Gemini message")


class GoogleGeminiAPIResponse(BaseModel):
    """Response from the Gemini text to image API."""

    candidates: list[GoogleGeminiCandidate] = Field(description="Candidates from the Gemini model")
    error: GoogleGeminiError | None = Field(default=None, description="Error information from the Gemini model")


# =============================================================================
# GOOGLE VEO MODELS - Video Generation
# =============================================================================


class GoogleVeoImage(BaseModel):
    """Image input for Veo video generation."""

    bytes_base64_encoded: str = Field(description="Base64 encoded image data")
    mime_type: str = Field(description="MIME type of the input image")


class GoogleVeoInstance(BaseModel):
    """Input instance for Veo video generation."""

    prompt: str | None = Field(default=None, description="Text prompt describing the video to generate")
    image: GoogleVeoImage | None = Field(default=None, description="Input image for video generation")


class GoogleVeoParameters(BaseModel):
    """Parameters for Veo video generation."""

    aspect_ratio: str | None = Field(
        default=None, description="Aspect ratio for the generated video (e.g., '16:9', '9:16')"
    )
    negative_prompt: str | None = Field(
        default=None, description="Text describing what to avoid in the generated video"
    )
    person_generation: GoogleVeoPersonGenerationMode = Field(
        default=GoogleVeoPersonGenerationMode.ALLOW_ADULT, description="Person generation policy for videos"
    )
    sample_count: int = Field(default=1, gt=0, description="Number of videos to generate")
    seed: int | None = Field(default=None, description="Random seed for reproducible generation")
    duration_seconds: int = Field(gt=0, description="Duration of the generated video in seconds")
    enhance_prompt: bool = Field(default=True, description="Whether to enhance the input prompt automatically")
    storage_uri: str | None = Field(default=None, description="Google Cloud Storage URI for storing generated videos")
    generate_audio: bool = Field(default=False, description="Whether to generate audio for the video")


class GoogleVeoAPIPayload(BaseModel):
    """Request payload for Veo API."""

    instances: list[GoogleVeoInstance] = Field(description="List of input instances for video generation")
    parameters: GoogleVeoParameters = Field(description="Video generation parameters")


# =============================================================================
# GOOGLE VEO RESPONSE MODELS
# =============================================================================


class GoogleVeoLROPayload(BaseModel):
    """Long-running operation payload for Veo."""

    operationName: str = Field(description="Name of the long-running operation")


class GoogleVeoBase64Video(BaseModel):
    """Base64 encoded video data."""

    bytes_base64_encoded: str = Field(description="Base64 encoded video data")
    mime_type: str | None = Field(default=None, description="MIME type of the video")


class GoogleVeoVideoResponse(BaseModel):
    """Response containing generated videos."""

    videos: list[GoogleVeoBase64Video] = Field(description="List of generated videos")
    rai_media_filtered_count: int | None = Field(
        default=None, description="Number of videos filtered by responsible AI"
    )
    rai_media_filtered_reasons: list[str] | None = Field(
        default=None, description="Reasons for responsible AI filtering"
    )


class GoogleVeoError(BaseModel):
    """Error information from Veo API."""

    message: str = Field(description="Error message describing what went wrong")


class GoogleVeoAPIResponse(BaseModel):
    """Response from Veo API (long-running operation)."""

    name: str = Field(description="Name of the operation")
    done: bool | None = Field(default=None, description="Whether the operation is complete")
    error: GoogleVeoError | None = Field(default=None, description="Error information if operation failed")
    response: GoogleVeoVideoResponse | None = Field(default=None, description="Video response if operation succeeded")
