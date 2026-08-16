from abc import ABC, abstractmethod


class BaseVectorStore(ABC):
    """
    Base interface for vector databases.
    """

    @abstractmethod
    async def add(
        self,
        vector_id: str,
        embedding: list[float],
        payload: dict,
    ) -> None:
        ...

    @abstractmethod
    async def search(
        self,
        embedding: list[float],
        limit: int = 5,
    ) -> list[dict]:
        ...

    @abstractmethod
    async def delete(
        self,
        vector_id: str,
    ) -> None:
        ...