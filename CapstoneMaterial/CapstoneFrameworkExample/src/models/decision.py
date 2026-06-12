from typing import Literal

from pydantic import BaseModel, Field, field_validator


class AgentDecision(BaseModel):
    decision: Literal["go", "no_go", "escalate"]
    rationale: str = Field(min_length=1)
    evidence: list[str] = Field(min_length=1)
    confidence: float = Field(ge=0.0, le=1.0)
    escalation_reason: str | None = None

    @field_validator("evidence")
    @classmethod
    def evidence_required_for_go(cls, value: list[str], info):
        if info.data.get("decision") == "go" and not value:
            raise ValueError('A "go" decision requires evidence')
        return value
