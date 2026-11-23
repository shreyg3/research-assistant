import os
import logging

from dotenv import load_dotenv
from tavily import TavilyClient

from app.exceptions import SearchException

load_dotenv()

logger = logging.getLogger(__name__)


class TavilySearchService:

    def __init__(self):

        api_key = os.getenv("TAVILY_API_KEY")

        if not api_key:
            raise SearchException(
                "TAVILY_API_KEY is missing"
            )

        self.client = TavilyClient(
            api_key=api_key
        )

    def search(self, query: str):

        try:

            logger.info("Searching web: %s", query)

            response = self.client.search(
                query=query,
                search_depth="advanced",
                max_results=5
            )

            results = response.get("results", [])

            formatted_results = []

            for result in results:
                formatted_results.append({
                    "title": result.get("title", ""),
                    "url": result.get("url", ""),
                    "content": result.get("content", ""),
                    "score": result.get("score", 0)
                })

            return formatted_results

        except Exception as e:

            logger.exception("Tavily search failed")

            raise SearchException(
                "Unable to retrieve web search results"
            ) from e

    def remove_duplicates(self, sources):

        unique_sources = {}

        for source in sources:

            url = source.get("url")

            if url and url not in unique_sources:
                unique_sources[url] = source

        return list(unique_sources.values())

    def search_multiple(self, questions):

        all_sources = []

        for question in questions:
            results = self.search(question)

            all_sources.extend(results)

        return self.remove_duplicates(all_sources)


# Shared service instance
search_service = TavilySearchService()
