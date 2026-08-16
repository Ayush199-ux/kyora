from dataclasses import dataclass, field
from datetime import datetime
from typing import Any
from uuid import uuid4


@dataclass(slots=True)
class Memory:
    """
    Represents a single memory stored by Kyora.
    """

    id: str = field(default_factory=lambda: str(uuid4()))

    user_id: str = "default"

    entity: str = "user"
    attribute: str = ""
    value: str = ""


    content: str = ""

    category: str = "conversation"

    memory_metadata: dict[str, Any] = field(default_factory=dict)

    importance: float = 0.5

    access_count: int = 0

    last_accessed: datetime | None = None

    created_at: datetime = field(default_factory=datetime.utcnow)

    updated_at: datetime = field(default_factory=datetime.utcnow)