# FINAL Capstone Execution Workspace - Step-by-Step Runbook

This guide is the foolproof version of the project walkthrough.
It is written for someone with no prior project context who needs to execute the capstone quickly and correctly.

## 1) Mission and success criteria

Your goal is to produce a complete capstone evidence set that satisfies all six rubric categories:

1. Agent Functionality and Correctness
2. Spec-Driven Design Quality
3. Engineering Quality
4. RAPID Controls Execution
5. AI-Assisted Development Practice
6. Demonstration and Communication

You are done only when:

1. One end-to-end scenario works from API input to structured decision output.
2. OpenSpec artifacts are created, reviewed, and archived.
3. Tests pass and CI is configured.
4. RAPID review and go/no-go documents are completed with evidence.
5. Demo script is ready and timed.

## 2) What this folder already contains

This folder includes the essential capstone scaffold:

1. Copilot config layers under .github and AGENTS.md
2. OpenSpec structure under openspec
3. Pydantic models and settings in src/models and src/deps.py
4. Guardrail pipeline in src/guardrails
5. FastAPI app in src/main.py
6. Tests in tests
7. CI workflow in .github/workflows/ci.yml
8. RAPID and evidence docs under docs

## 3) Prerequisites

Required software:

1. Python 3.10 or higher
2. Git
3. VS Code
4. OpenSpec CLI installed and available in shell

Optional but recommended:

1. GitHub repository with branch protection for main
2. GitHub Actions enabled

## 4) One-time local setup

Run these commands in the FINAL folder.

Windows PowerShell:

1. python -m venv .venv
2. .\.venv\Scripts\Activate.ps1
3. python -m pip install --upgrade pip
4. pip install -r requirements.txt
5. Copy-Item .env.example .env

Then edit .env and set real values, especially API_KEY.

Checkpoint - setup complete:

1. pip list shows fastapi, pydantic, pydantic-settings, pytest
2. .env exists in the folder root

## 5) First validation run

Execute:

1. pytest -q
2. uvicorn src.main:app --reload

Then verify:

1. Open http://127.0.0.1:8000/docs
2. Open http://127.0.0.1:8000/health and confirm status ok

Checkpoint - runtime baseline complete:

1. Tests run without import errors
2. App boots successfully
3. Health endpoint returns ok

## 6) Capstone execution flow in strict order

Follow this exact sequence to minimize rework.

### Step A - Phase 0 controls first

Use these files:

1. .github/copilot-instructions.md
2. .github/instructions/api.instructions.md
3. .github/instructions/testing.instructions.md
4. AGENTS.md
5. .github/skills/developer/SKILL.md
6. .github/skills/reviewer/SKILL.md

What to do:

1. Confirm the rules reflect your project specifics.
2. Run a small baseline prompt in separate sessions to verify rules are active.
3. Record observations in docs/ai-practice-log.md.

### Step B - OpenSpec initialization and first cycle

Use:

1. openspec/config.yaml
2. openspec/changes/example-first-change

Commands:

1. openspec --version
2. openspec init
3. openspec config profile expanded

Lifecycle:

1. Explore
2. Propose
3. Review proposal, specs, design, tasks
4. Apply
5. Verify
6. Archive

Checkpoint:

1. openspec/specs has current source-of-truth spec files
2. openspec/changes has proposal and task history

### Step C - Build one complete scenario only

Use:

1. src/main.py
2. src/agent_core.py
3. src/models/decision.py
4. src/guardrails/pipeline.py

Requirement:

1. Produce structured decision output with rationale and evidence.
2. Escalate on low-confidence or blocked input conditions.

### Step D - Test quality and evidence

Use:

1. tests/test_decision_model.py
2. tests/test_guardrails.py
3. tests/test_tools.py
4. tests/test_health.py

What to prove:

1. Model validation behavior
2. Guardrail behavior
3. Tool success and error paths
4. Endpoint health

Run:

1. pytest -q

### Step E - RAPID controls and release gate

Complete:

1. docs/rapid-peer-review.md
2. docs/go-no-go-checklist.md

Must include:

1. Evidence references
2. Outstanding issues
3. Explicit recommendation and decision rationale

### Step F - CI and final verification

Use:

1. .github/workflows/ci.yml

Verify:

1. CI runs tests on push or PR
2. Artifacts upload works
3. Build fails on failing tests

### Step G - Demo preparation

Use:

1. docs/demo-script.md
2. docs/rubric-evidence-map.md

Deliverable:

1. Rehearsed 3 to 5 minute demo
2. Stakeholder-first framing
3. One concrete rejection and correction story

## 7) Human vs AI operator split

Human owner tasks:

1. Lock in-scope and out-of-scope
2. Approve proposal before apply
3. Approve verify and archive gates
4. Own RAPID conclusions and go/no-go decision
5. Own final demo narrative

AI and tooling tasks:

1. Draft first-pass specs and implementation
2. Generate test skeletons and expand matrices
3. Run verification loops
4. Draft review artifact structure

## 8) Critical files by rubric category

Category 1:

1. src/main.py
2. src/models/decision.py
3. tests/test_decision_model.py

Category 2:

1. openspec/config.yaml
2. openspec/changes
3. openspec/specs

Category 3:

1. tests
2. src/guardrails/pipeline.py
3. .github/workflows/ci.yml

Category 4:

1. docs/rapid-peer-review.md
2. docs/go-no-go-checklist.md

Category 5:

1. .github/copilot-instructions.md
2. .github/instructions
3. AGENTS.md
4. docs/ai-practice-log.md

Category 6:

1. docs/demo-script.md
2. docs/rubric-evidence-map.md

## 9) Common failure recovery

Problem: import errors in editor

1. Activate .venv in the same shell used for tests.
2. Reinstall requirements.
3. Confirm python interpreter in VS Code points to .venv.

Problem: unauthorized on query endpoint

1. Ensure API_KEY in .env is set.
2. Send matching X-API-Key header in requests.

Problem: OpenSpec artifacts not appearing

1. Confirm openspec init completed in this folder.
2. Confirm openspec/config.yaml exists and has valid context.

Problem: CI appears green on failing tests

1. Verify the final fail step exists in ci.yml.
2. Verify test command exits non-zero when tests fail.

## 10) Completion checklist

Before certification, confirm all of these are true:

1. One complete scenario is working end-to-end.
2. At least one OpenSpec cycle is completed and archived.
3. Tests cover model, guardrails, tools, and endpoint health.
4. RAPID peer review is complete with evidence.
5. Go/no-go checklist is complete with rationale.
6. AI practice log includes at least one rejected AI output.
7. Demo script is timed and rehearsed.
8. CI is configured and passing.

If all items above are true, this workspace is capstone-ready.

## For team-based execution (5+ people)

If you are working as a 5-person squad, refer to **EXECUTION-BOARD-5-PERSON.md** instead.

It includes detailed role assignments, parallel work streams, handoff protocols, daily standup format, and a precise 2-day task allocation that minimizes blocking and maximizes parallelization.
