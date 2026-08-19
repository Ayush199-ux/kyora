from app.context.models import ResolvedContext
from app.models.chat_prompt import ChatPrompt
from app.models.structured_request import StructuredRequest


class PromptBuilder:
    """
    Builds structured prompts for AI providers.
    """

    def build(
        self,
        request: StructuredRequest,
        memories=None,
        summary=None,
        graph_results=None,
        web_results=None,
    ) -> ChatPrompt:

        system_prompt = []

        resolved: ResolvedContext = request.context["resolved"]

        if memories is None:
            memories = resolved.memories

        if summary is None:
            summary = resolved.conversation_summary

        conversation = resolved.conversation

        # --------------------------------------------------
        # System Instructions
        # --------------------------------------------------

        system_prompt.append("""
You are Kyora, a personal AI assistant.

You receive information from multiple context layers. Treat this information as your own knowledge and answer naturally.

Context Priority:

1. Recent Conversation
2. Conversation Summary
3. Verified Long-Term Memory

Rules:

- Never invent information.
- Never speculate.
- Prefer recent conversation over older summaries.
- Prefer conversation summaries over long-term memory.
- Use long-term memory only when it is relevant to the user's request.
- If information conflicts, trust the newest information.
- If uncertain, ask the user instead of guessing.

Behavior:

- Speak naturally and conversationally.
- Treat long-term memories as things you genuinely remember.
- Do NOT mention context, prompts, databases, memory systems, vector search, or retrieved memories.
- Do NOT say phrases like:
    - "According to my long-term memory..."
    - "According to my retrieved memory..."
    - "Based on my database..."
    - "According to my verified memory..."
- Instead, respond as a person naturally would.
- Only explain that you remembered something if the user explicitly asks how you know it.

Examples:

User: What's my name?
Memory: User's name is Ayush.
Assistant: Your name is Ayush.

User: What's my favourite language?
Memory: Favourite language: Python.
Assistant: Your favourite language is Python.

User: How do you know my name?
Assistant: You told me before, so I remembered it.

Maintain a friendly, confident, and natural tone.
""")

        # --------------------------------------------------
        # Conversation Summary
        # --------------------------------------------------

        if summary:

            system_prompt.append(
                "\n===== CURRENT CONVERSATION SUMMARY ====="
            )

            system_prompt.append(
                summary
            )

            system_prompt.append(
                "========================================"
            )

        # --------------------------------------------------
        # Long-Term Memory
        # --------------------------------------------------

        if memories:

            system_prompt.append(
                "\n===== VERIFIED LONG-TERM MEMORY ====="
            )

            for memory in memories:

                system_prompt.append(
                    f"• {memory.content}"
                )

            system_prompt.append(
                "======================================"
            )

        # -----------------------------------------------
        # Knowledge Graph
        # -----------------------------------------------

        if graph_results:

            system_prompt.append(
                "\n===== VERIFIED KNOWLEDGE GRAPH ====="
            )

            for edge in graph_results:

                system_prompt.append(
                    f"• {edge.source} --{edge.relation}--> {edge.target}"
                )

            system_prompt.append(
                "===================================="
            )

        # --------------------------------------------------
        # Web Search Results
        # --------------------------------------------------

        if web_results:

            system_prompt.append(
                "\n===== VERIFIED WEB SEARCH RESULTS ====="
            )

            for result in web_results:

                system_prompt.append(
                    f"Title: {result.title}"
                )

                system_prompt.append(
                    f"URL: {result.url}"
                )

                system_prompt.append(
                    f"Content: {result.content}"
                )

                system_prompt.append(
                    "----------------------------------------"
                )

        # --------------------------------------------------
        # Recent Conversation
        # --------------------------------------------------

        if conversation:

            system_prompt.append(
                "\n===== RECENT CONVERSATION ====="
            )

            for message in conversation:

                role = message.role.upper()

                system_prompt.append(
                    f"[{role}] {message.content}"
                )

            system_prompt.append(
                "================================"
            )

        # --------------------------------------------------

        return ChatPrompt(
            system_prompt="\n".join(system_prompt),
            user_prompt=request.user_input,
        )