from app.memory.embeddings import BaseEmbeddingProvider


class EmbeddingManager:
    """
    Manages text embedding providers.
    """

    def __init__(
        self,
        provider: BaseEmbeddingProvider,
    ) -> None:
        self._provider = provider

    async def embed(
        self,
        text: str,
    ) -> list[float]:
        """
        Generate an embedding for the given text.
        """
        return await self._provider.embed(text)