import json

from app.managers.ai.manager import AIManager
from app.memory.models import Memory

class MemoryExtractor:
    """
    Decides whether a message should become a memory
    """
    def __init__(self):
        self._ai = AIManager()

    async def extract(
        self,
        user_input: str,
    ) -> Memory | None:

        prompt = f"""
    You are Kyora's memory extraction system.

    Determine whether this message contains information that should
    be remembered for future conversations.

    If yes, return JSON.

    Format:

    {{
        "should_store": true,
        "content": "...",
        "category": "...",
        "importance": 0.85
    }}

    Categories:

    identity
    preference
    project
    goal
    relationship
    skill
    location
    other

    Importance:

    1.0 = Permanent identity

    0.9 = Long-term project

    0.8 = Preference

    0.7 = Goal

    0.5 = Useful information

    0.2 = Temporary information

    0.0 = Ignore

    Rules:

    - Rewrite the memory as a factual statement.
    - Keep it concise.
    - Return ONLY JSON.

    If nothing should be stored:

    {{
        "should_store": false
    }}

    User Message:

    {user_input}
    """

        response = await self._ai.generate_internal(prompt)

        data = json.loads(response)

        if not data["should_store"]:
            return None

        return Memory(
            content=data["content"],
            category=data["category"],
            importance=data["importance"],
        )