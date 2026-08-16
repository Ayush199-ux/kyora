import os


class GroqConfig:
    """
    Configuration for the Groq provider.
    """

    API_KEY = os.getenv("GROQ_API_KEY")

    GROQ_MODELS = {
    "chat": "llama-3.3-70b-versatile",
    "memory": "llama-3.1-8b-instant",
    "resolver": "llama-3.1-8b-instant",
    "summary": "llama-3.1-8b-instant",
    "planner": "llama-3.1-8b-instant",
    }

    TEMPERATURE = 0.7

    MAX_TOKENS = 2048

    TIMEOUT = 60


