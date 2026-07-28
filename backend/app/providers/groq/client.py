from groq import AsyncGroq

from app.providers.groq.config import GroqConfig
from app.providers.groq.models import (
    GroqChatRequest,
    GroqChatResponse,
)


class GroqClient:
    """
    Handles direct communication with the Groq API.
    """

    def __init__(self) -> None:

        if not GroqConfig.API_KEY:
            raise RuntimeError(
                "GROQ_API_KEY is not set."
            )

        self.client = AsyncGroq(
            api_key=GroqConfig.API_KEY
        )

    async def generate(
        self,
        request: GroqChatRequest,
    ) -> GroqChatResponse:

        response = await self.client.chat.completions.create(
            model=GroqConfig.DEFAULT_MODEL,
            messages=[
                {
                    "role": "user",
                    "content": request.prompt,
                }
            ],
            temperature=GroqConfig.TEMPERATURE,
            max_tokens=GroqConfig.MAX_TOKENS,
        )

        return GroqChatResponse(
            content=response.choices[0].message.content
        )