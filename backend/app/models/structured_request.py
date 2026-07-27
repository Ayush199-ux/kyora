from dataclasses import dataclass, field
from typing import Any


@dataclass(slots=True)
class StructuredRequest:
    """
    Output produced by the Understanding Engine.
    """

    request_id: str
    user_input: str

    intent: str | None = None
    goal: str | None = None

    entities: list[str] = field(default_factory=list)
    constraints: list[str] = field(default_factory=list)
    capabilities: list[str] = field(default_factory=list)

    context: dict[str, Any] = field(default_factory=dict)

    complexity: str = "simple"

    confidence: float = 1.0