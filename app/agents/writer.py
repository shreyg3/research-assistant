import logging

from app.services.llm import gemini_service
from app.exceptions import AgentException

logger = logging.getLogger(__name__)


class WriterAgent:

    def __init__(self, llm_service):

        self.llm = llm_service

    def run(self, state):

        try:

            logger.info("Writer Agent started")

            topic = state["topic"]

            analysis = state["analysis"]

            verified_claims = state["verified_claims"]

            sources = state["sources"]

            references = "\n".join(

                [
                    f"""
                    [{s['source_id']}]
                    Title: {s['title']}
                    URL: {s['url']}
                    """
                    for s in sources
                ]

            )

            prompt = f"""
            You are a professional research report writer.

            Generate a detailed research report.

            Research Topic:
            {topic}

            Research Analysis:
            {analysis}

            Fact Checking Results:
            {verified_claims}

            Available References:
            {references}

            Follow this structure:

            # Research Report

            ## 1. Executive Summary

            ## 2. Introduction

            ## 3. Research Questions

            ## 4. Key Findings

            ## 5. Detailed Analysis

            ## 6. Opportunities

            ## 7. Risks and Challenges

            ## 8. Fact Checking Results

            ## 9. Conclusion

            ## 10. References

            Rules:

            - Use professional language.
            - Use source IDs like [S1] for citations.
            - Only use the provided references.
            - Never invent URLs or sources.
            - Clearly identify unverified claims.
            - Do not present unsupported statistics
              as established facts.
            - Distinguish findings from recommendations.
            """

            report = self.llm.invoke(prompt)

            if not report:
                raise ValueError(
                    "Report generation returned empty output"
                )

            logger.info("Research report generated")

            return {
                "final_report": report
            }

        except Exception as e:

            logger.exception("Writer Agent failed")

            raise AgentException(
                "Writer Agent execution failed"
            ) from e


writer = WriterAgent(
    llm_service=gemini_service
)


def writer_agent(state):
    return writer.run(state)
