from pydantic import BaseModel, Field


class ResearchRequest(BaseModel):
    topic: str = Field(
        min_length=5,
        max_length=500
    )


class VerifiedClaimResponse(BaseModel):
    claim: str

    status: str

    explanation: str

    source_ids: list[str]


class ResearchResponse(BaseModel):
    topic: str

    research_questions: list[str]

    total_sources: int

    analysis: str

    verified_claims: list[VerifiedClaimResponse]

    final_report: str
