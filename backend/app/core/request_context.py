from dataclasses import dataclass, field

from app.core.session_context import SessionContext
from app.models.request_session import RequestSession
from app.models.execution_plan import ExecutionPlan
from app.models.execution_result import ExecutionResult
from typing import Any


@dataclass(slots=True)
class RequestContext:
    """
    Holds the current request being processed by Kyora.
    """

    session: SessionContext

    request: RequestSession

    user_input: str

    execution_plan: ExecutionPlan | None = None

    execution_result: ExecutionResult = field(
        default_factory=lambda: ExecutionResult(
            success=False,
            message="",
        )
    )

    memory_results: list[Any] = field(default_factory=list)

    graph_results: list[Any] = field(default_factory=list)

    web_results: list[Any] = field(default_factory=list)

    tool_results: list[Any] = field(default_factory=list)

    reflection: str = ""

    metadata: dict[str, Any] = field(default_factory=dict)