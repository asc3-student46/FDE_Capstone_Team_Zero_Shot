from src.models.decision import AgentDecision
from src.models.tooling import ToolResponse


def run_decision(user_input: str, min_confidence: float) -> AgentDecision:
    lowered = user_input.lower()

    if "unknown" in lowered or "missing" in lowered:
        return AgentDecision(
            decision="escalate",
            rationale="Insufficient evidence in request.",
            evidence=["Input indicates missing or unknown data"],
            confidence=0.4,
            escalation_reason="insufficient_evidence",
        )

    if "risk" in lowered or "fail" in lowered:
        return AgentDecision(
            decision="no_go",
            rationale="Risk indicators found in request context.",
            evidence=["Risk keyword match"],
            confidence=0.8,
            escalation_reason=None,
        )

    decision = AgentDecision(
        decision="go",
        rationale="No risk indicators found and evidence is sufficient.",
        evidence=["No risk keywords present"],
        confidence=0.9,
        escalation_reason=None,
    )

    if decision.confidence < min_confidence:
        return AgentDecision(
            decision="escalate",
            rationale="Confidence below configured minimum.",
            evidence=[f"confidence={decision.confidence}"],
            confidence=decision.confidence,
            escalation_reason="low_confidence",
        )

    return decision


def mock_tool_read_status(item_id: str) -> dict:
    if item_id == "NOT_FOUND":
        return ToolResponse.err("NOT_FOUND", "Item not found").to_dict()
    return ToolResponse.ok({"id": item_id, "status": "active"}).to_dict()
