from datetime import datetime

from app.memory.models import Memory


class MemoryRanker:
    """
    Ranks retrieved memories using multiple signals.
    """

    SIMILARITY_WEIGHT = 0.60
    IMPORTANCE_WEIGHT = 0.30
    RECENCY_WEIGHT = 0.10

    def recency_score(
        self,
        memory: Memory,
    ) -> float:
        """
        Return a recency score between 0.0 and 1.0.
        """

        if memory.last_accessed is None:
            return 0.0

        hours = (
            datetime.utcnow() -
            memory.last_accessed
        ).total_seconds() / 3600

        return max(
            0.0,
            1.0 - (hours / (24 * 30))
        )

    def score(
        self,
        memory: Memory,
        similarity: float,
    ) -> float:
        """
        Calculate the final score for a memory.
        """

        similarity_score = similarity

        importance_score = memory.importance

        recency_score = self.recency_score(memory)

        return (
            similarity_score * self.SIMILARITY_WEIGHT
            + importance_score * self.IMPORTANCE_WEIGHT
            + recency_score * self.RECENCY_WEIGHT
        )
    def rank(
        self,
        candidates: list[tuple[Memory, float]],
    ) -> list[Memory]:
        """
        Rank candidate memories.

        candidates:
            [(memory, similarity), ...]
        """

        ranked = sorted(
            candidates,
            key=lambda item: self.score(
                item[0],
                item[1],
            ),
            reverse=True,
        )

        return [
            memory
            for memory, _ in ranked
        ]