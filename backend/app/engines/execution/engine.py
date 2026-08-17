from app.models.execution_context import ExecutionContext
from app.models.execution_task import ExecutionTask
from app.managers.ai.manager import AIManager
from app.prompt.builder import PromptBuilder
from app.models.execution_plan import ExecutionPlan
from app.models.execution_result import ExecutionResult
from app.models.execution_task_types import ExecutionTaskType
from app.memory.manager import MemoryManager
from app.conversation.summarizer import ConversationSummarizer
from app.graph.manager import GraphManager
from app.graph.models import GraphNode, GraphEdge



class ExecutionEngine:
    """
    Executes an execution plan.
    """
    def __init__(self) -> None:
        self.ai_manager = AIManager()
        self.prompt_builder = PromptBuilder()
        self.memory_manager = MemoryManager()
        self.conversation_summarizer = ConversationSummarizer()
        self.graph_manager = GraphManager()

        self.graph_manager.add_node(
            GraphNode(
                id="ayush",
                label="Ayush",
            )
        )

        self.graph_manager.add_node(
            GraphNode(
                id="lpu",
                label="Lovely Professional University",
            )
        )

        self.graph_manager.add_edge(
            GraphEdge(
                source="Ayush",
                relation="studies_at",
                target="Lovely Professional University",
            )
        )

    async def process(
        self,
        context: ExecutionContext,
    ) -> ExecutionResult:

        output = ""

        for task in context.execution_plan.tasks:

           match task.type:

            case ExecutionTaskType.AI_GENERATION:
                await self._handle_ai_generation(task, context)

            case ExecutionTaskType.MEMORY_SEARCH:
                await self._handle_memory_search(task, context)

            case ExecutionTaskType.GRAPH_LOOKUP:
                await self._handle_graph_lookup(task, context)

            case ExecutionTaskType.SUMMARY_LOOKUP:
                await self._handle_summary_lookup(task, context)

            case ExecutionTaskType.WEB_SEARCH:
                await self._handle_web_search(task, context)

            case ExecutionTaskType.TOOL_CALL:
                await self._handle_tool_call(task, context)

            case ExecutionTaskType.MEMORY_STORE:
                await self._handle_memory_store(task, context)

            case ExecutionTaskType.REFLECTION:
                await self._handle_reflection(task, context)

            case _:
                raise ValueError(
                    f"Unsupported task type: {task.type}"
                )

        context.execution_result.success = True
        context.execution_result.message = "Execution completed successfully."

        return context.execution_result


    async def _handle_ai_generation(
        self,
        task: ExecutionTask,
        context: ExecutionContext,
        
    ) -> None:

        prompt = self.prompt_builder.build(
            context.structured_request,
            memories=context.memory_results,
            summary=context.summary,
            graph_results=context.graph_results,
        )

        print("\n========== GENERATED PROMPT ==========\n")
        print(prompt)
        print("\n======================================\n")

        output = await self.ai_manager.generate(
            prompt=prompt,
        )

        context.execution_result.output = output

        task.status = "completed"

    async def _handle_memory_search(
        self,
        task: ExecutionTask,
        context: ExecutionContext,
    ) -> None:

        print("Executing Memory Search...")

        query = task.payload["query"]

        print("Memory query:", query)

        memories = await self.memory_manager.search(query)

        print("Retrieved memories:", memories)

        context.memory_results = memories

        task.status = "completed"

    async def _handle_summary_lookup(
    self,
        task: ExecutionTask,
        context: ExecutionContext,
    ) -> None:

        print("Executing Summary Lookup...")

        summary = context.session.conversation_summary

        # No existing summary → generate one now
        if not summary:

            print("No existing summary. Generating summary...")

            summary = await self.conversation_summarizer.summarize(
                current_summary="",
                conversation=context.session.conversation,
            )

            print("Generated summary:", summary)

        else:
            print("Retrieved existing summary:", summary)

        context.summary = summary

        task.status = "completed"

    async def _handle_graph_lookup(
        self,
        task: ExecutionTask,
        context: ExecutionContext,
    ) -> None:

        print("Executing Graph Lookup...")

        query = task.payload["query"]

        print(f"Graph query: {query}")

        results = await self.graph_manager.search(query)

        context.graph_results = results

        task.status = "completed"

    async def _handle_web_search(
        self,
        task: ExecutionTask,
        context: ExecutionContext,
    ) -> None:

        print("Executing Web Search...")

        # TODO:
        # web_results = ...

        task.status = "completed"

    async def _handle_tool_call(
        self,
        task: ExecutionTask,
        context: ExecutionContext,
    ) -> None:

        print("Executing Tool Call...")

        # TODO:
        # tool_manager.execute(...)

        task.status = "completed"

    async def _handle_memory_store(
        self,
        task: ExecutionTask,
        context: ExecutionContext,
    ) -> None:

        print("Executing Memory Store...")

        # TODO:
        # await self.memory_manager.store(...)

        task.status = "completed"

    async def _handle_reflection(
        self,
        task: ExecutionTask,
        context: ExecutionContext,
    ) -> None:

        print("Executing Tool Call...")

        # TODO:
        # tool_manager.execute(...)

        task.status = "completed"