import os


class GroqConfig:
    """
    Configuration for the Groq provider.
    """

    API_KEY = os.getenv("GROQ_API_KEY")

    DEFAULT_MODEL = "llama-3.3-70b-versatile"

    TEMPERATURE = 0.7

    MAX_TOKENS = 2048

    TIMEOUT = 60


