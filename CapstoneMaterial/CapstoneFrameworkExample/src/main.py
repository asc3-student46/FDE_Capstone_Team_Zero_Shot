from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel

from src.agent_core import run_decision
from src.deps import get_settings
from src.guardrails.pipeline import redact_pii, validate_input
from src.models.decision import AgentDecision

app = FastAPI(title="FDE Capstone Agent")


class QueryRequest(BaseModel):
    prompt: str


@app.get("/health")
async def health() -> dict:
    return {"status": "ok"}


@app.post("/v1/query", response_model=AgentDecision)
async def query(request: QueryRequest, x_api_key: str = Header(default="")) -> AgentDecision:
    settings = get_settings()
    if x_api_key != settings.api_key:
        raise HTTPException(status_code=401, detail="Invalid API key")

    input_check = validate_input(request.prompt)
    if not input_check.passed:
        return AgentDecision(
            decision="escalate",
            rationale=f"Input rejected: {input_check.reason}",
            evidence=["Guardrail blocked request"],
            confidence=0.0,
            escalation_reason=input_check.reason,
        )

    clean_prompt = redact_pii(input_check.value or "")
    return run_decision(clean_prompt, settings.min_confidence)
