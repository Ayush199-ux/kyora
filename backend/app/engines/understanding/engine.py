import uuid

from app.models.structured_request import StructuredRequest


class UnderstandingEngine:
    """
    Converts raw user input into a StructuredRequest.
    """

    async def process(self, user_input: str) -> StructuredRequest:
        return StructuredRequest(
            request_id=str(uuid.uuid4()),
            user_input=user_input,
            intent="conversation",
            goal=user_input,
            confidence=1.0,
        )