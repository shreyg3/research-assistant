import logging

from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse

from app.schemas.request import (
    ResearchRequest,
    ResearchResponse
)

from app.graph.workflow import research_graph

from app.exceptions import (
    ResearchAssistantException,
    LLMException,
    SearchException,
    AgentException,
    WorkflowException
)

from app.logging_config import setup_logging

setup_logging()

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Research Assistant starting")

    yield

    logger.info("Research Assistant shutting down")


app = FastAPI(
    title="Multi-Agent AI Research Assistant",
    description=(
        "Research automation powered by "
        "Gemini, LangGraph and FastAPI"
    ),
    version="1.0.0",
    lifespan=lifespan
)


# -----------------------------
# Custom exception handlers
# -----------------------------

@app.exception_handler(LLMException)
async def handle_llm_error(request, exc):
    logger.error("Gemini service error: %s", exc)

    return JSONResponse(
        status_code=503,
        content={
            "error": "LLM_SERVICE_ERROR",
            "message": str(exc)
        }
    )


@app.exception_handler(SearchException)
async def handle_search_error(request, exc):
    logger.error("Search service error: %s", exc)

    return JSONResponse(
        status_code=502,
        content={
            "error": "SEARCH_SERVICE_ERROR",
            "message": str(exc)
        }
    )


@app.exception_handler(AgentException)
async def handle_agent_error(request, exc):
    logger.exception("Agent execution error")

    return JSONResponse(
        status_code=500,
        content={
            "error": "AGENT_EXECUTION_ERROR",
            "message": str(exc)
        }
    )


@app.exception_handler(WorkflowException)
async def handle_workflow_error(request, exc):
    logger.exception("Workflow error")

    return JSONResponse(
        status_code=500,
        content={
            "error": "WORKFLOW_ERROR",
            "message": str(exc)
        }
    )


@app.exception_handler(Exception)
async def handle_general_error(request, exc):
    logger.exception("Unexpected application error")

    return JSONResponse(
        status_code=500,
        content={
            "error": "INTERNAL_SERVER_ERROR",
            "message": "An unexpected error occurred."
        }
    )


# -----------------------------
# Health check endpoint
# -----------------------------

@app.get("/")
def home():
    return {
        "message": "Multi-Agent AI Research Assistant is running",
        "model": "Gemini",
        "status": "healthy"
    }


# -----------------------------
# Main research endpoint
# -----------------------------

@app.post(
    "/research",
    response_model=ResearchResponse
)
def conduct_research(request: ResearchRequest):
    try:

        logger.info(
            "Research request received: %s",
            request.topic
        )

        initial_state = {
            "topic": request.topic
        }

        # Execute LangGraph
        result = research_graph.invoke(
            initial_state
        )

        response = ResearchResponse(

            topic=result["topic"],

            research_questions=result[
                "research_questions"
            ],

            total_sources=len(
                result["sources"]
            ),

            analysis=result["analysis"],

            verified_claims=result[
                "verified_claims"
            ],

            final_report=result[
                "final_report"
            ]
        )

        logger.info("Research completed successfully")

        return response

    except ResearchAssistantException:

        # Let FastAPI's registered exception
        # handlers handle custom exceptions.
        raise

    except Exception as e:

        logger.exception(
            "Research workflow execution failed"
        )

        raise HTTPException(
            status_code=500,
            detail="Research execution failed"
        ) from e
