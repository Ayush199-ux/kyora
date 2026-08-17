from app.graph.models import GraphNode, GraphEdge


class GraphStore:

    def __init__(self):
        self.nodes: dict[str, GraphNode] = {}
        self.edges: list[GraphEdge] = []

    def add_node(self, node: GraphNode) -> None:
        self.nodes[node.id] = node

    def add_edge(self, edge: GraphEdge) -> None:
        self.edges.append(edge)

    def lookup(self, query: str) -> list[GraphEdge]:
        query = query.lower().replace("_", " ")

        query_words = query.split()

        results = []

        for edge in self.edges:

            edge_text = (
                f"{edge.source} "
                f"{edge.relation} "
                f"{edge.target}"
            ).lower()

            if any(word in edge_text for word in query_words):
                results.append(edge)

        return results