import json
import uuid

from app.models.execution_plan import ExecutionPlan
from app.models.execution_task import ExecutionTask
from app.models.execution_task_types import ExecutionTaskType


class PlanningParser:

    @staticmethod
    def parse(
        response: str,
        request_id: str,
    ) -> ExecutionPlan:

        response = response.strip()

        if response.startswith("```"):
            response = response.split("```")[1]

            if response.startswith("json"):
                response = response[4:]

        response = response.strip()

        data = json.loads(response)

        tasks = []

        for item in data["tasks"]:

            tasks.append(
                ExecutionTask(
                    id=str(uuid.uuid4()),
                    type=ExecutionTaskType(item["action"]),
                    name=item["action"].replace("_", " ").title(),
                    payload=item.get("payload", {}),
                )
            )

        return ExecutionPlan(
            request_id=request_id,
            tasks=tasks,
        )