import logging

from app.services.search import search_service
from app.exceptions import AgentException

logger = logging.getLogger(__name__)


class ResearcherAgent:

    def __init__(self, search):

        self.search = search

    def run(self, state):

        try:

            logger.info("Researcher Agent started")

            questions = state.get(
                "research_questions", []
            )

            if not questions:
                raise ValueError(
                    "No research questions available"
                )

            sources = self.search.search_multiple(
                questions
            )

            if not sources:
                raise ValueError(
                    "No research sources found"
                )

            # Assign source identifiers
            for index, source in enumerate(
                    sources, start=1
            ):
                source["source_id"] = f"S{index}"

            logger.info(
                "Collected %d unique sources",
                len(sources)
            )

            return {
                "sources": sources
            }

        except Exception as e:

            logger.exception("Researcher Agent failed")

            raise AgentException(
                "Researcher Agent execution failed"
            ) from e


researcher = ResearcherAgent(
    search=search_service
)


def researcher_agent(state):
    return researcher.run(state)
