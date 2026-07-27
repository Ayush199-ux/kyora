from abc import ABC, abstractmethod
from typing import Any


class BaseProvider(ABC):
    """
    Base interface for every AI provider.
    """

    @property
    @abstractmethod
    def name(self) -> str:
        """Provider name."""
        pass

    @property
    @abstractmethod
    def supported_models(self) -> list[str]:
        """Supported models."""
        pass

    @abstractmethod
    async def generate(
        self,
        prompt: str,
        **kwargs: Any,
    ) -> str:
        """
        Generate a response from the provider.
        """
        pass

    @abstractmethod
    async def health_check(self) -> bool:
        """
        Check whether the provider is available.
        """
        pass