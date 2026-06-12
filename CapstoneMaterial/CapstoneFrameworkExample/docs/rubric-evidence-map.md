# Rubric Evidence Map

Purpose: map each rubric category to concrete repository evidence so reviewers can validate claims quickly.

## Category 1 - Agent functionality and correctness
Primary evidence:
- src/main.py
- src/models/decision.py
- src/models/tooling.py
- tests/test_decision_model.py
- tests/test_tools.py

Reviewer checks:
- End-to-end flow executes without crash.
- Output shape matches model contracts.
- Decision rationale is present and evidence-backed.

## Category 2 - Spec-driven design quality
Primary evidence:
- openspec/changes/<change-id>/proposal.md
- openspec/changes/<change-id>/design.md
- openspec/changes/<change-id>/tasks.md
- openspec/specs/

Reviewer checks:
- Proposal scope is coherent and reflected in tasks.
- Design decisions are represented in implementation.
- Tasks track completed work without backfill ambiguity.

## Category 3 - Engineering quality
Primary evidence:
- tests/
- src/guardrails/pipeline.py
- src/agent_core.py
- .github/workflows/ci.yml

Reviewer checks:
- Tests cover success, failure, and guardrail behavior.
- Error handling and fallback behavior are explicit.
- CI reflects truthful pass/fail outcomes.

## Category 4 - RAPID controls execution
Primary evidence:
- docs/rapid-peer-review.md
- docs/go-no-go-checklist.md

Reviewer checks:
- All six RAPID peer-review criteria are completed.
- Go/No-Go checklist sections are completed with evidence-backed rationale.
- Final decision status and conditions are explicit.

## Category 5 - AI-assisted development practice
Primary evidence:
- .github/copilot-instructions.md
- .github/instructions/
- AGENTS.md
- docs/ai-practice-log.md
- commit history and prompt/design notes

Reviewer checks:
- Team can show accepted and rejected Copilot outputs.
- Corrections are justified with engineering rationale.
- Iterative development is visible in project history.

## Category 6 - Demonstration and communication
Primary evidence:
- docs/demo-script.md
- docs/rubric-evidence-map.md
- docs/rapid-peer-review.md (summary recommendation)

Reviewer checks:
- Demo is completed in 3 to 5 minutes.
- Design decisions are explained with proof, not assertions.
- Team can identify one concrete improvement with more time.

## Ready-to-review checklist
- Every category has at least one code artifact and one supporting evidence artifact.
- Evidence paths resolve to current repository files.
- Category 4, 5, and 6 artifacts are updated before final rehearsal.

