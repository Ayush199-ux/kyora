from dataclasses import dataclass

from app.conversation.models import ConversationMessage
from app.memory.models import Memory


@dataclass(slots=True)
class ResolvedContext:
    """
    Final context sent to PromptBuilder.
    """

    memories: list[Memory]

    conversation: list[ConversationMessage]

    conversation_summary: str