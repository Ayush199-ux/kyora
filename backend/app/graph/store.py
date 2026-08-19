import uuid

from app.database.session import SessionLocal
from app.database.models import GraphNodeModel, GraphEdgeModel

from app.graph.models import GraphNode, GraphEdge


class GraphStore:

    def add_node(self, node: GraphNode, user_id: str) -> None:

        session = SessionLocal()

        try:

            existing = (
                session.query(GraphNodeModel)
                .filter_by(id=node.id, user_id=user_id,)
                .first()
            )

            if existing:
                return

            db_node = GraphNodeModel(
                id=node.id,
                user_id=user_id,
                label=node.label,
                graph_metadata={},
            )

            session.add(db_node)
            session.commit()

        finally:
            session.close()

    def add_edge(self, edge: GraphEdge, user_id: str) -> None:

        session = SessionLocal()

        try:

            existing = (
                session.query(GraphEdgeModel)
                .filter_by(
                    source=edge.source,
                    relation=edge.relation,
                    target=edge.target,
                    user_id=user_id,
                )
                .first()
            )

            if existing:
                return

            db_edge = GraphEdgeModel(
                id=str(uuid.uuid4()),
                user_id=user_id,
                source=edge.source,
                relation=edge.relation,
                target=edge.target,
                graph_metadata={},
            )

            session.add(db_edge)
            session.commit()

        finally:
            session.close()

    def lookup(
        self,
        query: str,
        user_id: str,
    ) -> list[GraphEdge]:

        session = SessionLocal()

        try:

            query = query.lower().replace("_", " ")

            db_edges = (
                session.query(GraphEdgeModel)
                .filter_by(user_id=user_id)
                .all()
            )

            results = []

            for edge in db_edges:

                edge_text = (
                    f"{edge.source} "
                    f"{edge.relation} "
                    f"{edge.target}"
                ).lower()

                if any(
                    word in edge_text
                    for word in query.split()
                ):
                    results.append(
                        GraphEdge(
                            source=edge.source,
                            relation=edge.relation,
                            target=edge.target,
                        )
                    )

            return results

        finally:
            session.close()