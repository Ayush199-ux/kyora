from app.interfaces.base_provider import BaseProvider
from app.providers.groq.client import GroqClient
from app.providers.groq.models import (
    GroqChatRequest,
    GroqChatResponse,
)
from app.models.chat_prompt import ChatPrompt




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
        prompt: ChatPrompt,
        **kwargs,
    ) -> str:

        request = GroqChatRequest(
            model=kwargs["model"],
            system_prompt=prompt.system_prompt,
            user_prompt=prompt.user_prompt,
        )

        response = await self.client.generate(request)
        
        return response.content

    async def generate_internal(
        self,
        prompt: str,
        **kwargs,
    ) -> str:
        """
        Execute an internal AI task.
        """

        request = GroqChatRequest(
            model=kwargs["model"],
            system_prompt="You are an internal reasoning engine for Kyora.",
            user_prompt=prompt,
        )

        response = await self.client.generate(request)

        return response.content
    
    async def health_check(self) -> bool:
        """
        For now, simply assume the provider is available.
        We'll improve this later.
        """
        return True