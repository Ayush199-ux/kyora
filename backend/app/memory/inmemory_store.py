from app.memory.models import Memory
from app.memory.store import BaseMemoryStore


class InMemoryStore(BaseMemoryStore):
    """
    Temporary in-memory storage for memories.
    """

    def __init__(self) -> None:
        self._memories: dict[str, Memory] = {}

    def store(self, memory: Memory) -> None:
        self._memories[memory.id] = memory

    def get(self, memory_id: str) -> Memory | None:
        return self._memories.get(memory_id)

    def delete(self, memory_id: str) -> bool:
        if memory_id not in self._memories:
            return False

        del self._memories[memory_id]
        return True

    def all(self) -> list[Memory]:
        return list(self._memories.values())