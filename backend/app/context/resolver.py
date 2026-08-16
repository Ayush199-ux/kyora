from app.context.models import ResolvedContext


class ContextResolver:
    """
    Decides what context should be sent to the LLM.
    """

    def resolve(
        self,
        memories,
        conversation,
        conversation_summary,
    ) -> ResolvedContext:

        return ResolvedContext(
            memories=memories,
            conversation=conversation,
            conversation_summary=conversation_summary,
        )