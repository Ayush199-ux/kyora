from app.memory.manager import MemoryManager
from app.models.execution_context import ExecutionContext
from app.memory.decision_engine import MemoryDecisionEngine
from app.core.request_context import RequestContext
from app.core.request_lifecycle import RequestState
from app.engines.execution.engine import ExecutionEngine
from app.engines.planning.engine import PlanningEngine
from app.engines.understanding.engine import UnderstandingEngine
from app.models.execution_result import ExecutionResult
from app.models.request_session import RequestSession
from app.conversation.manager import ConversationManager
from app.core.request_context import RequestContext
from app.conversation.summarizer import ConversationSummarizer
from app.config.conversation import ConversationConfig
from app.context.resolver import ContextResolver
from app.managers.ai.manager import AIManager


class KyoraCore:
    """
    Central orchestrator of the Kyora platform.
    """

    def __init__(self) -> None:
        self.understanding_engine = UnderstandingEngine()
        self.planning_engine = PlanningEngine()
        self.execution_engine = ExecutionEngine()
        self.ai_manager = AIManager()
        self.memory_manager = MemoryManager(
            self.ai_manager
        )
        self.memory_decision_engine = MemoryDecisionEngine()
        self._conversation_manager = ConversationManager()
        self.conversation_summarizer = ConversationSummarizer()
        self.context_resolver = ContextResolver()

    async def process(
    self,
    context: RequestContext,
) -> ExecutionResult:
        """
        Process a user request through the complete Kyora pipeline.
        """
        print("========== ENTERING core.process ==========")

        context.session.add_user_message(
            context.user_input
        )

        # -----------------------------
        # Understanding
        # -----------------------------
        context.request.state = RequestState.UNDERSTANDING

        context.request.structured_request = (
            await self.understanding_engine.process(
                context.user_input
            )
        )

        memories = await self.memory_manager.search(
            context.request.structured_request.user_input
        )

        resolved = self.context_resolver.resolve(
            memories=memories,
            conversation=context.session.recent_messages(),
            conversation_summary=context.session.conversation_summary,
        )

        context.request.structured_request.context["resolved"] = resolved

        context.request.request_id = context.request.structured_request.request_id
        context.request.structured_request = context.request.structured_request

        # -----------------------------
        # Planning
        # -----------------------------
        context.request.state = RequestState.PLANNING

        context.request.execution_plan = (
            await self.planning_engine.process(
                context.request.structured_request
            )
        )

        print("\n========== EXECUTION PLAN ==========")

        for task in context.request.execution_plan.tasks:
            print("Type:", task.type)
            print("Payload:", task.payload)

        print("====================================\n")

        # -----------------------------
        # Execution
        # -----------------------------
        context.request.state = RequestState.EXECUTING

        execution_context = ExecutionContext(
        structured_request=context.request.structured_request,
        execution_plan=context.request.execution_plan,
        session=context.session,
        )

        context.request.execution_result = (
            await self.execution_engine.process(
                execution_context
            )
        )

        memory = await self.memory_decision_engine.process(
            context.request.structured_request.user_input
        )

        if memory:
            await self.memory_manager.store(memory)

        context.request.execution_result = context.request.execution_result

        context.request.state = RequestState.COMPLETED

        context.session.add_assistant_message(
            context.request.execution_result.output
        )

        print("\n===== SUMMARY DEBUG =====")
        print("Conversation length:", len(context.session.conversation))
        print("Should summarize:", context.session.should_summarize())
        print("=========================\n")

        if (
            context.session.should_summarize()
            and len(context.session.conversation) > ConversationConfig.RECENT_MESSAGES
        ):
            print("Calling ConversationSummarizer...")
            try:
                summary = await self.conversation_summarizer.summarize(
                    current_summary=context.session.conversation_summary,
                    conversation=context.session.unsummarized_messages(),
                )

                print("Summary")
                print(summary)

                context.session.conversation_summary = summary
                context.session.trim_conversation()
                context.session.mark_summarized()

            except Exception as e:
                print(f"Conversation summarization failed: {e}")

        for message in context.session.recent_messages():
            print(f"{message.role}: {message.content}")

        print("=============================\n")
        # -------------------------------------

        return context.request.execution_result