from abc import ABC, abstractmethod

from app.memory.models import Memory


class BaseImportanceEvaluator(ABC):
    """
    Base interface for memory importance evaluators.
    """

    @abstractmethod
    async def evaluate(
        self,
        memory: Memory,
    ) -> float:
        """
        Return a value between 0.0 and 1.0.
        """
        ...