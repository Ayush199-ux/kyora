from app.web.models import WebSearchResult
from app.web.provider import TavilySearchProvider


class WebSearchManager:

    def __init__(self):

        self._provider = TavilySearchProvider()

    async def search(
        self,
        query: str,
    ) -> list[WebSearchResult]:

        print(f"Web search query: {query}")

        results = self._provider.search(
            query=query,
            max_results=5,
        )

        web_results = []

        for result in results:

            web_results.append(
                WebSearchResult(
                    title=result.get(
                        "title",
                        ""
                    ),
                    url=result.get(
                        "url",
                        ""
                    ),
                    content=result.get(
                        "content",
                        ""
                    ),
                    score=result.get(
                        "score",
                        0.0
                    ),
                )
            )

        print(
            f"Web search returned "
            f"{len(web_results)} results"
        )

        return web_results