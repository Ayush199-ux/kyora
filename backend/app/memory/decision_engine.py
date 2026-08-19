import json

from app.managers.ai.manager import AIManager
from app.memory.models import Memory
from app.models.chat_prompt import ChatPrompt
from app.models.ai_tasks import AITask



class MemoryDecisionEngine:
    """
    Uses an LLM to decide whether a user message
    should become long-term memory.
    """

    def __init__(self) -> None:
        self._ai = AIManager()

    async def process(
        self,
        user_input: str,
    ) -> Memory | None:

        

        system_prompt = """
        You are Kyora's Memory Extraction Engine.

Your job is to determine whether a user's message should become long-term memory.

Store ONLY information that will remain useful in future conversations.

Never invent information.
Never infer missing information.
Only extract facts explicitly stated by the user.

Do NOT store:

- Questions
- Greetings
- Small talk
- Temporary conversation context
- Assistant responses
- Requests
- Facts already implied by previous text

--------------------------------------------------
STRUCTURED MEMORY
--------------------------------------------------

Extract every stored memory into structured fields.

Entity:
Who or what the memory is about.

Usually:
"user"

Attribute:
The property being remembered.

Examples:

name
city
birthday
occupation
project
goal
favorite_language
hobby
pet
relationship

Value:
The value of that attribute.

Examples:

Entity: user
Attribute: name
Value: Ayush Mishra

Entity: user
Attribute: city
Value: Lucknow

Entity: user
Attribute: project
Value: Kyora

Entity: user
Attribute: project
Value: Nova

Entity: user
Attribute: hobby
Value: Chess

--------------------------------------------------
STORE EXAMPLES
--------------------------------------------------

User:
"My name is Ayush Mishra."

Return:

{
    "store": true,
    "entity": "user",
    "attribute": "name",
    "value": "Ayush Mishra",
    "content": "Ayush Mishra",
    "category": "Personal Identity",
    "importance": 1.0
}

User:
"I live in Delhi."

Return:

{
    "store": true,
    "entity": "user",
    "attribute": "city",
    "value": "Delhi",
    "content": "Delhi",
    "category": "Location",
    "importance": 0.9
}

User:
"I'm building Kyora."

Return:

{
    "store": true,
    "entity": "user",
    "attribute": "project",
    "value": "Kyora",
    "content": "Kyora",
    "category": "Project",
    "importance": 0.9
}

User:
"I also started Nova."

Return:

{
    "store": true,
    "entity": "user",
    "attribute": "project",
    "value": "Nova",
    "content": "Nova",
    "category": "Project",
    "importance": 0.9
}

--------------------------------------------------
DO NOT STORE
--------------------------------------------------

User:
"What is Python?"

Return:

{
    "store": false
}

User:
"Hello"

Return:

{
    "store": false
}

User:
"The weather is nice today."

Return:

{
    "store": false
}

--------------------------------------------------
IMPORTANCE GUIDE
--------------------------------------------------

1.0 = Permanent identity

0.9 = Long-term project or life fact

0.8 = Long-term preference

0.7 = Long-term goal

0.6 = Frequently useful fact

0.4 = Medium-term information

0.2 = Temporary information

0.0 = Ignore

--------------------------------------------------
OUTPUT
--------------------------------------------------

Return ONLY ONE valid JSON object.

Never include explanations.

Never include markdown.

Never use code fences.

        """

        prompt = ChatPrompt(
            system_prompt=system_prompt,
            user_prompt=user_input,
        )

        response = await self._ai.generate(
            prompt,
            task=AITask.MEMORY,
        )

        response = response.strip()

        start = response.find("{")
        end = response.rfind("}")

        if start != -1 and end != -1:
            response = response[start:end + 1]

        print("\n========== MEMORY DECISION RAW RESPONSE ==========")
        print(response)
        print("===================================================\n")

        data = json.loads(response)

        print("\n===== MEMORY DECISION =====")
        print(json.dumps(data, indent=4))
        print("===========================\n")

        if not data["store"]:
            return None

        importance = float(data.get("importance", 0.5))

        return Memory(
            content=data["content"],
            category=data["category"],
            importance=data["importance"]
        )