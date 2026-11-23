import logging

from pydantic import BaseModel, Field

from app.services.llm import gemini_service
from app.exceptions import AgentException

logger = logging.getLogger(__name__)


class ResearchPlan(BaseModel):
    questions: list[str] = Field(
        description="Four to six research questions"
    )


class PlannerAgent:

    def __init__(self):

        self.llm = gemini_service.get_structured_llm(
            ResearchPlan
        )

    def run(self, state):

        try:

            logger.info("Planner Agent started")

            topic = state["topic"]

            if not topic.strip():
                raise ValueError(
                    "Research topic cannot be empty"
                )

            prompt = f"""
            You are an expert research planner.

            Break the following topic into
            4 to 6 specific research questions.

            Questions should cover:
            - Background
            - Current developments
            - Benefits
            - Risks
            - Future trends

            Topic: {topic}
            """

            result = self.llm.invoke(prompt)

            if not result.questions:
                raise ValueError(
                    "No research questions generated"
                )

            logger.info(
                "Planner generated %d questions",
                len(result.questions)
            )

            return {
                "research_questions": result.questions
            }

        except Exception as e:

            logger.exception("Planner Agent failed")

            raise AgentException(
                "Planner Agent execution failed"
            ) from e


planner = PlannerAgent()


def planner_agent(state):
    return planner.run(state)
