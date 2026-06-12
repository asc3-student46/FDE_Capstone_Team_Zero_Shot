import pytest
from pydantic import ValidationError

from src.models.decision import AgentDecision


def test_agent_decision_valid():
    decision = AgentDecision(
        decision="go",
        rationale="All checks passed",
        evidence=["check_a", "check_b"],
        confidence=0.9,
        escalation_reason=None,
    )
    assert decision.decision == "go"


def test_agent_decision_invalid_confidence():
    with pytest.raises(ValidationError):
        AgentDecision(
            decision="go",
            rationale="Bad confidence",
            evidence=["x"],
            confidence=1.5,
            escalation_reason=None,
        )
