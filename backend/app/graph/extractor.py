import json

from app.models.ai_tasks import AITask
from app.graph.models import GraphNode, GraphEdge
from app.models.chat_prompt import ChatPrompt


class GraphExtractor:

    def __init__(self, ai_manager):
        self._ai_manager = ai_manager

    async def extract(
        self,
        content: str,
        entity: str,
    ) -> tuple[list[GraphNode], list[GraphEdge]]:

        prompt = f"""
You are Kyora's Knowledge Graph Extraction Engine.

Your job is to extract factual entities and relationships from the memory.

Return ONLY valid JSON.
Do not return markdown.
Do not return explanations.
Do not invent information.

The memory entity is:
{entity}

The memory is:
{content}


Example:

Entity:
user

Memory:
My name is Ayush Mishra.

Correct JSON:

{{
    "nodes": [
        {{
            "id": "user",
            "label": "User"
        }},
        {{
            "id": "ayush_mishra",
            "label": "Ayush Mishra"
        }}
    ],
    "edges": [
        {{
            "source": "user",
            "relation": "has_name",
            "target": "ayush_mishra"
        }}
    ]
}}s


RULES

1. Extract all factual entities explicitly mentioned in the memory.

2. Always include the provided memory entity as a node when the
   memory contains a fact about that entity.

3. If the memory uses first-person language such as:
   "I", "I'm", "my", or "me",
   treat the provided memory entity as the subject.

4. Extract relationships explicitly stated in the memory.

5. Every edge must contain:
   - source
   - relation
   - target

6. Every source and target must exist in the nodes list.

7. Never invent facts or relationships.

8. Use short stable IDs.

9. Use snake_case for relationship names.

10. If the memory says:
    "I study at Lovely Professional University"

    and the entity is "user",

    the relationship should be:

    user --studies_at--> lovely_professional_university

11. Identity statements are relationships.

    Examples:

    "My name is Ayush Mishra."
    -> user --has_name--> ayush_mishra

    "I am Ayush Mishra."
    -> user --has_name--> ayush_mishra

    "People call me Ayush."
    -> user --has_name--> ayush


12. First-person ownership statements must create a relationship.

    Examples:

    "My university is Lovely Professional University."
    -> user --studies_at--> lovely_professional_university

    "I study at Lovely Professional University."
    -> user --studies_at--> lovely_professional_university


13. Do not create an edge merely because two entities appear
    together. The relationship must be supported by the memory.


14. For identity information, use the relationship:
    has_name


15. For education institutions, use relationships such as:
    studies_at
    attends
    enrolled_at

    Choose the relationship that best matches the memory.


16. Every factual statement about the provided entity should be
    represented as an edge whenever a meaningful relationship can
    be identified.

{{
    "nodes": [],
    "edges": []
}}
"""

        chat_prompt = ChatPrompt(
            system_prompt=prompt,
            user_prompt=content,
        )

        response = await self._ai_manager.generate(
            prompt=chat_prompt,
            task=AITask.GRAPH,
        )

        print("Graph LLM response:")
        print(response)

        if not response:
            return [], []

        response = response.strip()

        if response.startswith("```"):
            response = response.replace("```json", "")
            response = response.replace("```", "")
            response = response.strip()

        data = json.loads(response)

        nodes = [
            GraphNode(
                id=node["id"],
                label=node["label"],
            )
            for node in data.get("nodes", [])
        ]

        edges = [
            GraphEdge(
                source=edge["source"],
                relation=edge["relation"],
                target=edge["target"],
            )
            for edge in data.get("edges", [])
        ]

        return nodes, edges