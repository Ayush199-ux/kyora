from app.managers.ai.manager import AIManager
from app.memory.importance import BaseImportanceEvaluator
from app.memory.models import Memory


class LLMImportanceEvaluator(BaseImportanceEvaluator):

    def __init__(self):

        self._ai = AIManager()

    async def evaluate(
        self,
        memory: Memory,
    ) -> float:

        prompt = f"""
You are Kyora's memory importance evaluator.

Your job is to determine how valuable this memory will be
for future conversations.

Memory:

{memory.content}

Score between 0.0 and 1.0.

Rules:

- 1.0 = permanent identity
- 0.9 = long-term projects
- 0.8 = long-term preferences
- 0.6 = medium-term plans
- 0.3 = temporary information
- 0.1 = trivial small talk

Return ONLY the number.

Example:

0.92
"""

        response = await self._ai.generate_internal(
            prompt
        )

        try:
            score = float(response.strip())
        except ValueError:
            score = 0.5

        return max(
            0.0,
            min(
                score,
                1.0,
            ),
        )