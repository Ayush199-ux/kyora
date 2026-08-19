import os
from pathlib import Path

from tavily import TavilyClient
from dotenv import load_dotenv
load_dotenv(Path(__file__).parent / ".env")


class TavilySearchProvider:

    def __init__(self):

        api_key = os.getenv("TAVILY_API_KEY")

        if not api_key:
            raise ValueError(
                "TAVILY_API_KEY is not configured."
            )

        self._client = TavilyClient(
            api_key=api_key
        )

    def search(
        self,
        query: str,
        max_results: int = 5,
    ) -> list[dict]:

        response = self._client.search(
            query=query,
            search_depth="basic",
            topic="general",
            max_results=max_results,
            include_answer=False,
        )

        return response.get(
            "results",
            []
        )