"""OpenAI API client wrapper."""

from openai import OpenAI


class ChatClient:
    """Client for interacting with OpenAI Chat Completions API."""

    def __init__(self, api_key: str, model: str = "gpt-4o-mini"):
        """
        Initialize OpenAI client.

        Args:
            api_key: OpenAI API key
            model: Model name to use for completions
        """
        self.client = OpenAI(api_key=api_key)
        self.model = model

    def chat(self, messages: list[dict[str, str]]) -> str:
        """
        Send messages to OpenAI and get response.

        Args:
            messages: List of message dicts with 'role' and 'content'

        Returns:
            Assistant's response text

        Raises:
            Exception: If API call fails
        """
        response = self.client.chat.completions.create(
            model=self.model, messages=messages
        )

        return response.choices[0].message.content or ""
