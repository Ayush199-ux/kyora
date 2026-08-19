from app.providers.groq.provider import GroqProvider
from app.registries.provider.registry import ProviderRegistry
from app.models.chat_prompt import ChatPrompt
from app.providers.groq.models import GroqChatRequest
from app.providers.groq.config import GroqConfig
from app.models.ai_tasks import AITask

class AIManager:

    """
    Responsible for managing AI providers and generating responses.
    """

    def __init__(self) -> None:

        self._registry = ProviderRegistry()

        self._registry.register(GroqProvider())


    def _get_model(self, task: AITask) -> str:

        if task == AITask.MEMORY:
            model = GroqConfig.GROQ_MODELS["memory"]

        elif task == AITask.RESOLVER:
            model = GroqConfig.GROQ_MODELS["resolver"]

        elif task == AITask.SUMMARY:
            model = GroqConfig.GROQ_MODELS["summary"]

        elif task == AITask.GRAPH:
            model = GroqConfig.GROQ_MODELS["graph"]

        else:
            model = GroqConfig.GROQ_MODELS["chat"]

        print(f"Selected Model: {model}")

        return model



    async def generate(
        self,
        prompt: ChatPrompt,
        task: AITask = AITask.CHAT,
        **kwargs,
    ) -> str:

        provider = self._registry.get_provider("groq")

        model = self._get_model(task)

        print(
            f"Task: {task} | Provider: {provider.__class__.__name__} | Model: {model}"
        )

        return await provider.generate(
            prompt,
            model=model,
        )

    async def generate_internal(
        self,
        prompt: str,
        task: AITask = AITask.CHAT,
    ) -> str:
        """
        Generate text for Kyora's internal reasoning tasks.
        """

        provider = self._registry.get_provider("groq")

        model = self._get_model(task)

        print(
            f"Internal Task: {task} | Provider: {provider.__class__.__name__} | Model: {model}"
        )

        return await provider.generate_internal(
            prompt,
            model=model,
        )