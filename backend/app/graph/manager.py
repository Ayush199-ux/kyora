from app.graph.models import GraphNode, GraphEdge
from app.graph.store import GraphStore


class GraphManager:

    def __init__(self):
        self._store = GraphStore()

    def add_node(self, node: GraphNode) -> None:
        self._store.add_node(node)

    def add_edge(self, edge: GraphEdge) -> None:
        self._store.add_edge(edge)

    async def search(self, query: str) -> list[GraphEdge]:
        print(f"Graph query: {query}")

        results = self._store.lookup(query)

        print(f"Graph returned {len(results)} results")

        for result in results:
            print(
                f"{result.source} "
                f"--{result.relation}--> "
                f"{result.target}"
            )

        return results