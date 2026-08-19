from app.memory.supabase_store import SupabaseMemoryStore
from app.memory.search import MemorySearch
from app.memory.models import Memory
from app.memory.ranking import MemoryRanker

from app.memory.embedding_manager import EmbeddingManager
from app.providers.embeddings.local_provider import LocalEmbeddingProvider
from app.vector_store.manager import VectorStoreManager
from app.vector_store.qdrant_store import QdrantStore

from datetime import datetime
from app.memory.llm_importance import LLMImportanceEvaluator
from app.memory.updater import MemoryUpdater

from app.graph.extractor import GraphExtractor
from app.graph.store import GraphStore


class MemoryManager:

    def __init__(self, ai_manager):

        self._store = SupabaseMemoryStore()
        self._search = MemorySearch(self._store)
        self._ranker = MemoryRanker()

        self._embedding_manager = EmbeddingManager(
            LocalEmbeddingProvider()
        )

        self._vector_store = VectorStoreManager(
            QdrantStore(),
            self._embedding_manager,
        )

        self._importance = LLMImportanceEvaluator()
        self._updater = MemoryUpdater()

        self._graph_store = GraphStore()
        self._graph_extractor = GraphExtractor(
            ai_manager
        )

    async def store(self, memory: Memory) -> None:
        """
        Store a memory and its embedding.
        """
        print("========== ENTERING memory.store ==========")

        existing_memories = self.all()

        print("Existing ", len(existing_memories))

        for existing in existing_memories:
            print("Checking:", existing.content)
            if await self._updater.should_update(existing, memory):
                print("UPDATE!")

                updated = self._updater.merge(
                    existing,
                    memory,
                )
                self._store.update(updated)

                check = self._store.get(updated.id)

                print("Before merge :", existing.content)
                print("After merge  :", updated.content)
                print("DB content   :", check.content if check else "NOT FOUND")

                await self._vector_store.update(
                    vector_id=updated.id,
                    text=updated.content,
                    payload={
                        "memory_id": updated.id,
                        "category": updated.category,
                        "user_id": updated.user_id,
                    },
                )

                print("✅ Memory updated:", updated.id)
                return

                return

        # Store in Supabase
        self._store.store(memory)

        print("✅ Stored in Supabase:", memory.id)

        # Generate embedding
        embedding = await self._embedding_manager.embed(
            memory.content
        )

        print("✅ Embedding generated")

        print("========== EXITING memory.store ==========")

        # Store vector in Qdrant
        await self._vector_store.add(
            vector_id=memory.id,
            embedding=embedding,
            payload={
                "memory_id": memory.id,
                "category": memory.category,
                "user_id": memory.user_id,
            },
        )

        print("✅ Stored in Qdrant:", memory.id)

        print("🧠 Extracting graph relationships...")

        nodes, edges = await self._graph_extractor.extract(
            content=memory.content,
            entity=memory.entity,
        )

        for node in nodes:
            self._graph_store.add_node(
                node,
                user_id=memory.user_id,
            )

        for edge in edges:
            self._graph_store.add_edge(
                edge,
                user_id=memory.user_id,
            )

        print(
            f"🧠 Graph extracted: "
            f"{len(nodes)} nodes, {len(edges)} edges"
        )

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

    async def search(
        self,
        query: str,
    ) -> list[Memory]:
        """
        Perform semantic memory search.
        """

        # Generate embedding for the query
        embedding = await self._embedding_manager.embed(query)

        # Search Qdrant
        results = await self._vector_store.search(
            embedding=embedding,
            limit=5,
        )

        print(f"Qdrant returned {len(results)} points")

        for point in results:
            print("ID:", point.id)
            print("Score:", point.score)
            print("Payload:", point.payload)

        candidates = []

        for point in results:

            memory_id = point.payload["memory_id"]

            print(f"\nLoading {memory_id}")

            print("Calling Supabase get...")

            memory = self._store.get(memory_id)

            print("Supabase get finished.")

            print("Returned:", memory)

            if memory:

                memory.access_count += 1
                memory.last_accessed = datetime.utcnow()

                self._store.update(memory)

                candidates.append(
                    (
                        memory,
                        point.score,
                    )
                )

        print("Candidates:", candidates)

        ranked = self._ranker.rank(candidates)

        print("Ranked memories:", ranked)

        return ranked

    