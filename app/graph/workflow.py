import logging

from langgraph.graph import StateGraph, START, END

from app.graph.state import ResearchState

from app.agents.planner import planner_agent
from app.agents.researcher import researcher_agent
from app.agents.analyst import analyst_agent
from app.agents.fact_checker import fact_checker_agent
from app.agents.writer import writer_agent

from app.exceptions import WorkflowException

logger = logging.getLogger(__name__)


def build_research_graph():
    try:

        logger.info("Building research graph")

        workflow = StateGraph(ResearchState)

        # Register agents
        workflow.add_node(
            "planner",
            planner_agent
        )

        workflow.add_node(
            "researcher",
            researcher_agent
        )

        workflow.add_node(
            "analyst",
            analyst_agent
        )

        workflow.add_node(
            "fact_checker",
            fact_checker_agent
        )

        workflow.add_node(
            "writer",
            writer_agent
        )

        # Define execution sequence
        workflow.add_edge(
            START,
            "planner"
        )

        workflow.add_edge(
            "planner",
            "researcher"
        )

        workflow.add_edge(
            "researcher",
            "analyst"
        )

        workflow.add_edge(
            "analyst",
            "fact_checker"
        )

        workflow.add_edge(
            "fact_checker",
            "writer"
        )

        workflow.add_edge(
            "writer",
            END
        )

        graph = workflow.compile()

        logger.info("Research graph compiled")

        return graph

    except Exception as e:

        logger.exception(
            "Unable to build research graph"
        )

        raise WorkflowException(
            "Research workflow initialization failed"
        ) from e


research_graph = build_research_graph()
