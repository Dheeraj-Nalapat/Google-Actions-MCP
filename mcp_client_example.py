#!/usr/bin/env python3
"""
Example MCP Client for Google Image Generation Services

This example demonstrates how to use the Google Image Generation MCP server.
"""

import asyncio
import json
import base64
from pathlib import Path
from google_generation_service.generate_actions.factory import GoogleGenerateActionFactory


async def test_image_generation():
    """Test the image generation functionality."""
    print("Testing Google Image Generation MCP Server")
    print("=" * 50)

    # Initialize the factory (this is what the MCP server uses internally)
    factory = GoogleGenerateActionFactory()

    # Test 1: Basic image generation
    print("\n1. Testing basic image generation...")
    try:
        results = await factory.generate_text_to_image(
            prompt="A serene mountain landscape at sunset with a lake reflecting the sky",
            num_images=1,
            aspect_ratio="16:9",
            quality="standard",
        )

        print(f"✓ Generated {len(results)} image(s)")
        for i, result in enumerate(results):
            print(f"  Image {i+1}:")
            print(f"    - Model: {result.get('model')}")
            print(f"    - Prompt: {result.get('prompt')}")
            print(f"    - Aspect Ratio: {result.get('aspect_ratio')}")
            print(f"    - Image Size: {len(result.get('image', ''))} characters (base64)")

            # Save the image to a file for verification
            if result.get("image"):
                image_data = base64.b64decode(result["image"])
                output_path = f"generated_image_{i+1}.png"
                with open(output_path, "wb") as f:
                    f.write(image_data)
                print(f"    - Saved to: {output_path}")

    except Exception as e:
        print(f"❌ Error: {str(e)}")

    # Test 2: Multiple images with different aspect ratios
    print("\n2. Testing multiple images with different aspect ratios...")
    try:
        results = await factory.generate_text_to_image(
            prompt="A futuristic city skyline with flying cars and neon lights",
            num_images=2,
            aspect_ratio="1:1",
            quality="hd",
        )

        print(f"✓ Generated {len(results)} image(s)")
        for i, result in enumerate(results):
            print(f"  Image {i+1}:")
            print(f"    - Quality: {result.get('quality')}")
            print(f"    - Aspect Ratio: {result.get('aspect_ratio')}")

            # Save the image
            if result.get("image"):
                image_data = base64.b64decode(result["image"])
                output_path = f"futuristic_city_{i+1}.png"
                with open(output_path, "wb") as f:
                    f.write(image_data)
                print(f"    - Saved to: {output_path}")

    except Exception as e:
        print(f"❌ Error: {str(e)}")

    # Test 3: Portrait aspect ratio
    print("\n3. Testing portrait aspect ratio...")
    try:
        results = await factory.generate_text_to_image(
            prompt="A tall ancient tree in a mystical forest with sunlight filtering through leaves",
            num_images=1,
            aspect_ratio="9:16",
            quality="standard",
        )

        print(f"✓ Generated {len(results)} image(s)")
        for i, result in enumerate(results):
            print(f"  Image {i+1}:")
            print(f"    - Aspect Ratio: {result.get('aspect_ratio')}")

            # Save the image
            if result.get("image"):
                image_data = base64.b64decode(result["image"])
                output_path = f"mystical_tree_{i+1}.png"
                with open(output_path, "wb") as f:
                    f.write(image_data)
                print(f"    - Saved to: {output_path}")

    except Exception as e:
        print(f"❌ Error: {str(e)}")

    print("\n" + "=" * 50)
    print("Image generation tests completed!")
    print("Check the generated PNG files to verify the results.")


async def main():
    """Main function."""
    await test_image_generation()


if __name__ == "__main__":
    asyncio.run(main())
