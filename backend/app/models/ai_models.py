from enum import Enum


class AIModel(str, Enum):

    CHAT = "llama-3.3-70b-versatile"

    MEMORY = "llama-3.1-8b-instant"

    RESOLVER = "llama-3.1-8b-instant"

    SUMMARY = "llama-3.1-8b-instant"