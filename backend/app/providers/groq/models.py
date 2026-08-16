from dataclasses import dataclass


@dataclass(slots=True)
class GroqChatRequest:
    model: str
    system_prompt: str
    user_prompt: str


@dataclass(slots=True)
class GroqChatResponse:
    content: str