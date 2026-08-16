import json
import re

from app.managers.ai.manager import AIManager
from app.memory.models import Memory
from app.models.chat_prompt import ChatPrompt
from app.models.ai_tasks import AITask


class MemoryResolver:
    """
    Decides what should happen with a new memory.

    UPDATE
    CREATE
    IGNORE
    """

    def __init__(self):
        self._ai = AIManager()

    async def resolve(
        self,
        new_memory: Memory,
        candidates: list[Memory],
    ) -> dict:

        # -----------------------------
        # Build candidate list
        # -----------------------------
        candidate_text = ""

        for i, memory in enumerate(candidates):
            candidate_text += f"""
[{i}]
Content: {memory.content}
Category: {memory.category}
Importance: {memory.importance}

"""

        # -----------------------------
        # System Prompt
        # -----------------------------
        system_prompt = """
You are Kyora's Memory Resolution Engine.

Your task is to decide what should happen with a newly extracted memory.

You are given:

1. A NEW memory.
2. A list of EXISTING memories.

Think about the meaning of the memories, not just their categories.

-------------------------------------------------------
Reasoning Process (internal)
-------------------------------------------------------

Step 1

Identify the real-world entity the NEW memory is about.

Examples:

"My name is Ayush"
→ User identity

"I live in Delhi"
→ Home city

"I'm building Kyora"
→ Project Kyora

"I'm building Nova"
→ Project Nova

"I like Python"
→ Programming language: Python

"I like Rust"
→ Programming language: Rust

"I own an iPhone"
→ Device: iPhone

-------------------------------------------------------

Step 2

Look through the existing memories.

Ask yourself:

Does one of these memories refer to the SAME real-world entity?

Do NOT compare only the category.

Compare the actual meaning.

-------------------------------------------------------

Step 3

If you found the same entity:

Ask:

Has the fact changed?

Examples:

Name changed

City changed

Current employer changed

Current school changed

Current relationship status changed

Current favourite language changed

Current phone changed

If nothing changed,
the memory is redundant.

-------------------------------------------------------

Step 4

If the memory refers to a DIFFERENT entity,
it is additional information.

Examples:

Building Kyora
Building Nova

These are two different projects.

Owns an iPhone
Bought a MacBook

These are two different devices.

Likes Chess
Likes Football

These are two different hobbies.

Knows Python
Learned Rust

These are two different skills.

-------------------------------------------------------

Only AFTER finishing the reasoning,
choose exactly ONE action.

UPDATE
If the same entity now has a different fact.

CREATE
If this is a different entity that adds new information.

IGNORE
If the memory already exists or adds no useful information.

-------------------------------------------------------

Return ONLY one JSON object.

For UPDATE

{
    "action":"update",
    "memory_index":0
}

For CREATE

{
    "action":"create"
}

For IGNORE

{
    "action":"ignore"
}

Do not explain your reasoning.
Do not output markdown.
Do not output code fences.
Do not output any text except the JSON object.
"""
        # -----------------------------
        # User Prompt
        # -----------------------------
        prompt = ChatPrompt(
            system_prompt=system_prompt,
            user_prompt=f"""
New Memory

Content:
{new_memory.content}

Category:
{new_memory.category}

Candidate Memories

{candidate_text}
""",
        )

        # -----------------------------
        # Debug
        # -----------------------------
        print("\n===== CANDIDATE MEMORIES =====")
        print(candidate_text)
        print("==============================\n")

        # -----------------------------
        # LLM
        # -----------------------------
        
        response = await self._ai.generate(
            prompt,
            task=AITask.RESOLVERs,
        )


        print("\n===== MEMORY RESOLVER =====")
        print(response)
        print("===========================\n")

        # -----------------------------
        # Parse JSON
        # -----------------------------
        match = re.search(r"\{.*\}", response, re.DOTALL)

        if not match:
            print("Resolver Error: No JSON found")
            return {"action": "create"}

        try:
            return json.loads(match.group())

        except Exception as e:
            print("Resolver Error:", e)
            print(response)

            return {"action": "create"}