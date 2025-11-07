import asyncio
from abc import ABC, abstractmethod
from typing import Any

from google import genai

from google_generation_service.config import google_auth_config
from google_generation_service.utils import get_logger


logger = get_logger(__name__)


class GoogleModel(ABC):
    """Base class for all Google models with common functionality."""

    def __init__(self, model_name: str):
        self.model_name = model_name

        if google_auth_config["GOOGLE_APPLICATION_CREDENTIALS"]:
            project = google_auth_config["GOOGLE_CLOUD_PROJECT"]
            location = google_auth_config["GOOGLE_CLOUD_LOCATION"]
            self._client = genai.Client(vertexai=True, project=project, location=location)
            logger.info("Initialized Google client with google application credentials")
        elif google_auth_config["GOOGLE_API_KEY"]:
            api_key = google_auth_config["GOOGLE_API_KEY"]
            self._client = genai.Client(api_key=api_key)
            logger.info("Initialized Google client with google api key")
        else:
            raise ValueError(
                "No authentication method found. Please set either GOOGLE_APPLICATION_CREDENTIALS "
                "for Google Cloud authentication or GOOGLE_API_KEY for API key authentication."
            )

    @abstractmethod
    async def generate(self, schema: Any) -> Any:
        """Generate content based on the provided schema."""
        raise NotImplementedError("Subclasses must implement this method.")

    async def _wait_for_operation(self, operation, poll_interval: int = 15):
        """Wait for a long-running operation to complete."""
        while not operation.done:
            await asyncio.sleep(poll_interval)
            operation = self._client.operations.get(operation)
        return operation

    def _handle_sdk_error(self, error: Exception, operation: str) -> Exception:
        """Handle SDK-specific errors and convert to appropriate exceptions."""
        error_msg = f"Failed to {operation}: {str(error)}"
        return Exception(error_msg)
