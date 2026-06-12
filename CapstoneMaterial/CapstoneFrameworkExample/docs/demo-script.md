# Demo Script (3-5 Minutes)

Purpose: deliver a stakeholder-ready story that is short, verifiable, and aligned to rubric categories.

Target timing:
- Context and objective: 0:30
- Live demo: 2:00
- Design decisions and controls: 1:00
- Reflection and next improvement: 0:30
- Buffer for transition: 0:30

## 1. Context and objective (0:30)
Script starter:
- We built an agent flow that returns a clear decision with evidence-backed rationale under both normal and degraded conditions.
- The sponsor outcome is predictable decision support, not a black-box response.

Evidence anchors:
- src/main.py
- src/models/decision.py

## 2. Live demonstration (2:00)
Show sequence:
1. Run the service and submit one representative request.
2. Show response structure and explain key fields.
3. Trigger one controlled failure scenario to show fallback behavior.

Evidence anchors:
- tests/test_decision_model.py
- tests/test_guardrails.py
- docs/go-no-go-checklist.md

Presenter notes:
- Keep narration tied to observable output.
- Avoid implementation deep-dives unless asked.

## 3. Design decisions and controls (1:00)
Explain three intentional choices:
1. Typed output schema for deterministic integration behavior.
2. Guardrail checks for policy and failure handling.
3. RAPID governance artifacts for evidence-backed release decisions.

Evidence anchors:
- openspec/changes/<change-id>/design.md
- src/guardrails/pipeline.py
- docs/rapid-peer-review.md

## 4. What we would do differently (0:30)
Script starter:
- With one additional sprint, we would add broader edge-case test coverage and CI quality gates around failure-path assertions.
- This would reduce release-risk uncertainty and tighten the Go/No-Go decision signal.

Evidence anchors:
- tests/
- .github/workflows/ci.yml

## Worked example: claim-to-evidence mapping
| Demo claim | Proof artifact | Presenter line |
|---|---|---|
| The agent output is structured and predictable | src/models/decision.py; tests/test_decision_model.py | We validate shape and required fields before returning any decision. |
| Failure paths are controlled, not silent | src/guardrails/pipeline.py; tests/test_guardrails.py | If a dependency fails, we return deterministic fallback behavior instead of crashing. |
| Release decisions are evidence-backed | docs/rapid-peer-review.md; docs/go-no-go-checklist.md | We do not approve release based on confidence alone; we approve based on test and risk evidence. |

## Rehearsal checklist
- Total runtime remains between 3 and 5 minutes.
- Every major claim has at least one evidence artifact.
- At least one fallback demonstration path is prepared.
- Speaking transitions are assigned and practiced.

