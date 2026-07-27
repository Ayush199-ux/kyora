from dataclasses import dataclass, field

from app.models.execution_task import ExecutionTask


@dataclass(slots=True)
class ExecutionPlan:
    """
    Output of the Planning Engine.
    """

    request_id: str

    tasks: list[ExecutionTask] = field(default_factory=list)