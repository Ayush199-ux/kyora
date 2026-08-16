import os

from dotenv import load_dotenv
from qdrant_client import QdrantClient

from app.vector_store.base import BaseVectorStore
from qdrant_client.models import Distance, VectorParams
from qdrant_client.models import PointStruct

load_dotenv()


class QdrantStore(BaseVectorStore):
    """
    Qdrant vector database implementation.
    """

    def __init__(self) -> None:
        self.client = QdrantClient(
            url=os.getenv("QDRANT_URL"),
            api_key=os.getenv("QDRANT_API_KEY"),
        )
        self.collection_name = "kyora_memories"

        collections = self.client.get_collections()

        existing = [
            collection.name
            for collection in collections.collections
        ]

        if self.collection_name not in existing:

            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(
                    size=384,
                    distance=Distance.COSINE,
                ),
            )

            print("✅ Qdrant collection created.")

    async def add(
        self,
        vector_id: str,
        embedding: list[float],
        payload: dict,
    ) -> None:
        self.client.upsert(
        collection_name=self.collection_name,
        wait=True,
        points=[
            PointStruct(
                id=vector_id,
                vector=embedding,
                payload=payload,
            )
        ],
    )
        
    async def update(
        self,
        vector_id: str,
        embedding: list[float],
        payload: dict,
    ) -> None:

        self.client.upsert(
            collection_name=self.collection_name,
            wait=True,
            points=[
                PointStruct(
                    id=vector_id,
                    vector=embedding,
                    payload=payload,
                )
            ],
        )

    async def search(
        self,
        embedding: list[float],
        limit: int = 5,
    ):
        results = self.client.query_points(
        collection_name=self.collection_name,
        query=embedding,
        limit=limit,
    )
        print("\n===== QDRANT RAW RESULTS =====")
        print(results)
        print("=============================\n")

        return results.points

    async def delete(
        self,
        vector_id: str,
    ) -> None:
        raise NotImplementedError()