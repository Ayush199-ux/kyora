from dataclasses import dataclass, field
from typing import Any


@dataclass(slots=True)
class ExecutionResult:
    """
    Final result produced by the Execution Engine.
    """

    success: bool

    message: str

    output: Any = None

    logs: list[str] = field(default_factory=list)