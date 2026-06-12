# AI Practice Log

Purpose: capture how the team used Copilot with engineering judgment, including accepted output, rejected output, and corrective actions.

Minimum expectation per capstone cycle:
1. At least one accepted-output entry.
2. At least one rejected-or-corrected entry.
3. Evidence link to file, test, or review note.

## Entry template
- Date:
- Role:
- Task:
- Prompt used:
- Copilot output summary:
- Decision: accepted | accepted with edits | rejected
- Why this decision was made:
- Correction made (if any):
- Evidence link(s):
- Impact on quality, speed, or risk:
- Follow-up action:

## Worked examples

### Example A - Accepted with minor edits
- Date: 2026-06-11
- Role: ENG
- Task: Add health endpoint response envelope.
- Prompt used: Generate FastAPI health endpoint with typed response model.
- Copilot output summary: Produced endpoint and model wiring in src/main.py.
- Decision: accepted with edits
- Why this decision was made: Core structure was correct; we adjusted field names to match approved schema contract.
- Correction made: Renamed status_detail to status_reason and aligned response type in src/models/decision.py.
- Evidence link(s): src/main.py, src/models/decision.py, tests/test_health.py
- Impact on quality, speed, or risk: Saved implementation time while preserving contract fidelity.
- Follow-up action: Add contract test for missing field case.

### Example B - Rejected output due to schema drift
- Date: 2026-06-11
- Role: ARCH
- Task: Draft decision model extension.
- Prompt used: Add optional confidence field and fallback reason to decision model.
- Copilot output summary: Added nested payload that changed existing output envelope shape.
- Decision: rejected
- Why this decision was made: Output shape no longer matched approved design and would break existing tests and downstream parsing.
- Correction made: Rewrote model to preserve envelope and added fallback_reason as optional top-level field only.
- Evidence link(s): src/models/decision.py, openspec/changes/<change-id>/design.md, tests/test_decision_model.py
- Impact on quality, speed, or risk: Prevented breaking change and protected Category 1 correctness.
- Follow-up action: Add explicit schema-compatibility assertion to tests.

### Example C - Rejected output due to weak error handling
- Date: 2026-06-11
- Role: RES
- Task: Add tool invocation retry logic.
- Prompt used: Implement retries around external tool call.
- Copilot output summary: Added retry loop without timeout bound and without fallback path.
- Decision: rejected
- Why this decision was made: Introduced potential indefinite wait and violated resilience policy.
- Correction made: Implemented bounded retries plus timeout and deterministic fallback response.
- Evidence link(s): src/agent_core.py, src/guardrails/pipeline.py, tests/test_tools.py
- Impact on quality, speed, or risk: Reduced runtime risk and improved failure predictability.
- Follow-up action: Document timeout and retry limits in docs/rapid-peer-review.md.

### Example D - Accepted evidence-packaging support
- Date: 2026-06-11
- Role: QA
- Task: Draft first-pass risk summary for release docs.
- Prompt used: Summarize failing-path evidence from test run into release-ready bullets.
- Copilot output summary: Produced a concise issue list with severity buckets.
- Decision: accepted with edits
- Why this decision was made: Structure was useful, but one severity was overstated and needed evidence correction.
- Correction made: Reclassified one issue from High to Med and added explicit test output reference.
- Evidence link(s): docs/rapid-peer-review.md, docs/go-no-go-checklist.md, pytest output
- Impact on quality, speed, or risk: Improved decision quality and reduced handoff ambiguity.
- Follow-up action: Keep severity mapping rubric in QA notes.

## Rejection story template
- What was proposed:
- What was wrong:
- What we did instead:
- Why this was correct:
- Evidence path(s):

