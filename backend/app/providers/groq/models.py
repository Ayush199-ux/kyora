from dataclasses import dataclass


@dataclass(slots=True)
class GroqChatRequest:
    prompt: str


@dataclass(slots=True)
class GroqChatResponse:
    content: str