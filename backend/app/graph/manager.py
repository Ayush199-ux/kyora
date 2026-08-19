from app.graph.models import GraphNode, GraphEdge
from app.graph.store import GraphStore
import json
from app.models.ai_tasks import AITask
from app.models.chat_prompt import ChatPrompt

class GraphManager:

    def __init__(self, ai_manager):
        self._store = GraphStore()
        self._ai_manager = ai_manager

    def add_node(self, node: GraphNode) -> None:
        self._store.add_node(node)

    def add_edge(self, edge: GraphEdge) -> None:
        self._store.add_edge(edge)

    async def interpret_query(self, query: str) -> dict:

        prompt = f"""
    You are Kyora's Knowledge Graph Query Interpreter.

    Convert the user's question into a simple graph search request.

    Return ONLY valid JSON.

    Required format:

    {{
        "entity": "",
        "relation": ""
    }}

    User question:
    {query}

    Examples:

    Question:
    What university do I study at?

    Response:
    {{
        "entity": "Ayush",
        "relation": "studies_at"
    }}

    Question:
    Who is my friend?

    Response:
    {{
        "entity": "Ayush",
        "relation": "friend_of"
    }}

    Question:
    Where do I study?

    Response:
    {{
        "entity": "Ayush",
        "relation": "studies_at"
    }}
    """

        chat_prompt = ChatPrompt(
            system_prompt=prompt,
            user_prompt=query,
        )

        response = await self._ai_manager.generate(
            prompt=chat_prompt,
            task=AITask.GRAPH,
        )

        print("Graph LLM response:", response)

        return json.loads(response)

    async def search(
        self,
        query: str,
        user_id: str,
    ) -> list[GraphEdge]:

        print(f"Graph query: {query}")

        interpreted = await self.interpret_query(query)

        print("Interpreted graph query:", interpreted)

        entity = interpreted.get("entity", "")
        relation = interpreted.get("relation", "")

        results = self._store.lookup(
            query=f"{entity} {relation}",
            user_id=user_id,
        )

        print(f"Graph returned {len(results)} results")

        for result in results:
            print(
                f"{result.source} "
                f"--{result.relation}--> "
                f"{result.target}"
            )

        return results