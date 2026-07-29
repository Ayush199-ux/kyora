from app.memory.inmemory_store import InMemoryStore
from app.memory.models import Memory


class MemoryManager:
    """
    Handles memory operations for Kyora.
    """

    def __init__(self) -> None:
        self._store = InMemoryStore()

    def store(self, memory: Memory) -> None:
        """
        Store a memory.
        """
        self._store.store(memory)

    def get(self, memory_id: str) -> Memory | None:
        """
        Retrieve a memory by ID.
        """
        return self._store.get(memory_id)

    def delete(self, memory_id: str) -> bool:
        return self._store.delete(memory_id)

    def all(self) -> list[Memory]:
        """
        Return all stored memories.
        """
        return self._store.all()