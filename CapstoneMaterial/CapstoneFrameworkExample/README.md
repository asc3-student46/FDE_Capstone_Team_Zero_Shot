# FINAL Capstone Execution Workspace

This folder is a complete, runnable capstone starter that aligns to the FDE rubric and the implementation flow we discussed.

## What this includes

- Copilot configuration layers (repo instructions, path instructions, skills, guardrails)
- OpenSpec structure and starter references
- Pydantic-based decision and tool schemas
- Guardrail pipeline
- FastAPI app with health and query endpoints
- Unit tests and integration test
- CI workflow
- RAPID artifact templates
- AI practice log template

## Quick start

### Start here (team onboarding)

1. Complete Copilot/project setup first: [copilot-configuration-setup.md](copilot-configuration-setup.md)
2. Then run the 5-day execution plan: [RolePlaybooks/Capstone_Playbook.md](RolePlaybooks/Capstone_Playbook.md)

1. Open this folder in VS Code.
2. Create and activate a virtual environment.
3. Install dependencies:
   - `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and set values.
5. Run tests:
   - `pytest -q`
6. Run app:
   - `uvicorn src.main:app --reload`
7. Open API docs:
   - http://127.0.0.1:8000/docs

## Recommended operator workflow (minimum-time path)

### Human (H1)

- Lock scope and out-of-scope first.
- Approve proposal before apply.
- Approve verify and archive gates.
- Make final go/no-go decision.
- Own demo narrative.

### Agent/Tools

- Generate first-pass specs, code scaffolds, test matrices, and review drafts.
- Run OpenSpec lifecycle commands and test loops.
- Produce CI and artifact drafts for human approval.

## Capstone execution steps

1. Complete Phase 0 setup checks using files under `.github/` and `AGENTS.md`.
2. Initialize OpenSpec and use `openspec/config.yaml` context values.
3. Execute one full propose -> apply -> verify -> archive cycle.
4. Implement one end-to-end scenario with structured decision output.
5. Run all tests and close failing checks.
6. Complete RAPID documents in `docs/`.
7. Verify CI passes and artifacts are present.
8. Rehearse demo and debrief answers.

## OpenSpec commands

- `openspec --version`
- `openspec init`
- `openspec config profile expanded`
- `/opsx-explore`
- `/opsx-propose`
- `/opsx-apply`
- `/opsx-verify`
- `/opsx-archive`

## Critical rubric evidence locations

- Agent functionality: `src/`, `tests/`
- Spec-driven quality: `openspec/changes/`, `openspec/specs/`
- Engineering quality: `tests/`, `.github/workflows/ci.yml`
- RAPID controls: `docs/rapid-peer-review.md`, `docs/go-no-go-checklist.md`
- AI-assisted practice: `.github/`, `docs/ai-practice-log.md`
- Demo prep: `docs/demo-script.md`

## Copilot content exclusion (manual VS Code setting)

Set these in VS Code Copilot Content Exclusion:

- `**/__pycache__/**`
- `**/.venv/**`
- `**/node_modules/**`
- `**/openspec/changes/archive/**`

## For teams of 5+

If you are working with a team of 5 people, refer to [EXECUTION-BOARD-5-PERSON.md](EXECUTION-BOARD-5-PERSON.md).

This document includes:
- Role definitions (Project Lead, Spec/Arch Lead, Engineering Lead, QA Lead, DevOps/Evidence Lead)
- 2-day task allocation across all roles
- Parallel work streams and synchronization points
- Daily standup format and handoff protocol
- Risk management and contingency moves

## Notes

- This workspace is intentionally strict on traceability and evidence.
- Keep commits small and meaningful.
- Do not force-push or flatten history.
