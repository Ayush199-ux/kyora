from app.conversation.formatter import ConversationFormatter
from app.conversation.models import ConversationMessage
from app.managers.ai.manager import AIManager
from app.conversation.validator import SummaryValidator
from app.conversation.cleaner import SummaryCleaner
from app.models.ai_tasks import AITask

class ConversationSummarizer:
    """
    Generates and updates a running conversation summary.
    """

    def __init__(self) -> None:
        self._ai = AIManager()
        self._formatter = ConversationFormatter()
        self._cleaner = SummaryCleaner()
        self._validator = SummaryValidator()

    async def summarize(
        self,
        current_summary: str,
        conversation: list[ConversationMessage],
    ) -> str:
        """
        Update the conversation summary using only the
        newly provided conversation.
        """

        conversation_text = self._formatter.format(
            conversation
        )

        prompt = f"""
You are Kyora's conversation memory system.

Your job is to maintain a concise, factual summary of an ongoing conversation.

You are creating a compact internal memory for an AI assistant.

Write a short natural-language summary that helps continue the conversation later.

Current Summary:
{current_summary}

New Conversation:
{conversation_text}

Focus on:

- important facts learned
- decisions made
- ongoing tasks
- user preferences
- unresolved questions

Do not describe the conversation itself.
Do not say "the conversation is about..."
Do not say "the participant..."
Do not analyze the dialogue.

Write as if you are updating your own memory.

Keep it under 5 sentences.
"""

        summary = await self._ai.generate_internal(
            prompt,
            task=AITask.SUMMARY,
        )

        summary = self._cleaner.clean(summary)

        is_valid, reason = self._validator.validate(
            summary
        )

        if not is_valid:
            print(f"Summary validation failed: {reason}")
            return current_summary

        return summary.strip()