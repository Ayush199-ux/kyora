class GroqProviderError(Exception):
    """Base Groq provider exception."""


class GroqAuthenticationError(GroqProviderError):
    """Invalid API key."""


class GroqRateLimitError(GroqProviderError):
    """Rate limit exceeded."""


class GroqTimeoutError(GroqProviderError):
    """Provider timeout."""