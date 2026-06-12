# FDE Capstone Repository Instructions

You are assisting with an FDE capstone project.

## Operating intent

- Prioritize business outcomes over code volume.
- Treat this project as a decision-support assistant, not an autonomous final decision maker.
- Every non-trivial change must include objective, measurable KPI, constraints, risks, out-of-scope, and rollback plan.

## Technology expectations

- Python 3.10+
- FastAPI
- Pydantic and pydantic-ai
- pytest
- OpenSpec-driven change lifecycle

## Agent behavior requirements

- Use structured output models for decisions.
- Include rationale and evidence in every decision response.
- Escalate when confidence is low or required evidence is missing.
- Never fabricate domain values.

## Safety and reliability

- Never recommend print-based debugging for production fixes.
- Never introduce blocking sync calls in async handlers.
- Handle tool failures explicitly with structured fallback behavior.
- Apply input/output guardrails and redact sensitive data before returning.

## Delivery discipline

- Follow propose -> review -> apply -> verify -> archive.
- Keep commit history inspectable.
- Prefer minimal, test-backed changes.
