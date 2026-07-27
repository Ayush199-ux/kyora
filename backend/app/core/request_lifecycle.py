from enum import Enum


class RequestState(str, Enum):
    """
    Represents every valid state in the Kyora request lifecycle.
    """

    RECEIVED = "received"

    UNDERSTANDING = "understanding"

    PLANNING = "planning"

    VALIDATING = "validating"

    SECURITY = "security"

    EXECUTING = "executing"

    OBSERVING = "observing"

    MEMORY = "memory"

    COMPLETED = "completed"

    FAILED = "failed"

    CANCELLED = "cancelled"