# Google GenAI Generation Service

This project implements text-to-image and packshot-to-image generation flows using the Google GenAI SDK, following the patterns established in the existing codebase.

## Overview

The service provides two main generation capabilities:

1. **Text-to-Image**: Generate images from text prompts using Google's Imagen models
2. **Packshot-to-Image**: Transform product packshots into lifestyle images using Google's Gemini models

## Architecture

### Core Components

- **Base Model** (`google_generation_service/generate_actions/base_model.py`): Abstract base class with Google GenAI client initialization
- **Schemas** (`google_generation_service/schemas/`): Pydantic schemas for input validation
- **Providers** (`google_generation_service/generate_actions/`): Implementation classes for each generation type
- **Factory** (`google_generation_service/generate_actions/factory.py`): Factory pattern for creating and managing providers

### File Structure

```
google_generation_service/
├── generate_actions/
│   ├── base_model.py              # Base class with Google GenAI client
│   ├── factory.py                 # Factory for creating providers
│   ├── text_to_image/
│   │   ├── __init__.py
│   │   └── provider.py            # Text-to-image implementation
│   └── packshot_to_image/
│       ├── __init__.py
│       └── provider.py            # Packshot-to-image implementation
├── schemas/
│   ├── text_to_image.py           # Text-to-image input schema
│   ├── packshot_to_image.py       # Packshot-to-image input schema
│   └── parameters/                # Reusable parameter definitions
└── utils/
    └── image.py                   # Image utility functions
```

## Installation

1. Install dependencies:

```bash
poetry install
```

2. Set up Google Cloud authentication:

```bash
export GOOGLE_APPLICATION_CREDENTIALS="/path/to/your/service-account-key.json"
```

## Usage

### Text-to-Image Generation

```python
import asyncio
from google_generation_service.generate_actions.factory import GoogleGenerateActionFactory
from google_generation_service.schemas.text_to_image import TextToImageSchema

async def generate_image():
    # Create schema
    schema = TextToImageSchema(
        positive_prompt="A majestic dragon flying over a medieval castle at sunset",
        negative_prompt="blurry, low quality, distorted",
        dimensions={"width": 1024, "height": 1024},
        aspect_ratio="1:1",
        sample_count=1,
        enhance_prompt=True,
        seed=42,
        tracking_id="my_generation_001"
    )

    # Generate image
    factory = GoogleGenerateActionFactory()
    results = await factory.generate_text_to_image(schema)

    # Process results
    for result in results:
        print(f"Generated image: {result['image'][:100]}...")  # Base64 data
        print(f"Model: {result['model']}")
        print(f"Tracking ID: {result['tracking_id']}")

asyncio.run(generate_image())
```

### Packshot-to-Image Generation

```python
import asyncio
from google_generation_service.generate_actions.factory import GoogleGenerateActionFactory
from google_generation_service.schemas.packshot_to_image import PackshotToImageSchema

async def transform_packshot():
    # Create schema
    schema = PackshotToImageSchema(
        packshot_image="https://example.com/product-packshot.jpg",
        positive_prompt="Transform this product into a lifestyle scene with people using it in a modern kitchen",
        negative_prompt="blurry, low quality, distorted",
        dimensions={"width": 1024, "height": 1024},
        aspect_ratio="1:1",
        sample_count=1,
        enhance_prompt=True,
        seed=42,
        tracking_id="packshot_transform_001"
    )

    # Generate image
    factory = GoogleGenerateActionFactory()
    results = await factory.generate_packshot_to_image(schema)

    # Process results
    for result in results:
        print(f"Generated image: {result['image'][:100]}...")  # Base64 data
        print(f"Model: {result['model']}")
        print(f"Packshot: {result['packshot_image']}")

asyncio.run(transform_packshot())
```

## Models Used

### Text-to-Image

- **Model**: `imagen-3.0-ultra-001`
- **Capabilities**: High-quality image generation from text prompts
- **Features**:
  - Multiple aspect ratios
  - Prompt enhancement
  - Seed control for reproducibility
  - Negative prompts

### Packshot-to-Image

- **Model**: `gemini-2.0-flash-exp`
- **Capabilities**: Content generation with image input
- **Features**:
  - Image + text input
  - Creative transformation
  - Style preservation
  - Context-aware generation

## Configuration

### Environment Variables

- `GOOGLE_APPLICATION_CREDENTIALS`: Path to Google Cloud service account key file
- `GOOGLE_CLOUD_PROJECT`: Google Cloud project ID (optional, uses default if not set)

### Model Configuration

You can customize model parameters in the provider classes:

```python
# In text_to_image/provider.py
class GoogleTextToImageProvider(GoogleModel):
    def __init__(self, model_name: str = "imagen-3.0-ultra-001", model_version: str = "1.0"):
        super().__init__(model_name, model_version)

# In packshot_to_image/provider.py
class GooglePackshotToImageProvider(GoogleModel):
    def __init__(self, model_name: str = "gemini-2.0-flash-exp", model_version: str = "1.0"):
        super().__init__(model_name, model_version)
```

## Error Handling

The service includes comprehensive error handling:

- **SDK Errors**: Wrapped in custom exceptions with descriptive messages
- **Validation Errors**: Pydantic schema validation
- **Authentication Errors**: Clear messages for credential issues
- **Network Errors**: Retry logic for transient failures

## Testing

Run the test suite:

```bash
python test_google_generation.py
```

Or run individual examples:

```bash
python example_usage.py
```

## Dependencies

- `google-genai`: Google GenAI SDK
- `pydantic`: Data validation
- `Pillow`: Image processing
- `asyncio`: Asynchronous operations

## Integration with Existing Codebase

The implementation follows the existing patterns:

1. **Schema-based validation**: Uses Pydantic schemas for input validation
2. **Factory pattern**: Centralized provider management
3. **Async operations**: All generation is asynchronous
4. **Error handling**: Consistent exception handling
5. **Parameter system**: Reusable parameter definitions

## Future Enhancements

1. **Additional Models**: Support for more Google GenAI models
2. **Batch Processing**: Efficient handling of multiple requests
3. **Caching**: Result caching for improved performance
4. **Monitoring**: Integration with monitoring and logging systems
5. **Rate Limiting**: Request rate limiting and queuing

## Troubleshooting

### Common Issues

1. **Authentication Errors**:

   - Ensure `GOOGLE_APPLICATION_CREDENTIALS` is set correctly
   - Verify the service account has the necessary permissions

2. **Import Errors**:

   - Make sure all dependencies are installed: `poetry install`
   - Check Python path includes the project root

3. **Model Errors**:
   - Verify the model names are correct and available
   - Check Google Cloud project quotas and limits

### Debug Mode

Enable debug logging by setting the log level:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## Contributing

1. Follow the existing code style and patterns
2. Add tests for new functionality
3. Update documentation for any changes
4. Ensure all imports are properly handled
5. Test with actual Google Cloud credentials

## License

This project follows the same license as the parent codebase.
