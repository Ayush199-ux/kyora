from dataclasses import dataclass, field


@dataclass(slots=True)
class ExecutionTask:
    """
    A single executable task.
    """

    id: str

    name: str

    description: str = ""

    status: str = "pending"

    dependencies: list[str] = field(default_factory=list)