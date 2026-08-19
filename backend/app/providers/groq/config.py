import os


class GroqConfig:
    """
    Configuration for the Groq provider.
    """

    API_KEY = os.getenv("GROQ_API_KEY")

    GROQ_MODELS = {
    "chat": "openai/gpt-oss-120b",
    "planner": "openai/gpt-oss-120b",
    "memory": "openai/gpt-oss-20b",
    "summary": "openai/gpt-oss-20b",
    "resolver": "openai/gpt-oss-20b",
    "graph": "openai/gpt-oss-20b",
    }

    TEMPERATURE = 0.7

    MAX_TOKENS = 2048

    TIMEOUT = 60


