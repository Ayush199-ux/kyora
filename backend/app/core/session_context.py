from dataclasses import dataclass, field
from typing import Any
import uuid

from app.conversation.models import ConversationMessage
from app.memory.models import Memory
from app.config.conversation import ConversationConfig


@dataclass(slots=True)
class SessionContext:
    """
    Represents one active user session.
    """

    session_id: str = field(
        default_factory=lambda: str(uuid.uuid4())
    )

    user_id: str = "default"

    conversation: list[ConversationMessage] = field(
        default_factory=list
    )

    conversation_summary: str = ""
    summarized_messages: int = 0

    retrieved_memories: list[Memory] = field(
        default_factory=list
    )

    metadata: dict[str, Any] = field(
        default_factory=dict
    )

    def add_user_message(
        self,
        content: str,
    ) -> None:

        self.conversation.append(
            ConversationMessage(
                role="user",
                content=content,
            )
        )

    def add_assistant_message(
        self,
        content: str,
    ) -> None:

        self.conversation.append(
            ConversationMessage(
                role="assistant",
                content=content,
            )
        )

    def recent_messages(
        self,
        limit: int = 10,
    ) -> list[ConversationMessage]:

        return self.conversation[-limit:]

    def unsummarized_messages(
        self,
    ) -> list[ConversationMessage]:
        """
        Return only the conversation messages that
        have not yet been summarized.
        """

        return self.conversation[
            self.summarized_messages:
        ]

    def mark_summarized(
        self,
    ) -> None:
        """
        Mark all current conversation messages
        as summarized.
        """

        self.summarized_messages = len(
            self.conversation
        )

    def should_summarize(
            self,
            threshold: int = ConversationConfig.SUMMARY_TRIGGER,
        ) -> bool:
            """
            Return True if the conversation should be summarized.
            """
    
            return (
                len(self.unsummarized_messages())
                >= threshold
            )

    def trim_conversation(
        self,
        keep_last = ConversationConfig.RECENT_MESSAGES,
    ) -> None:
        """
        Keep only the most recent conversation messages.
        """

        if len(self.conversation) <= keep_last:
            return

        self.conversation = self.conversation[-keep_last:]
        self.summarized_messages = 0