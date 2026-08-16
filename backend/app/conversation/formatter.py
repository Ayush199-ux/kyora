from app.conversation.models import ConversationMessage


class ConversationFormatter:
    """
    Formats conversation messages before sending them to the LLM.
    """

    def format(
        self,
        conversation: list[ConversationMessage],
    ) -> str:

        return "\n".join(
            f"{message.role.capitalize()}: {message.content}"
            for message in conversation
        )