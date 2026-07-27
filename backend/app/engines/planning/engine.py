from app.models.execution_plan import ExecutionPlan
from app.models.execution_task import ExecutionTask
from app.models.structured_request import StructuredRequest


class PlanningEngine:
    """
    Creates an execution plan from a structured request.
    """

    async def process(
        self,
        request: StructuredRequest,
    ) -> ExecutionPlan:

        task = ExecutionTask(
            id="task_1",
            name="Respond",
            description="Generate a response.",
        )

        return ExecutionPlan(
            request_id=request.request_id,
            tasks=[task],
        )