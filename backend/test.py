from app.graph.store import GraphStore
from app.graph.models import GraphNode, GraphEdge


store = GraphStore()


store.add_node(
    GraphNode(
        id="ayush",
        label="Ayush",
    )
)


store.add_node(
    GraphNode(
        id="lpu",
        label="Lovely Professional University",
    )
)


store.add_edge(
    GraphEdge(
        source="Ayush",
        relation="studies_at",
        target="Lovely Professional University",
    )
)


print("\n========== GRAPH TEST ==========")


results = store.lookup("Ayush")


for result in results:
    print(
        f"{result.source} "
        f"--{result.relation}--> "
        f"{result.target}"
    )


print("================================")