from abc import ABC, abstractmethod
from typing import Any


class BaseProvider(ABC):
    """
    Base interface that every AI provider must implement.
    """

    @property
    @abstractmethod
    def name(self) -> str:
        """Human-readable provider name."""
        raise NotImplementedError

    @property
    @abstractmethod
    def supported_models(self) -> list[str]:
        """Models supported by this provider."""
        raise NotImplementedError

    @abstractmethod
    async def generate(
        self,
        prompt: str,
        **kwargs: Any,
    ) -> str:
        """
        Generate a response from the provider.
        """
        raise NotImplementedError

    @abstractmethod
    async def health_check(self) -> bool:
        """
        Verify that the provider is available.
        """
        raise NotImplementedError