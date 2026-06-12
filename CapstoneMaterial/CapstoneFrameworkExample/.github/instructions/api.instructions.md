---
applyTo: "src/api/**"
---

# API implementation rules

- FastAPI endpoints use typed request and response models.
- Decision responses include decision, rationale, evidence, confidence, escalation_reason.
- Keep business logic out of route handlers.
- Use service functions for decision generation.
- Return consistent error shapes.
- Keep handlers async-safe.
