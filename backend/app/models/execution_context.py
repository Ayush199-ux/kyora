from dataclasses import dataclass, field
from typing import Any

from app.core.session_context import SessionContext
from app.models.execution_plan import ExecutionPlan
from app.models.execution_result import ExecutionResult
from app.models.structured_request import StructuredRequest


@dataclass(slots=True)
class ExecutionContext:
    """
    Complete context required by the Execution Engine.
    """

    # Required fields
    structured_request: StructuredRequest
    execution_plan: ExecutionPlan
    session: SessionContext

    # Results produced during execution
    execution_result: ExecutionResult = field(
        default_factory=lambda: ExecutionResult(
            success=False,
            message="",
        )
    )

    # Context gathered during execution
    memory_results: list[Any] = field(default_factory=list)

    graph_results: list[Any] = field(default_factory=list)

    web_results: list[Any] = field(default_factory=list)

    tool_results: list[Any] = field(default_factory=list)

    summary: str = ""

    reflection: str = ""

    metadata: dict[str, Any] = field(default_factory=dict)