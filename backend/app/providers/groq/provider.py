from app.interfaces.base_provider import BaseProvider
from app.providers.groq.client import GroqClient
from app.providers.groq.models import (
    GroqChatRequest,
)


class GroqProvider(BaseProvider):
    """
    Kyora implementation of the Groq provider.
    """

    def __init__(self) -> None:
        self.client = GroqClient()

    @property
    def name(self) -> str:
        return "groq"

    @property
    def supported_models(self) -> list[str]:
        return [
            "llama-3.3-70b-versatile",
        ]

    async def generate(
        self,
        prompt: str,
        **kwargs,
    ) -> str:

        request = GroqChatRequest(
            prompt=prompt,
        )

        response = await self.client.generate(request)

        return response.content

    async def health_check(self) -> bool:
        """
        For now, simply assume the provider is available.
        We'll improve this later.
        """
        return True