from app.vector_store.base import BaseVectorStore
from app.memory.embedding_manager import EmbeddingManager

class VectorStoreManager:

    def __init__(
        self,
        store: BaseVectorStore,
        embedding_manager: EmbeddingManager,
    ) -> None:
        self._store = store
        self._embedding_manager = embedding_manager

    async def add(
        self,
        vector_id: str,
        embedding: list[float],
        payload: dict,
    ) -> None:
        await self._store.add(
            vector_id,
            embedding,
            payload,
        )

    async def search(
        self,
        embedding: list[float],
        limit: int = 5,
    ):
        return await self._store.search(
            embedding,
            limit,
        )

    async def delete(
        self,
        vector_id: str,
    ):
        await self._store.delete(vector_id)

    async def update(
        self,
        vector_id: str,
        text: str,
        payload: dict,
    ):
        embedding = await self._embedding_manager.embed(text)

        await self._store.add(
            vector_id=vector_id,
            embedding=embedding,
            payload=payload,
        )