from dataclasses import dataclass, field
from datetime import datetime
import uuid


@dataclass
class ConversationMessage:
    """
    Represents one message in a conversation.
    """

    id: str = field(default_factory=lambda: str(uuid.uuid4()))

    role: str = ""
    content: str = ""

    timestamp: datetime = field(default_factory=datetime.utcnow)