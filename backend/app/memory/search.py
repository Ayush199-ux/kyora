from app.memory.models import Memory
from app.memory.supabase_store import SupabaseMemoryStore

from app.memory.store import BaseMemoryStore


class MemorySearch:

    def __init__(self, store: BaseMemoryStore):
        self.store = store

    def search(self, query: str) -> list[Memory]:
        """
        Search memories.
        """

        memories = self.store.all()

        results = []

        query = query.lower()

        for memory in memories:

            if query in memory.content.lower():

                results.append(memory)

        return results