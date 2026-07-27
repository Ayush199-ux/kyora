from dataclasses import dataclass

from app.models.request_session import RequestSession


@dataclass(slots=True)
class RequestContext:
    """
    Holds the current request being processed by Kyora.
    """

    session: RequestSession