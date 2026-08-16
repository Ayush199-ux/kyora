from app.models.execution_plan import ExecutionPlan
from app.models.execution_task import ExecutionTask
from app.models.structured_request import StructuredRequest
from app.managers.ai.manager import AIManager
from app.engines.planning.parser import PlanningParser
from app.models.chat_prompt import ChatPrompt
from app.models.ai_tasks import AITask
from app.engines.planning.prompts import PLANNER_SYSTEM_PROMPT


class PlanningEngine:
    """
    Creates an execution plan from a structured request.
    """

    def __init__(self):
        self._ai = AIManager()
        self._parser = PlanningParser()

    async def process(
        self,
        request: StructuredRequest,
    ) -> ExecutionPlan:

        prompt = ChatPrompt(
            system_prompt=PLANNER_SYSTEM_PROMPT,
            user_prompt=request.user_input,
        )

        response = await self._ai.generate(
            prompt,
            task=AITask.PLANNER,
        )

        return self._parser.parse(
            response,
            request.request_id,
        )