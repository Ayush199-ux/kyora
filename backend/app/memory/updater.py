import json

from app.managers.ai.manager import AIManager
from app.memory.models import Memory
from app.models.chat_prompt import ChatPrompt



class MemoryUpdater:
    """
    Decides whether a memory should update an existing one.
    """

    def __init__(self):
        self._ai = AIManager()

    async def should_update(
        self,
        existing: Memory,
        new: Memory,
    ) -> bool:

        print("Entered should_update()")

        system_prompt = """
You are deciding whether a new memory should replace an existing memory.

Existing Memory:
- Content
- Category

New Memory:
- Content
- Category

Update ONLY if both memories refer to the SAME real-world fact.

Examples:

Existing:
My name is Ayush

New:
My name is Rahul

→ UPDATE


Existing:
Favourite language is Python

New:
Favourite language is Rust

→ UPDATE


Existing:
Building Kyora

New:
Building Nova

→ CREATE


Existing:
I like coffee

New:
I also like pizza

→ CREATE


Existing:
Lives in Delhi

New:
Lives in Mumbai

→ UPDATE


Return ONLY JSON.

{
    "update": true
}

or

{
    "update": false
}
"""
        prompt = ChatPrompt(
        system_prompt=system_prompt,
        user_prompt=f"""
    Existing Memory
    Content: {existing.content}
    Category: {existing.category}

    New Memory
    Content: {new.content}
    Category: {new.category}
    """,
    )
        response = await self._ai.generate(prompt)

        print("\n===== MEMORY UPDATE DECISION =====")
        print(response)
        print("=================================\n")

        response = response.strip()

        # Remove markdown code blocks
        if response.startswith("```"):
            response = response.split("```")[1]

            if response.startswith("json"):
                response = response[4:]

        response = response.strip()

        try:
            data = json.loads(response)

            return bool(data.get("update", False))

        except Exception as e:
            print("MemoryUpdater Error:", e)
            print("Raw response:", response)

            return False

    def merge(
        self,
        existing: Memory,
        new: Memory,
    ) -> Memory:
        """
        Merge new information into an existing memory.
        """

        existing.content = new.content

        existing.importance = max(
            existing.importance,
            new.importance,
        )

        return existing