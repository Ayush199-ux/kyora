from enum import Enum


class AITask(str, Enum):

    CHAT = "chat"

    MEMORY = "memory"

    RESOLVER = "resolver"

    SUMMARY = "summary"

    PLANNER = "planner"

    INTENT = "intent"

    GRAPH = "graph"
