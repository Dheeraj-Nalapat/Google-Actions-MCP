# Google Image Generation MCP Server

A Model Context Protocol (MCP) server that provides image generation and editing services using Google's Imagen models.

## Features

- **Text-to-Image Generation**: Generate high-quality images from text prompts using Google's Imagen 4 model
- **Multiple Aspect Ratios**: Support for various aspect ratios (1:1, 16:9, 9:16, 4:3, 3:4)
- **Quality Options**: Standard and HD quality settings
- **Batch Generation**: Generate multiple images in a single request
- **Prompt Enhancement**: Automatic prompt enhancement for better results
- **Extensible Architecture**: Easy to add new models and capabilities

## Prerequisites

1. **Python 3.11+**
2. **Google Cloud Credentials**: Set up authentication for Google Cloud services
3. **Dependencies**: Install required packages using Poetry

## Installation

1. **Clone the repository**:

   ```bash
   git clone <repository-url>
   cd google_generation_server
   ```

2. **Install dependencies**:

   ```bash
   poetry install
   ```

3. **Set up authentication**:
   - Place your Google Cloud credentials in the `resources/` directory
   - Ensure `GOOGLE_APPLICATION_CREDENTIALS` environment variable points to your credentials file

## Configuration

### Authentication Setup

The server supports two authentication methods:

1. **Application Default Credentials** (Recommended):

   ```bash
   export GOOGLE_APPLICATION_CREDENTIALS="./resources/application_default_credentials.json"
   ```

2. **Service Account Key**:
   ```bash
   export GOOGLE_APPLICATION_CREDENTIALS="./resources/service_account.json"
   ```

### MCP Configuration

Create an `mcp_config.json` file:

```json
{
  "mcpServers": {
    "google-image-generation": {
      "command": "python",
      "args": ["mcp_server.py"],
      "env": {
        "GOOGLE_APPLICATION_CREDENTIALS": "./resources/application_default_credentials.json"
      }
    }
  }
}
```

## Usage

### Running the MCP Server

```bash
python mcp_server.py
```

### Available Tools

#### 1. `generate_image`

Generate images from text prompts.

**Parameters**:

- `prompt` (required): Text description of what to generate
- `num_images` (optional): Number of images to generate (1-4, default: 1)
- `aspect_ratio` (optional): Aspect ratio ("1:1", "16:9", "9:16", "4:3", "3:4", default: "1:1")
- `quality` (optional): Quality setting ("standard", "hd", default: "standard")
- `enhance_prompt` (optional): Whether to enhance the prompt (default: true)
- `negative_prompt` (optional): Text describing what to avoid
- `seed` (optional): Random seed for reproducible generation
- `style` (optional): Style preset to apply

**Example**:

```json
{
  "name": "generate_image",
  "arguments": {
    "prompt": "A beautiful sunset over a mountain landscape with vibrant colors",
    "num_images": 2,
    "aspect_ratio": "16:9",
    "quality": "hd"
  }
}
```

#### 2. `get_available_models`

Get list of available models and their capabilities.

**Example**:

```json
{
  "name": "get_available_models",
  "arguments": {}
}
```

#### 3. `get_model_info`

Get detailed information about a specific model.

**Parameters**:

- `model_name` (required): Name of the model

**Example**:

```json
{
  "name": "get_model_info",
  "arguments": {
    "model_name": "imagen-4.0-generate-preview-06-06"
  }
}
```

### Response Format

All tools return responses in the following format:

```json
{
  "success": true,
  "results": [...],
  "message": "Success message"
}
```

For image generation, the `results` array contains:

```json
{
  "image": "base64_encoded_image_data",
  "model": "imagen-4.0-generate-preview-06-06",
  "prompt": "original_prompt",
  "aspect_ratio": "16:9",
  "quality": "hd",
  "image_index": 0
}
```

## Testing

### Run the Test Suite

```bash
python test_generation_flow.py
```

### Run the Client Example

```bash
python mcp_client_example.py
```

This will generate several test images and save them as PNG files.

## Architecture

### Core Components

1. **Factory Pattern**: `GoogleGenerateActionFactory` manages different generation actions
2. **Provider Pattern**: `GoogleTextToImageAction` handles the actual API calls
3. **Schema Validation**: Pydantic models ensure data integrity
4. **Base Model**: Common functionality for all Google models

### File Structure

```
google_generation_server/
├── google_generation_service/
│   ├── generate_actions/
│   │   ├── factory.py              # Main factory for generation actions
│   │   ├── base_model.py           # Base class for Google models
│   │   └── text_to_image/
│   │       └── provider.py         # Text-to-image implementation
│   ├── parameters/
│   │   └── text_to_image.py        # Pydantic schemas
│   └── utils/
│       └── image.py                # Image utility functions
├── resources/                      # Credentials and configuration
├── mcp_server.py                   # MCP server implementation
├── mcp_client_example.py           # Example client usage
└── test_generation_flow.py         # Test suite
```

## Supported Models

### Current Models

- **imagen-4.0-generate-preview-06-06**: Google's latest Imagen 4 model
  - Text-to-image generation
  - High-resolution output
  - Enhanced prompt processing
  - Multiple aspect ratios
  - Standard and HD quality

### Planned Models

- **imagen-3.0-capability-001**: For image editing and manipulation
- **imagen-3.0-upscale-001**: For image upscaling

## Error Handling

The server includes comprehensive error handling:

- **Authentication Errors**: Clear messages for credential issues
- **API Errors**: Proper handling of Google API errors
- **Validation Errors**: Input validation with helpful error messages
- **Rate Limiting**: Automatic retry logic for rate-limited requests

## Performance Considerations

- **Async Operations**: All operations are asynchronous for better performance
- **Connection Pooling**: Efficient connection management
- **Caching**: Response caching for repeated requests
- **Batch Processing**: Support for generating multiple images efficiently

## Security

- **Credential Management**: Secure handling of Google Cloud credentials
- **Input Validation**: Strict validation of all inputs
- **Error Sanitization**: Safe error messages without sensitive information
- **Rate Limiting**: Protection against abuse

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## License

[Add your license information here]

## Support

For issues and questions:

1. Check the [Issues](link-to-issues) page
2. Review the documentation
3. Contact the maintainers

## Roadmap

### Phase 1 (Current)

- ✅ Text-to-image generation
- ✅ Basic MCP server implementation
- ✅ Authentication setup

### Phase 2 (Planned)

- 🔄 Image editing capabilities
- 🔄 Image upscaling
- 🔄 Batch processing improvements

### Phase 3 (Future)

- 📋 Video generation support
- 📋 Advanced editing features
- 📋 Custom model support
- 📋 Web interface
