from abc import ABC, abstractmethod

from app.memory.models import Memory


class BaseMemoryStore(ABC):
    """
    Base interface for memory storage.
    """

    @abstractmethod
    def store(self, memory: Memory) -> None:
        pass

    @abstractmethod
    def update(self,memory: Memory,) -> None:
        pass
    
    @abstractmethod
    def get(self, memory_id: str) -> Memory | None:
        pass

    @abstractmethod
    def delete(self, memory_id: str) -> bool:
        pass

    @abstractmethod
    def all(self) -> list[Memory]:
        pass
