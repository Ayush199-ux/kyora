from dataclasses import dataclass, field
from typing import Any


@dataclass(slots=True)
class ExecutionTask:
    """
    A single executable task produced by the Planning Engine.
    """

    id: str

    type: str

    name: str

    payload: dict[str, Any]

    status: str = "pending"

    dependencies: list[str] = field(default_factory=list)