from app.managers.ai.manager import AIManager
from app.models.execution_plan import ExecutionPlan
from app.models.execution_result import ExecutionResult


class ExecutionEngine:
    """
    Executes an execution plan.
    """
    def __init__(self) -> None:
        self._ai_manager = AIManager()

    async def process(
        self,
        plan: ExecutionPlan,
    ) -> ExecutionResult:

        output = ""

        for task in plan.tasks:

            if task.type == "ai":

                output = await self._ai_manager.generate(
                    prompt=task.payload["prompt"]
                )

                task.status = "completed"

            else:

                raise ValueError(
                    f"Unsupported task type: {task.type}"
                )

        return ExecutionResult(
            success=True,
            message="Execution completed successfully.",
            output=output,
        )

