from app.core.request_context import RequestContext
from app.core.request_lifecycle import RequestState
from app.engines.execution.engine import ExecutionEngine
from app.engines.planning.engine import PlanningEngine
from app.engines.understanding.engine import UnderstandingEngine
from app.models.execution_result import ExecutionResult
from app.models.request_session import RequestSession


class KyoraCore:
    """
    Central orchestrator of the Kyora platform.
    """

    def __init__(self) -> None:
        self.understanding_engine = UnderstandingEngine()
        self.planning_engine = PlanningEngine()
        self.execution_engine = ExecutionEngine()

    async def process(self, user_input: str) -> ExecutionResult:
        """
        Process a user request through the complete Kyora pipeline.
        """

        session = RequestSession(request_id="pending")

        context = RequestContext(session=session)

        # -----------------------------
        # Understanding
        # -----------------------------
        context.session.state = RequestState.UNDERSTANDING

        structured_request = await self.understanding_engine.process(
            user_input
        )

        context.session.request_id = structured_request.request_id
        context.session.structured_request = structured_request

        # -----------------------------
        # Planning
        # -----------------------------
        context.session.state = RequestState.PLANNING

        execution_plan = await self.planning_engine.process(
            structured_request
        )

        context.session.execution_plan = execution_plan

        # -----------------------------
        # Execution
        # -----------------------------
        context.session.state = RequestState.EXECUTING

        execution_result = await self.execution_engine.process(
            execution_plan
        )

        context.session.execution_result = execution_result

        context.session.state = RequestState.COMPLETED

        return execution_result