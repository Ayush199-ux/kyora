from app.conversation.models import ConversationMessage
from app.conversation.store import ConversationStore


class ConversationManager:
    """
    Manages the current conversation session.
    """

    def __init__(self) -> None:
        self._store = ConversationStore()

    def add_user_message(
        self,
        content: str,
    ) -> None:
        """
        Store a user message.
        """
        self._store.add(
            ConversationMessage(
                role="user",
                content=content,
            )
        )

    def add_assistant_message(
        self,
        content: str,
    ) -> None:
        """
        Store an assistant message.
        """
        self._store.add(
            ConversationMessage(
                role="assistant",
                content=content,
            )
        )

    def get_history(
        self,
    ) -> list[ConversationMessage]:
        """
        Return the complete conversation history.
        """
        return self._store.get_all()

    def clear(
        self,
    ) -> None:
        """
        Clear the current conversation.
        """
        self._store.clear()