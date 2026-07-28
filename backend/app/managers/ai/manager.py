from app.providers.groq.provider import GroqProvider
from app.registries.provider.registry import ProviderRegistry


class AIManager:
    """
    Responsible for managing AI providers and generating responses.
    """

    def __init__(self) -> None:

        self._registry = ProviderRegistry()

        self._registry.register(GroqProvider())

    async def generate(
        self,
        prompt: str,
        provider_name: str = "groq",
    ) -> str:

        provider = self._registry.get_provider(provider_name)

        return await provider.generate(prompt)

    def available_providers(self) -> list[str]:

        return self._registry.list_providers()