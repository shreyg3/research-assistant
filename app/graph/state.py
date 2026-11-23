from typing import TypedDict, List, Dict, Any


class ResearchState(TypedDict, total=False):
    # User input
    topic: str

    # Planner output
    research_questions: List[str]

    # Researcher output
    sources: List[Dict[str, Any]]

    # Analyst output
    analysis: str

    # Fact checker output
    verified_claims: List[Dict[str, Any]]

    # Writer output
    final_report: str

    # Execution information
    status: str

    errors: List[str]
