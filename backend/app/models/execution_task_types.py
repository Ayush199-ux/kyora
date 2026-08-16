from enum import Enum


class ExecutionTaskType(str, Enum):

    MEMORY_SEARCH = "memory_search"

    GRAPH_LOOKUP = "graph_lookup"

    SUMMARY_LOOKUP = "summary_lookup"

    WEB_SEARCH = "web_search"

    TOOL_CALL = "tool_call"

    AI_GENERATION = "ai_generation"

    MEMORY_STORE = "memory_store"

    REFLECTION = "reflection"