from app.conversation.models import ConversationMessage


class ConversationStore:
    """
    Stores conversation messages for the current session.
    """

    def __init__(self) -> None:
        self._messages: list[ConversationMessage] = []

    def add(
        self,
        message: ConversationMessage,
    ) -> None:
        """
        Add a message to the conversation.
        """
        self._messages.append(message)

    def get_all(
        self,
    ) -> list[ConversationMessage]:
        """
        Return all conversation messages.
        """
        return self._messages.copy()

    def clear(
        self,
    ) -> None:
        """
        Clear the conversation.
        """
        self._messages.clear()