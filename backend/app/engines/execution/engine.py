from app.models.execution_plan import ExecutionPlan
from app.models.execution_result import ExecutionResult


class ExecutionEngine:
    """
    Executes an execution plan.
    """

    async def process(
        self,
        plan: ExecutionPlan,
    ) -> ExecutionResult:

        return ExecutionResult(
            success=True,
            message="Execution completed successfully.",
            output="Hello from Kyora!",
        )