from app.interfaces.base_provider import BaseProvider


class ProviderRegistry:
    """
    Stores and manages all available AI providers.
    """

    def __init__(self) -> None:
        self._providers: dict[str, BaseProvider] = {}

    def register(self, provider: BaseProvider) -> None:
        """
        Register a provider.
        """
        self._providers[provider.name] = provider

    def get_provider(self, name: str) -> BaseProvider:
        """
        Return a provider by name.
        """
        if name not in self._providers:
            raise ValueError(f"Provider '{name}' is not registered.")

        return self._providers[name]

    def list_providers(self) -> list[str]:
        """
        Return all registered provider names.
        """
        return list(self._providers.keys())