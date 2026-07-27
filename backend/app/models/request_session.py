from dataclasses import dataclass

from app.models.execution_plan import ExecutionPlan
from app.models.execution_result import ExecutionResult
from app.models.structured_request import StructuredRequest
from app.core.request_lifecycle import RequestState


@dataclass(slots=True)
class RequestSession:
    """
    Represents one user request travelling through Kyora.
    """

    request_id: str

    state: RequestState = RequestState.RECEIVED

    structured_request: StructuredRequest | None = None

    execution_plan: ExecutionPlan | None = None

    execution_result: ExecutionResult | None = None