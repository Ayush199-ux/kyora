from dataclasses import dataclass


@dataclass(slots=True)
class WebSearchResult:
    title: str
    url: str
    content: str
    score: float