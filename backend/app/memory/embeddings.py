from abc import ABC, abstractmethod


class BaseEmbeddingProvider(ABC):
    """
    Base interface for embedding providers.
    """

    @abstractmethod
    async def embed(
        self,
        text: str,
    ) -> list[float]:
        """
        Convert text into a vector embedding.
        """
        ...