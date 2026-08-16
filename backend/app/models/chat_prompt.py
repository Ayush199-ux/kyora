from dataclasses import dataclass


@dataclass
class ChatPrompt:
    system_prompt: str
    user_prompt: str