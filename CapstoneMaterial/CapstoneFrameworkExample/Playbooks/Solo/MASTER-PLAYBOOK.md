# Capstone 5-Day Master Playbook – Complete Sequential Guide

**For Solo Practitioners & Teams: Everything You Need, All In One Place**

This master playbook consolidates all content from the Capstone Playbook and all six role runbooks (roleA.md through roleF.md) into a single, day-by-day, task-by-task reference. Follow this document sequentially. No jumping between files required.

> **Role tags in parentheses** – e.g., *(Role A)* – indicate which role originally owned the step. If working solo, you perform all steps yourself.

---

## Table of Contents

1. [Mission & Definition of Done](#1-mission--definition-of-done)
2. [Expert Role Framing](#2-expert-role-framing)
3. [Pre-Project Setup – Do This Before Day 1](#3-pre-project-setup--do-this-before-day-1)
4. [Daily Startup Ritual & Preflight Standard](#4-daily-startup-ritual--preflight-standard)
5. [Human Lane vs Agent Lane](#5-human-lane-vs-agent-lane)
6. [Day 1 – Spec Foundation & Constraints Lock](#6-day-1--spec-foundation--constraints-lock)
7. [Day 2 – Implementation & Resilience Start](#7-day-2--implementation--resilience-start)
8. [Day 3 – Feature Hardening & Quality Testing](#8-day-3--feature-hardening--quality-testing)
9. [Day 4 – Evidence, Story Design & Release Prep](#9-day-4--evidence-story-design--release-prep)
10. [Day 5 – Final Demo, Rehearsal & Release](#10-day-5--final-demo-rehearsal--release)
11. [Role Completion Checklists](#11-role-completion-checklists)
12. [Success Tips by Role](#12-success-tips-by-role)
13. [Appendix – Commands, Definitions & Quick Reference](#13-appendix--commands-definitions--quick-reference)

---

# 1. Mission & Definition of Done

## Team Kickoff Note *(Capstone Playbook)*

Okay team, this playbook is your daily navigation guide. The goal is to help you move fast without missing critical quality gates. Treat each day like a mini-sprint: complete the objective, validate outcomes, and hand off clean evidence to the next role.

If you're working solo, you're playing all six roles. Pace yourself and complete each role's tasks fully before moving to the next phase.

**Daily startup ritual:** At the start of each work session, paste the full context from `daily-copilot-context.md` into your Copilot Chat window. This refreshes Copilot's understanding of the project scope, rubric categories, deliverables, and critical rules. Takes 30 seconds to paste, saves hours of misdirection.

## Mission

**Deliver one complete, evidence-backed capstone implementation that satisfies all rubric categories.**

## Definition of Done

- [ ] End-to-end scenario works with structured output
- [ ] OpenSpec lifecycle is complete and archived
- [ ] Test suite passes locally and in CI
- [ ] RAPID and go/no-go artifacts are complete with evidence links
- [ ] Demo plus fallback path are rehearsed and approved

---

# 2. Expert Role Framing

*(Capstone Playbook)*

| Role | Title | Primary Responsibility | Primary Rubric Category |
|------|-------|------------------------|------------------------|
| **A** | Solutions Architect | Specification and contract governance | Category 2: Spec-Driven Design Quality |
| **B** | AI Agent Implementation Engineer | Feature delivery and contract adherence | Category 1: Agent Functionality |
| **C** | System Resilience & Fault Tolerance Engineer | Retries, fallback, idempotency | Category 4: RAPID Controls |
| **D** | Quality Assurance & Test Automation Engineer | Proof and risk evidence | Category 3: Engineering Quality |
| **E** | Platform and Site Reliability Engineer | Runtime, API, CI truthfulness | Category 3: Engineering Quality |
| **F** | Technical Product Storytelling Lead | Demo narrative, timing, contingency | Category 6: Demo & Communication |

**Decision rule:** No artifact is final until approved by the human gate owner.

---

# 3. Pre-Project Setup – Do This Before Day 1

*(Capstone Playbook + Role B)*

Use the dedicated setup guide: `copilot-configuration-setup.md`

What this gives you:
1. Templates and examples for `.github/copilot-instructions.md`
2. Path-scoped rules for `.github/instructions/*.instructions.md`
3. OpenSpec context setup for `openspec/config.yaml`
4. Agent guardrails in `AGENTS.md`
5. Custom SKILL.md patterns for developer/reviewer workflows
6. A one-time pre-Day-1 verification checklist

**Time investment:** 1–2 hours one time, then reuse across all teams.

## Pre-Day-1 Verification Checklist

- [ ] All team members have access to the repo (can push/pull without errors)
- [ ] Python 3.10+ is installed (`python --version` in terminal)
- [ ] OpenSpec is installed (`openspec --version` returns 1.2.0 or later)
- [ ] Dependencies are synced with UV (`uv sync` completes without errors)
- [ ] Runtime credentials are configured with a real OpenAI key (`OPENAI_API_KEY` is set)
- [ ] Model setting is configured (`AI_MODEL=openai:gpt-5.4-mini`, unless project has an approved alternative)
- [ ] GitHub Copilot is enabled in VS Code and set to **Agent Mode** (not Inline Completions)
- [ ] Role A has read the Capstone Rubric (FDE_Capstone_Rubric_v5.md) and knows the 6 categories
- [ ] All roles have read Sections 1–4 of this playbook

**If any checkbox fails? Stop. Ask the team lead or Role E to fix it before you continue.**

## Setup Commands (run from project root)

```powershell
uv sync
```

## Credential Configuration (set in your runtime environment)

```text
OPENAI_API_KEY=<your_real_key>
AI_MODEL=openai:gpt-5.4-mini
```

## Validation Checkpoint

1. `uv sync` finishes with no package resolution/install errors
2. `OPENAI_API_KEY` is available to the running app process
3. `AI_MODEL` is set to `openai:gpt-5.4-mini` unless an approved project-specific default is documented

---

# 4. Daily Startup Ritual & Preflight Standard

*(Capstone Playbook + Role A + Role E)*

**What is preflight?** A 2-minute health check every morning to confirm the team is on the right branch, the right folder exists, and CI infrastructure is ready. Think of it like checking your car's oil before a road trip.

## Run Once at the Start of Each Day

```powershell
$changeId = Get-ChildItem openspec/changes -Directory | Sort-Object LastWriteTime -Descending | Select-Object -First 1 -ExpandProperty Name
Write-Host "Active change id: $changeId"
Get-Location
git branch --show-current
Test-Path .github/workflows/ci.yml
```

## Expected Outcomes

1. **$changeId** should be a folder name like `release-readiness-agent-001` (not empty)
2. **Get-Location** should show you're in the project root (folder with src/, tests/, openspec/)
3. **git branch** should show `main` or your team's designated branch
4. **Test-Path** should return `True` (CI workflow exists)

## If Preflight Fails

- **$changeId is empty?** Run `/opsx-explore` or `/opsx-propose` first. Ask Role A to confirm the change-id before continuing.
- **You're in the wrong folder?** Navigate to the project root and rerun preflight.
- **Wrong branch?** Run `git checkout main` (or your team branch) and rerun preflight.
- **CI workflow doesn't exist?** Ask Role E to verify GitHub Actions setup is complete.

**Who checks preflight?** Role A or Role E, ~1 minute. If preflight fails, entire team waits for fix – don't proceed without green lights on all four checks.

---

# 5. Human Lane vs Agent Lane

*(Capstone Playbook)*

## Human Lane – Must Approve

1. Scope and non-goal lock
2. Proposal approval before apply
3. Verify and archive approval
4. Go/no-go final decision
5. Final demo sign-off

## Agent and Tool Lane – Parallelized Execution

1. Draft specs, code scaffolds, tests, and evidence docs
2. Execute command loops and validation checks
3. Produce evidence mapping and risk summaries for human review

---

# 6. Day 1 – Spec Foundation & Constraints Lock

**Time budget:** 3–5 hours total team time  
**Who leads:** Role A (80% of the day), all other roles review for feasibility  

**Goal:** Lock down a written agreement (spec) that says "here's what we're building, here are the constraints, and here's the step-by-step plan to build it." This is your team's north star for the next 5 days. Everything implementation does must follow this spec. Everything testing does must prove this spec is correct.

**Definition of success:** By end of Day 1, you have one written, approved plan that:
- Clearly states the problem you're solving
- Lists what you're building (in-scope) and what you're NOT building (out-of-scope)
- Breaks the work into 10–20 specific, measurable tasks
- Maps each task to a file and a success condition

---

## Run Daily Preflight First

```powershell
$changeId = Get-ChildItem openspec/changes -Directory | Sort-Object LastWriteTime -Descending | Select-Object -First 1 -ExpandProperty Name
Write-Host "Active change id: $changeId"
Get-Location
git branch --show-current
Test-Path .github/workflows/ci.yml
```

All four must pass. If not, see Section 4 troubleshooting.

---

## Phase 0 – Controls and Context Lock *(Role A, Day 1, Hours 0–1.5)*

**Coach note *(Role A)*:** This phase is your foundation. From planning calculations, this should take about 45 minutes total. If you rush here, every downstream role will inherit confusion.

---

### Task 0.1 – Initialize OpenSpec Infrastructure

**Owner:** Role A | **ETA:** 10 minutes

**What you're doing:** Setting up the OpenSpec framework that will manage your specification lifecycle. One-time initialization.

**Commands to run:**

```powershell
openspec --version
openspec init
openspec config profile expanded
```

**Expected result files:**
1. `openspec/config.yaml`
2. `openspec/specs/` (directory)
3. `openspec/changes/` (directory)

**Validation:**

```powershell
Get-ChildItem openspec
```

**Pass if:** All three items exist (config.yaml, specs/, changes/)  
**Fail if:** Any directory is missing or config.yaml is empty  
**If result is wrong:** Rerun `openspec init` from repository root and reload VS Code.

---

### Task 0.2 – Review Constraints and Baseline Models

**Owner:** Role A | **ETA:** 20 minutes

**What you're doing:** Understanding the guardrails and data contracts that govern your project. These are the rules all downstream work must follow.

**Files to review (in order):**
1. `.github/copilot-instructions.md` – Rule book for Copilot behavior
2. `.github/instructions/api.instructions.md` – API-specific constraints
3. `.github/instructions/testing.instructions.md` – Testing constraints
4. `AGENTS.md` – Agent guardrails and behavior policies
5. `src/models/decision.py` – Data contract for decision objects
6. `src/models/tooling.py` – Data contract for tool response objects

**For each file, ask yourself:**
- What constraints does this set on implementation?
- What constraints does this set on testing or API behavior?
- Are there any conflicts between files?

**Write down 2–3 bullet points per file.**

**Success:** You can name at least 3 rules enforced by constraints.

---

### Task 0.3 – Define Scenario Statement and Lock Baseline Contracts

**Owner:** Role A | **ETA:** 25 minutes

**What you're doing:** Creating a clear, concise problem statement and confirming data contracts are aligned with the scenario.

> **Important:** Open a FRESH Copilot Chat window (not the same one as any prior session – fresh context is crucial).

**Copilot prompt for this phase *(Role A)*:**

```
You are an expert Solutions Architect specializing in specification-driven design and AI system contracts.
Your task is to review and lock the control baseline that governs all downstream implementation.

CONSTRAINT FILES:
[Paste content of .github/copilot-instructions.md]
[Paste content of .github/instructions/api.instructions.md]
[Paste content of .github/instructions/testing.instructions.md]
[Paste content of AGENTS.md]

BASELINE MODELS:
[Paste content of src/models/decision.py]
[Paste content of src/models/tooling.py]

TEAM SCOPE:
[Describe team size, availability, and demo time constraints]

Your task:
1. Identify what control constraints are already in place
2. Note any conflicts between constraints and baseline models
3. Define what the scenario statement should cover
4. List constraints requiring specification design decisions

Generate:
- Controls summary (2-3 sentences)
- Scenario statement for docs/demo-script.md (1-2 sentences: problem + expected outcome)
- List of "specification decisions needed" (3-5 items)

Format: clear, specific, tied to actual files.
```

**Expected result files:**
1. `docs/demo-script.md` (create/update with scenario statement)
2. `docs/ai-practice-log.md` (log this phase completion)

**Validation:** Confirm scenario text has explicit in-scope and out-of-scope language.

**Success looks like:**
- One clear written scenario statement (1–2 sentences)
- List of constraints that apply to the agent
- All roles agree on the scenario

**If result is wrong:** Rewrite scenario to remove implementation details, keep business outcome first.

---

### Phase 0 Gate Check *(Role A)*

**Gate owner:** Human gate owner (instructor/team lead)  
**Gate decision:** Approve or request revision of scope and scenario

> **Do NOT proceed to Phase 1 until scope and scenario are approved.**

---

## Phase 1 – Spec Proposal Ownership *(Role A, Day 1, Hours 1.5–5)*

**Coach note *(Role A)*:** This is your highest leverage phase and usually takes 60–80 minutes. Your goal is to produce a proposal package that is specific enough for ENG and QA to execute without guessing.

### Important Terminology

- **Spec:** A written agreement about what you're building and how. Not code. Not comments. A document.
- **Proposal:** The "why" and "what" – the problem statement and scope boundaries.
- **Design:** The "how" – the technical approach, data flows, and critical decisions.
- **Tasks:** Specific, measurable work items. "Create `src/models/decision.py` with Decision class" is a task. "Model the decision space" is not.

---

### Task 1.1 – Explore Current Behavior and Gap List

**Owner:** Role A | **ETA:** 20 minutes

**What you're doing:** Using OpenSpec to analyze the current repo state and identify gaps.

**In Copilot Chat (new window, fresh context):**

```text
/opsx-explore
```

**Pass if:** OpenSpec reports current repo structure and lists at least 5 observed gaps or missing components.  
**Fail if:** Output is generic or doesn't reference actual files.  
**If result is wrong:** Rerun with prompt "list only observed gaps tied to current files".

---

### Task 1.2 – Generate Proposal, Design, and Tasks

**Owner:** Role A | **ETA:** 40 minutes

**What you're doing:** Generating three critical documents that form your specification.

**In Copilot Chat:**

```text
/opsx-propose
```

**Expected result files:**
1. `openspec/changes/<change-id>/proposal.md`
2. `openspec/changes/<change-id>/design.md`
3. `openspec/changes/<change-id>/tasks.md`

**Validation:**

```powershell
$changeId = Get-ChildItem openspec/changes -Directory | Sort-Object LastWriteTime -Descending | Select-Object -First 1 -ExpandProperty Name
Get-Content "openspec/changes/$changeId/proposal.md" | Select-Object -First 20
Get-Content "openspec/changes/$changeId/design.md" | Select-Object -First 20
Get-Content "openspec/changes/$changeId/tasks.md" | Select-Object -First 30
```

**Pass if:** All three files exist, internally consistent, reference specific file paths and acceptance criteria  
**Fail if:** Files are missing, ambiguous, or contradict baseline models  
**If result is wrong:** Regenerate only missing or ambiguous files while keeping scope fixed.

---

### Task 1.3 – Add Measurable Acceptance Criteria to Each Task

**Owner:** Role A | **ETA:** 20 minutes

**What you're doing:** Ensuring every task in tasks.md has a clear "done when" condition.

Open: `openspec/changes/<change-id>/tasks.md`

**For each task, verify the "done when" field contains a measurable condition such as:**
- Test passes: `pytest -k test_name`
- File exists and contains: `grep "pattern" src/file.py`
- Endpoint returns: Status 200 with schema X
- No linting errors: `pylint src/module.py`

**Success:** Every task has a specific, measurable success condition.

---

### Phase 1 Gate Check *(Role A)*

**Gate owner:** Human gate owner  
**Gate decision:** Approve proposal before /opsx-apply

> **Do NOT proceed to Day 2 until proposal is approved.**

---

## Day 1 Summary Checkpoint

Before moving to Day 2, verify:

- [ ] Daily preflight passed
- [ ] OpenSpec initialized (config.yaml, specs/, changes/ exist)
- [ ] Baseline constraints reviewed and documented
- [ ] Phase 0 gate: Human gate owner approved scope and scenario
- [ ] proposal.md, design.md, tasks.md generated
- [ ] All tasks have measurable acceptance criteria
- [ ] Phase 1 gate: Human gate owner approved proposal

---

# 7. Day 2 – Implementation & Resilience Start

**Time budget:** 5–7 hours  
**Goals:** Set up clean environment, begin implementing specs, define failure policy, validate CI baseline

---

## Run Daily Preflight First

```powershell
$changeId = Get-ChildItem openspec/changes -Directory | Sort-Object LastWriteTime -Descending | Select-Object -First 1 -ExpandProperty Name
Write-Host "Active change id: $changeId"
Get-Location
git branch --show-current
Test-Path .github/workflows/ci.yml
```

---

## Phase 0 (Role B) – Environment Readiness *(Role B, Day 1–2)*

**Coach note *(Role B)*:** This setup phase should take around 20–30 minutes. A clean environment here saves hours of debugging later.

### Task B0.1 – Prepare Local Environment and Dependencies

**Owner:** Role B | **ETA:** 20 minutes

**What you're doing:** Creating a clean, reproducible Python virtual environment.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

**Expected result files:**
1. `.venv/` (activated)
2. Installed packages from requirements.txt

**Validation:**

```powershell
pytest -q
```

**Pass if:** Test collection runs without import or dependency errors  
**Fail if:** Module-not-found, interpreter mismatch, or environment activation errors  
**If result is wrong:** Resolve dependency errors first, then rerun pytest.

**Copilot prompt for this phase *(Role B)*:**

```
You are an expert AI Agent Implementation Engineer responsible for making this repository runnable,
repeatable, and ready for implementation work.

PROJECT BASELINE:
[Paste requirements.txt and any setup notes from README or docs]

CURRENT ENVIRONMENT STATUS:
[Paste output from venv creation, pip install, and initial pytest -q run]

Your task:
1. Verify environment setup is complete and reproducible for another engineer
2. Identify missing packages, version conflicts, or import-path issues
3. Produce a concise dependency troubleshooting checklist for common failures
4. Confirm baseline run commands and expected outputs

Generate:
- Environment readiness summary (pass/fail with reasons)
- Setup checklist with exact commands
- Troubleshooting section for the top 3 likely setup failures

Format: action-oriented, command-specific, and tied to this repository.
```

---

## Phase 1 (Role B) – Build Implementation from Approved Proposal *(Role B, Day 2)*

**Coach note *(Role B)*:** This is your core delivery window, usually 60–90 minutes. Implement in small increments and test each milestone.

### Task B1.1 – Execute Approved Spec Tasks into Source Files

**Owner:** Role B | **ETA:** 45 minutes

**What you're doing:** Implementing tasks from your approved specification in order.

> Follow tasks.md in order. Do not skip ahead or reorder.

**Copilot prompt for this phase *(Role B)*:**

```
You are an expert AI Agent Implementation Engineer. Your task is to implement approved scope exactly
as defined by specification artifacts.

APPROVED TASKS:
[Paste openspec/changes/<change-id>/tasks.md]

APPROVED DESIGN CONSTRAINTS:
[Paste relevant sections of openspec/changes/<change-id>/design.md]

CURRENT CODEBASE SNAPSHOT:
[Paste key sections of src/agent_core.py, src/main.py, src/models/decision.py, src/models/tooling.py]

Your task:
1. Implement tasks in order with minimal drift
2. Preserve schemas and response contracts exactly
3. Keep each change incremental and test after each logical unit
4. Flag any task ambiguity or conflicts instead of guessing

For each completed task, provide:
- Changed file(s)
- What was implemented
- How it was validated (test command or file check)

Format: implementation log style, deterministic and verifiable.
```

**In terminal:**

```text
/opsx-apply
```

**Expected result files:**
1. `src/agent_core.py`
2. `src/main.py`
3. `src/models/decision.py`
4. `src/models/tooling.py`
5. `src/deps.py`

**Validation:**

```powershell
pytest -q
uvicorn src.main:app --reload
```

**Pass if:** Tasks committed, tests compile, no contract violations  
**Fail if:** Schema deltas violate design.md, tests fail to collect  
**If result is wrong:** Stop and compare code deltas to `openspec/changes/<change-id>/tasks.md`.

---

### Task B1.2 – Resume Interrupted Implementation (if needed)

**Owner:** Role B | **ETA:** 15 minutes | *Only use when /opsx-apply ended early*

**In Copilot Chat:**

```text
/opsx-continue
```

**Validation:** Confirm only pending tasks were touched.  
**If result is wrong:** Split unresolved tasks into smaller steps and rerun.

---

## Phase 0 (Role C) – Write Failure Policy *(Role C, Day 1–2, concurrent with Role B)*

**Coach note *(Role C)*:** This should take about 30–45 minutes. If failure behavior is not defined first, everyone implements different assumptions.

### Task C0.1 – Define Failure Policy Before Writing Resilience Code

**Owner:** Role C | **ETA:** 30–45 minutes

**What you're doing:** Writing down exactly how the system should behave when things fail – before any resilience code is written.

**Step-by-step:**

1. Open `openspec/changes/<change-id>/proposal.md`
2. Open `openspec/changes/<change-id>/design.md`
3. List major failure scenarios:
   - Tool call error
   - Timeout (LLM or external call)
   - Invalid response format
   - Dependency unavailable
4. For each scenario, decide:
   - Timeout limit (example: 5 seconds)
   - Retry rule (example: up to 3 tries, 1s then 2s delay)
   - Fallback behavior (example: return safe cached response)
   - Logging requirement (example: log attempt number and failure reason)
5. Add this policy to `docs/rapid-peer-review.md` under a "Role C: Failure Policy" section

**Copilot prompt for this phase *(Role C)*:**

```text
You are helping Role C define failure policy.
Use proposal.md and design.md.
For each major failure scenario, produce:
1) timeout value
2) retry rule
3) fallback behavior
4) log message format
Keep language simple and operational.
```

**Done checklist:**
- [ ] At least 4 failure scenarios documented
- [ ] Each scenario has timeout, retry, fallback, and logging guidance
- [ ] Role A reviewed and agreed

**If stuck:** Say in team chat: "Role C blocked: failure policy unclear for <scenario>. Need Role A decision before implementation."

---

## Phase 0 (Role E) – Runtime and CI Baseline *(Role E, Day 1–2, concurrent)*

**Coach note *(Role E)*:** This baseline phase should take around 30–45 minutes. Stable startup and truthful CI are prerequisites for every other role's confidence.

### Task E0.1 – Validate Environment, Startup Path, and CI Baseline Behavior

**Owner:** Role E | **ETA:** 30 minutes

**What you're doing:** Establishing that the app starts cleanly and CI exists and is well-formed.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
pytest -q
uvicorn src.main:app --reload
```

**Expected result files:**
1. `src/main.py` (validated startup path)
2. `.github/workflows/ci.yml` (present and parseable)
3. `docs/go-no-go-checklist.md` (baseline note)

**Pass if:** uvicorn prints "Uvicorn running on", pytest -q shows 0 import errors, and `.github/workflows/ci.yml` contains "pytest"  
**Fail if:** App crashes, pytest has import errors, or CI workflow is missing pytest  
**If result is wrong:** Fix startup or workflow syntax before moving to endpoint checks.

**Copilot prompt for this phase *(Role E)*:**

```
You are an expert Platform Engineer and Site Reliability Engineer establishing a reproducible runtime
and CI baseline that the team can trust.

SETUP INPUTS:
[Paste requirements.txt, startup commands, and current workflow file]

BASELINE OUTPUTS:
[Paste output of venv setup, pip install, pytest -q, and app startup logs]

Your task:
1. Verify local runtime boot sequence is deterministic
2. Confirm /health and /docs behavior is stable
3. Validate CI workflow structure and test execution readiness
4. Identify setup risks likely to break demo or release

Generate:
- Runtime baseline checklist
- CI baseline validation notes
- Top startup/CI risks with immediate mitigations

Format: operations-focused and executable by any teammate.
```

---

## Day 2 Summary Checkpoint

Before moving to Day 3, verify:

- [ ] Daily preflight passed
- [ ] Role B: venv ready, dependencies installed
- [ ] Role B: /opsx-apply executed, source files created, tests passing locally
- [ ] Role C: Failure policy written for at least 4 scenarios
- [ ] Role E: App starts cleanly, CI workflow exists
- [ ] Preflight re-verified: all four checks green

---

# 8. Day 3 – Feature Hardening & Quality Testing

**Time budget:** 4–6 hours  
**Goals:** Harden implementation with guardrails, add all resilience controls, write the test suite

---

## Run Daily Preflight First

```powershell
$changeId = Get-ChildItem openspec/changes -Directory | Sort-Object LastWriteTime -Descending | Select-Object -First 1 -ExpandProperty Name
Write-Host "Active change id: $changeId"
Get-Location
git branch --show-current
Test-Path .github/workflows/ci.yml
```

---

## Phase 2 (Role B) – Feature Hardening *(Role B, Day 3)*

**Coach note *(Role B)*:** Plan about 45–60 minutes for hardening. Your goal is reliability and schema consistency under both normal and error paths.

### Task B2.1 – Integrate Guardrails and Harden Error-Handling Paths

**Owner:** Role B | **ETA:** 35 minutes

**What you're doing:** Adding guardrail integration and error handling so the API always returns valid schema-compliant responses.

```powershell
pytest -q
uvicorn src.main:app --reload
```

**Expected result files:**
1. `src/guardrails/pipeline.py`
2. `src/main.py` (updated)
3. `src/agent_core.py` (updated)

**Validation:** Check `/health` and `/docs` load, verify response shape from query endpoint.

**Copilot prompt for this phase *(Role B)*:**

```
You are an expert AI Agent Implementation Engineer focused on runtime hardening and contract-safe behavior.

APPROVED CONTRACTS:
[Paste schema and guardrail requirements from design.md/tasks.md]

CURRENT IMPLEMENTATION:
[Paste key sections of src/agent_core.py, src/main.py, src/models/decision.py]

GUARDRAIL LOCATION:
src/guardrails/pipeline.py (or equivalent)

Your task:
1. Show how guardrails wrap each agent function
2. Verify error paths return valid schema
3. Ensure no silent failures or partial responses
4. Add logging at guardrail entry/exit points

Output:
- Code changes for hardening
- Test for guardrail behavior (at least one per major guardrail)

Keep output schema deterministic and testable.
```

**Pass if:** Guardrails integrated, error handling proves schema consistency  
**If result is wrong:** Correct contract mismatch before adding new features.

---

## Phase 1 & 2 (Role C) – Build Safe Execution Flow & Add Resilience Controls *(Role C, Day 2–3)*

**Coach note *(Role C)*:** Plan 75–105 minutes. Do NOT implement all controls at once. Use this order: 1) Timeout, 2) Retry, 3) Fallback, 4) Idempotency.

### Execution Lane Callout *(Role C)*

- **Use terminal for:** `/opsx-apply`, `pytest`, and file checks
- **Use Copilot Chat for:** Code generation, orchestration design, and refactor proposals

---

### Task C1.1 – Build Safe Execution Flow

**Owner:** Role C | **ETA:** 45–60 minutes

**What you're doing:** Making the orchestration flow clear and stable before advanced controls.

**Commands to run:**

```powershell
/opsx-apply
Get-Content openspec/changes/<change-id>/tasks.md
pytest -q --collect-only
```

**Confirm these files exist:**
- `src/agent_core.py`
- `src/main.py`

**In `src/agent_core.py`, ensure:**
- Clear step order
- Each step has defined input and output expectations
- One step failing does not corrupt data passed to next step

**Copilot prompt for this phase *(Role C)*:**

```text
You are acting as Role C (Reliability and Resilience Engineer).
I need a safe orchestration skeleton in src/agent_core.py.

Constraints:
1. Keep step order explicit and readable.
2. One step failure must not corrupt the next step input.
3. Keep input/output contracts explicit between steps.
4. Add minimal logging at step start/end/failure.
5. Keep code simple and testable.

Reference files:
- openspec/changes/<change-id>/design.md
- openspec/changes/<change-id>/tasks.md

Output:
1. Proposed class/method structure.
2. Exact code changes for src/agent_core.py.
3. Quick validation steps (pytest -q --collect-only and one happy-path test).
```

**If tests fail to collect, use this fix prompt *(Role C)*:**

```text
I ran pytest -q --collect-only and got errors.
Help me fix only import/syntax/collection issues first.
Do not implement resilience controls yet.
After fixes, show a short summary of what changed.
```

**Done checklist:**
- [ ] Flow order is obvious and documented
- [ ] No hidden side effects between steps
- [ ] Basic tests collect and run

**If tests fail:** Fix import/syntax errors first. Do NOT add retry/fallback yet. Ask Role B for current control flow if unclear.

---

### Task C2.1 – Implement Timeout + Retry

**Owner:** Role C | **ETA:** 25 minutes

**Command baseline (run these in order):**

```powershell
# 1) Baseline tests before changes
pytest -q

# 2) Implement timeout + retry, then run focused tests
pytest tests/test_resilience.py -v

# 3) Run full suite after control passes
pytest -q
```

**Copilot prompt for this phase *(Role C)*:**

```text
You are helping Role C implement timeout and retry safely.
Implement only timeout + retry first.

Requirements:
1. Timeout on risky tool calls.
2. Retry only transient errors, max 3 attempts.
3. Backoff: 1s then 2s.
4. Log attempt number and failure reason.
5. Keep output schema unchanged.

Return:
- Exact code edits.
- A minimal test list to verify timeout/retry.
- What NOT to change yet (fallback/idempotency).
```

**Suggested retry schedule:**
- Try 1: immediate
- Try 2: after 1 second
- Try 3: after 2 seconds

**Pass if:** Timeout and retry tests pass, output schema unchanged.

---

### Task C2.2 – Implement Fallback

**Owner:** Role C | **ETA:** 20 minutes

**Copilot prompt for this phase *(Role C)*:**

```text
Now implement fallback only.
If retries fail, return a safe schema-valid response.
Include fallback reason in rationale.
Do not change retry policy in this step.
Give exact code edits and one focused fallback test.
```

**Pass if:** Fallback test passes, output schema matches success schema.

---

### Task C2.3 – Implement Idempotency

**Owner:** Role C | **ETA:** 20 minutes

**Copilot prompt for this phase *(Role C)*:**

```text
Now implement idempotency only.
Identify side-effect paths and prevent duplicate side effects for repeated same request.
Use a simple idempotency key approach.
If any path cannot be safely idempotent, list it as residual risk text for docs/rapid-peer-review.md.
Provide exact code edits and one idempotency test.
```

**Pass if:** Idempotency test passes, all four controls are in place.

---

### Task C2.4 – Full Resilience Validation

**Owner:** Role C | **ETA:** 10 minutes

**Copilot prompt for this phase *(Role C)*:**

```text
Create/extend tests/test_resilience.py with these tests:
1) timeout -> fallback returns schema-valid response
2) transient failure -> retries then success
3) retry limit reached -> fallback activated
4) repeated same request -> no duplicate side effect
5) all failure paths preserve required response fields
Keep tests readable and short.
```

**Commands to run (in this order):**

```powershell
# 4) Coverage check before ending day
pytest --cov=src --cov-report=term-missing
```

**Pass if:** All resilience tests pass, coverage report generated.

---

## Phase 0 & 1 (Role D) – Test Strategy and Unit Tests *(Role D, Day 1–3)*

**Coach note *(Role D)*:** This planning phase should take about 25–35 minutes. A clear matrix now makes implementation and reporting much faster later.

### Task D0.1 – Build Test Matrix for Happy, Failure, and Guardrail Paths

**Owner:** Role D | **ETA:** 25 minutes

**What you're doing:** Creating a complete test strategy mapped to acceptance criteria and rubric evidence.

**In Copilot Chat:**

```text
/opsx-explore
```

**Expected result files:**
1. `docs/rubric-evidence-map.md`
2. `docs/ai-practice-log.md`

**Copilot prompt for this phase *(Role D)*:**

```
You are an expert Quality Assurance and Test Automation Engineer. Your task is to build a complete,
risk-driven test strategy that maps directly to acceptance criteria and rubric evidence.

ACCEPTANCE CRITERIA:
[Paste relevant sections from openspec/changes/<change-id>/tasks.md and proposal.md]

SYSTEM CONTRACTS:
[Paste schemas, guardrail expectations, and endpoint behavior from design.md]

RUBRIC TARGETS:
[Paste categories from docs/rubric-evidence-map.md if available]

Your task:
1. Build a test matrix for happy path, failure path, and guardrail path
2. Map each test objective to acceptance criteria and rubric categories
3. Identify highest-risk gaps and prioritize test order
4. Define test naming so each critical test reads like a rubric evidence claim

Generate:
- QA test matrix table (objective, type, owner, priority, evidence target)
- Top 5 risk areas and how tests will reduce each risk
- First-pass execution plan for Phase 1
- Test naming guidance that links major tests to evidence statements

Format: practical QA planning artifact with explicit traceability.
```

**Pass if:** Matrix includes at least 3 positive and 3 negative/failure cases per key behavior.

---

### Task D1.1 – Author and Run Unit and Integration Tests

**Owner:** Role D | **ETA:** 45 minutes

**What you're doing:** Writing deterministic tests that validate both contract correctness and failure behavior.

**Test categories:**
1. **Schema tests:** Valid and invalid inputs, response shape, error format
2. **Guardrail tests:** Fires on expected input, allows valid input
3. **Tool tests:** Succeeds, returns expected shape, fails gracefully
4. **Health tests:** `/health` returns 200, `/docs` loads without errors

**Commands to run:**

```powershell
pytest -q
pytest -q --tb=short
```

**Expected result files:**
1. `tests/test_decision_model.py`
2. `tests/test_guardrails.py`
3. `tests/test_tools.py`
4. `tests/test_health.py`

**Copilot prompt for this phase *(Role D)*:**

```
You are an expert Quality Assurance and Test Automation Engineer. Your task is to author deterministic
tests that validate both contract correctness and failure behavior.

TEST TARGET FILES:
[Paste src/models/decision.py, src/guardrails/pipeline.py, src/main.py, and tool integrations]

ACCEPTANCE CRITERIA:
[Paste relevant criteria from tasks.md]

CURRENT TEST STATUS:
[Paste output of pytest -q]

Your task:
1. Author unit and integration tests for schemas, guardrails, tools, and health endpoint behavior
2. Cover both valid and invalid inputs with explicit expected outcomes
3. Ensure tests are deterministic and avoid flaky dependency behavior
4. Name tests so they double as evidence statements

Generate:
- Test code additions/updates
- Short rationale for each new test group
- Execution summary with pass/fail outcomes

Format: test-first evidence style, with clear assertions and minimal ambiguity.
```

**Pass if:** All test categories have passing tests, >80% coverage on happy path and guardrail paths.  
**If result is wrong:** Isolate one failing test at a time and coordinate fix with Role B.

---

## Day 3 Summary Checkpoint

Before moving to Day 4, verify:

- [ ] Daily preflight passed
- [ ] Role B Phase 2: Guardrails integrated, error handling hardened
- [ ] Role C Phase 1: Safe orchestration flow implemented, tests collect
- [ ] Role C Phase 2: Timeout, retry, fallback, idempotency all implemented and tested
- [ ] Role D Phase 0: Test matrix created
- [ ] Role D Phase 1: Unit and integration tests written and passing
- [ ] `pytest -q` shows passing suite with no import errors

---

# 9. Day 4 – Evidence, Story Design & Release Prep

**Time budget:** 5–7 hours  
**Goals:** Package quality evidence, design demo narrative, validate CI truthfulness, and prepare release recommendation

---

## Run Daily Preflight First

```powershell
$changeId = Get-ChildItem openspec/changes -Directory | Sort-Object LastWriteTime -Descending | Select-Object -First 1 -ExpandProperty Name
Write-Host "Active change id: $changeId"
Get-Location
git branch --show-current
Test-Path .github/workflows/ci.yml
```

---

## Phase 2 (Role A) – Contract Enforcement During Build *(Role A, Days 2–3)*

**Coach note *(Role A)*:** Here you protect the architecture from drift. Plan for 45–60 minutes across apply and continue checks. If implementation diverges from design, pause the pipeline and correct it early.

### Task A2.1 – Confirm Apply Output Matches Approved Contracts

**Owner:** Role A | **ETA:** 30 minutes

**What you're doing:** Reviewing all implementation deltas to ensure they match approved schemas, tools, and guardrails.

**Review checklist:**
1. Schema changes match design.md contracts
2. Guardrail implementations follow guardrails/pipeline.py structure
3. Tool integrations have input/output contracts defined
4. Test file names match naming convention in design.md

**Pass if:** No contract violations found, implementation aligns with design intent  
**Fail if:** Deltas contradict design or introduce unapproved schema changes  
**If result is wrong:** Block progression, log mismatch in `docs/rapid-peer-review.md`, send correction request to Role B.

**Gate check:** Contracts match implementation and tests.

---

## Phase 3 (Role A) – Verification and Release Decision Support *(Role A, Days 4–5)*

**Coach note *(Role A)*:** This is your evidence quality gate and usually takes 35–45 minutes. Focus on proof: each requirement should map to code and test evidence, not assumptions.

### Task A3.1 – Verify Spec-to-Code Alignment

**Owner:** Role A | **ETA:** 20 minutes

**In Copilot Chat:**

```text
/opsx-verify
```

**Expected result files:**
1. `openspec/changes/<change-id>/verification.md`
2. `docs/rubric-evidence-map.md` (updated)
3. `docs/ai-practice-log.md` (updated)

**Pass if:** All tasks mapped to test evidence with no gaps  
**Fail if:** Tasks lack test coverage or evidence links are broken  
**If result is wrong:** Return to `/opsx-continue` for unresolved tasks, then rerun verify.

---

### Task A3.2 – Archive Finalized Change

**Owner:** Role A | **ETA:** 15 minutes

**In Copilot Chat:**

```text
/opsx-archive
```

**Expected result:**
1. `openspec/specs/` receives finalized proposal, design, tasks
2. `openspec/changes/<change-id>/` is moved to archive folder
3. `docs/ai-practice-log.md` records archive timestamp and evidence links

**Pass if:** Archive completes without errors, `openspec/specs/` updated.

**Gate check:** Human gate owner approves verify and archive completion.

---

## Phase 1 (Role E) – Endpoint and Operational Hardening *(Role E, Days 2–3)*

**Coach note *(Role E)*:** Expect 35–50 minutes for endpoint and safeguard verification. Treat contracts as non-negotiable.

### Task E1.1 – Validate Endpoint Contract Behavior and Operational Safeguards

**Owner:** Role E | **ETA:** 35 minutes

**Endpoint checklist:**
1. `GET /health` returns 200 with status "ok"
2. `GET /docs` loads OpenAPI schema without errors
3. `POST /inference` (or main endpoint) returns expected schema on happy path
4. `POST /inference` returns 400 or 422 on invalid input
5. Error responses follow consistent format (error type, message, status code)

**Commands to run:**

```powershell
pytest -q
uvicorn src.main:app --reload
```

**In a separate terminal:**

```powershell
curl -X GET http://localhost:8000/health
curl -X GET http://localhost:8000/docs
curl -X POST http://localhost:8000/inference -H "Content-Type: application/json" -d '{"valid":"payload"}'
curl -X POST http://localhost:8000/inference -H "Content-Type: application/json" -d '{"invalid":"payload"}'
```

**Copilot prompt for this phase *(Role E)*:**

```
You are an expert Platform Engineer validating API endpoint behavior against approved contracts
and operational safeguards.

API CONTRACTS:
[Paste expected status codes, response envelope schema, and guardrail rules]

CURRENT API IMPLEMENTATION:
[Paste relevant sections of src/main.py and guardrail integration points]

OBSERVED BEHAVIOR:
[Paste current test output and sample endpoint responses]

Your task:
1. Compare actual endpoint behavior to contract requirements
2. Identify mismatches in status codes, payload shape, and error handling
3. Propose and apply minimal-risk fixes
4. Provide proof that corrected behavior now matches contract

Generate:
- Endpoint validation report
- Fix list (issue, file, correction, evidence)
- Remaining operational concerns for release review

Format: explicit contract checks with reproducible evidence.
```

**Pass if:** All endpoints respond with expected status codes and schema shape.

---

## Phase 2 (Role E) – CI Truthfulness and Release Readiness *(Role E, Day 4)*

**Coach note *(Role E)*:** Reserve about 30–45 minutes. Your job is to prove CI tells the truth under both passing and failing conditions.

### Task E2.1 – Ensure CI Fails When Tests Fail and Passes When Tests Pass

**Owner:** Role E | **ETA:** 30 minutes

**CI Verification Plan:**
1. Confirm `.github/workflows/ci.yml` contains test execution step (e.g., `pytest -q`)
2. Run tests locally and confirm passing: `pytest -q`
3. Push commit to main and verify CI runs and passes
4. Intentionally break a test (change assertion to fail), commit, push
5. Verify CI detects failure and marks build as failing
6. Revert the test break, commit, push
7. Verify CI passes again

**CI Workflow template (if needed):**

```yaml
name: CI
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: '3.10'
      - run: pip install -r requirements.txt
      - run: pytest -q
```

**Copilot prompt for this phase *(Role E)*:**

```
You are an expert Site Reliability Engineer proving CI truthfulness for release decisions.

CURRENT CI WORKFLOW:
[Paste .github/workflows/ci.yml]

TEST BEHAVIOR EVIDENCE:
[Paste outputs for both passing and intentionally failing test runs]

Your task:
1. Confirm CI runs tests on push/PR
2. Verify CI stops on test failure
3. Confirm CI status accurately reflects test results
4. Document the truth test (break + revert cycle)

Generate:
- CI validation report
- Evidence that CI correctly fails on test failure
- Remaining CI/release risks

Format: explicit validation steps with reproducible evidence.
```

**Pass if:** CI fails when tests fail, passes when tests pass (proven by break-and-revert).

---

## Phase 2 (Role D) – Evidence and Quality Reporting *(Role D, Day 4)*

**Coach note *(Role D)*:** Plan 35–50 minutes to package objective proof. Every risk and recommendation should map to real output, not interpretation.

### Task D2.1 – Capture Quality Evidence and Draft Recommendation Package

**Owner:** Role D | **ETA:** 35 minutes

**What you're doing:** Documenting test results, risks, and your preliminary recommendation for release.

**Update these files:**

1. **`docs/rapid-peer-review.md`** – Add Role D findings:
   - Test summary (total tests, pass rate, coverage %)
   - Critical issues (bugs or gaps blocking release)
   - Known risks (mitigated or unmitigated)
   - Confidence level (High / Medium / Low)
   - Preliminary recommendation (Go / No-Go / Go-With-Conditions)

2. **`docs/go-no-go-checklist.md`** – Add Role D checklist:
   - All critical tests passed
   - All major failure scenarios covered
   - No critical security or data issues

3. **`docs/rubric-evidence-map.md`** – Update with test evidence links

**Validation:**

```powershell
pytest -q
uvicorn src.main:app --reload
```

**Copilot prompt for this phase *(Role D)*:**

```
You are an expert Quality Assurance and Test Automation Engineer preparing evidence for release governance.

TEST EXECUTION OUTPUT:
[Paste output from pytest -q and any coverage command]

TEST ARTIFACTS:
[Paste key test files and notable assertions]

GOVERNANCE DOCS:
[Paste current state of docs/rapid-peer-review.md]

Your task:
1. Summarize test execution results (pass rate, coverage, test count)
2. Identify critical issues (bugs, design mismatches, risk gaps)
3. Assess confidence level (High/Medium/Low) based on evidence
4. Propose preliminary go/no-go recommendation

Generate:
- Test summary with metrics
- Critical issue list with severity and owner
- Risk assessment with mitigations
- Confidence statement and preliminary recommendation

Format: executive-level clarity with supporting evidence references.
```

**Pass if:** Evidence package complete, each risk has severity/evidence/owner, recommendation stated.

---

## Phase 0 (Role F) – Story Framing *(Role F, Day 4)*

**Coach note *(Role F)*:** This setup phase should take around 20–30 minutes. You are building the narrative skeleton that everything else hangs on.

### Task F0.1 – Define Objective, Storyline, and Rubric Order for Presentation

**Owner:** Role F | **ETA:** 20 minutes

**What you're doing:** Building the narrative skeleton before creating slides.

**In Copilot Chat:**

```text
/opsx-explore
```

**Expected result files:**
1. `docs/demo-script.md`
2. `docs/rubric-evidence-map.md`

**Copilot prompt for this phase *(Role F)*:**

```
You are an expert Technical Product Storytelling Lead. Your task is to define a compelling 5-minute
capstone narrative that is evidence-backed and rubric-aligned.

INPUT EVIDENCE:
[Paste key proof points from docs/rubric-evidence-map.md and docs/demo-script.md]

AUDIENCE AND TIMEBOX:
[Describe evaluators and strict 5-minute timing constraints]

Your task:
1. Build the story arc in this order: problem -> approach -> proof -> outcome
2. Map each major claim to concrete evidence source(s)
3. Prioritize clarity for non-engineer evaluators while preserving technical credibility

Generate:
- Story outline with section timing
- Claim-to-evidence mapping table
- Top 3 narrative risks and mitigations

Format: concise presentation blueprint with verifiable anchors.
```

**Pass if:** Outline includes named sections covering at least 4 of 6 rubric categories.  
**Fail if:** Outline is missing major categories or lacks evidence anchors.

---

## Phase 4 (Role A) – Demo Design Support *(Role A, Day 5)*

**Coach note *(Role A)*:** Final architecture storytelling should take around 25–35 minutes. Keep it simple: decision made, tradeoff accepted, outcome proven.

### Task A4.1 – Finalize Architecture Narrative and Evidence Links

**Owner:** Role A | **ETA:** 25 minutes

**Copilot prompt for this phase *(Role A)*:**

```
Role A, finalize your architecture story for the 5-minute demo.

KEY DECISIONS MADE:
[List 3-4 major design decisions and their tradeoffs]

EVIDENCE SOURCES:
[Cite proposal.md, design.md, verification.md, test results]

Your task:
1. Write a 2-minute narrative covering problem -> design decision -> outcome
2. Highlight one key tradeoff accepted by the team
3. Provide evidence file references for each major claim

Output: concise, demo-ready architecture story with proof anchors.
```

**Success:** Role A narrative is ready for Role F to integrate into slides.

---

## Day 4 Summary Checkpoint

Before moving to Day 5, verify:

- [ ] Daily preflight passed
- [ ] Role A: verify and archive complete, gate owner approved
- [ ] Role E: API endpoints validated, CI truthfulness proven
- [ ] Role D: Evidence package documented, preliminary recommendation stated
- [ ] Role F: Story outline created, 4+ rubric categories covered with evidence

---

# 10. Day 5 – Final Demo, Rehearsal & Release

**Time budget:** 4–5 hours  
**Goals:** Finalize go/no-go, build and rehearse demo, prepare fallback, get final approvals

---

## Run Daily Preflight First

```powershell
$changeId = Get-ChildItem openspec/changes -Directory | Sort-Object LastWriteTime -Descending | Select-Object -First 1 -ExpandProperty Name
Write-Host "Active change id: $changeId"
Get-Location
git branch --show-current
Test-Path .github/workflows/ci.yml
```

---

## Phase 3 (Role B) – Release Readiness Support *(Role B, Day 4)*

**Coach note *(Role B)*:** Treat this as the stabilization pass, around 30–45 minutes. Close defects, capture evidence, and leave QA with a clean handoff.

### Task B3.1 – Resolve QA and CI Defects and Provide Implementation Evidence

**Owner:** Role B | **ETA:** 30 minutes

**For each defect from Role D:**
1. Reproduce failure locally with exact Role D command
2. Fix root cause (the implementation, not the test)
3. Verify fix passes Role D's test
4. Add comment in code explaining the fix

```powershell
pytest -q
```

**Copilot prompt for this phase *(Role B)*:**

```
You are Role B addressing QA defects and providing clean handoff evidence.

DEFECTS FROM ROLE D:
[Paste failing test output and Role D's issue list]

CURRENT IMPLEMENTATION:
[Paste relevant source files]

APPROVED CONTRACTS:
[Paste design.md schema and guardrail contracts]

Your task:
1. Root-cause each failing test
2. Propose minimal fix preserving schema contracts
3. Show pass evidence after each fix
4. Log what changed and why

Format: defect-by-defect fix log with before/after evidence.
```

**Pass if:** All critical defects closed and tests pass locally.

---

## Phase 3 (Role D) – Final Release Support *(Role D, Days 4–5)*

**Coach note *(Role D)*:** This final QA pass usually takes 20–30 minutes. Make the recommendation explicit and readable for non-engineering decision makers.

### Task D3.1 – Deliver Final Go/No-Go Recommendation

**Owner:** Role D | **ETA:** 20 minutes

**What you're doing:** Finalizing your release recommendation for the human gate owner.

**Final recommendation format:**

```markdown
## Final Go/No-Go Recommendation

**Decision:** GO / NO-GO / GO-WITH-CONDITIONS

**Rationale:** [2-3 sentences summarizing key evidence]

**Evidence Sources:**
- Test Results: [Link or paste test output]
- Critical Issues: [Link to issue list, or "None identified"]
- Risk Assessment: [Link to rapid-peer-review.md]

**If NO-GO:** What must be fixed?
[List blocking issues with owner and fix criteria]

**If GO-WITH-CONDITIONS:** What conditions must be met?
[List conditions, e.g., "go if timeout test passes on CI"]

**Confidence Level:** [High / Medium / Low]

**Signed by:** [Role D Name/Team]
```

**Pass if:** Recommendation is explicit, readable, and backed by objective evidence.

---

## Phase 3 (Role E) – Demo Environment Support *(Role E, Day 5)*

**Coach note *(Role E)*:** Plan 20–35 minutes to prepare demo reliability. A good fallback plan is not optional; it is part of delivery quality.

### Task E3.1 – Prepare Reliable Demo Runtime Path and Fallback Startup Guidance

**Owner:** Role E | **ETA:** 20 minutes

**Demo startup checklist:**
- [ ] Application starts in <10 seconds from cold state
- [ ] /health endpoint responds within 2 seconds
- [ ] /docs loads and is readable
- [ ] Main inference endpoint responds with expected output in <5 seconds
- [ ] Error cases return helpful, schema-compliant error messages

**Demo startup script (save to `docs/demo-startup.md`):**

```powershell
# Activate environment
.\.venv\Scripts\Activate.ps1

# Start app
Write-Host "Starting FastAPI app..."
uvicorn src.main:app --reload --port 8000

# In separate terminal, test readiness
curl -X GET http://localhost:8000/health
```

**Fallback plan (if app fails to start during demo):**
1. Have a pre-recorded demo output ready (screenshot or short video)
2. Have curl commands pre-staged to test endpoints from terminal
3. Have documentation showing expected inputs and outputs

**Copilot prompt for this phase *(Role E)*:**

```
You are an expert SRE preparing demo environment reliability and fallback procedures.

DEMO STARTUP SEQUENCE:
[Paste startup commands and expected outputs]

KNOWN RISKS:
[Paste any startup issues seen during development]

Your task:
1. Confirm demo startup is deterministic and <10 seconds
2. Write fallback instructions for top 3 failure scenarios
3. Identify last-minute environment risks

Generate:
- Demo readiness report
- Fallback procedure card (one page, any presenter can execute)
- Final environment risk list

Format: operational, simple enough for any presenter to follow under pressure.
```

**Pass if:** Demo startup tested, fallback plan documented, any presenter can run it.

---

## Phase 1 (Role F) – Build Presentation Package *(Role F, Day 5)*

**Coach note *(Role F)*:** Expect 40–60 minutes for slide and script assembly. Keep one core message per slide and attach proof for each claim.

### Task F1.1 – Create 5–7 Slide Sequence and Map Each Claim to Evidence

**Owner:** Role F | **ETA:** 40 minutes

**In Copilot Chat:**

```text
/opsx-continue
```

**Expected result files:**
1. `docs/demo-script.md` (updated)
2. `docs/rubric-evidence-map.md` (updated)
3. `docs/ai-practice-log.md` (updated)

**Copilot prompt for this phase *(Role F)*:**

```
You are an expert Demo Presentation Architect. Your task is to convert technical delivery into a
reviewer-ready slide narrative.

STORY OUTLINE:
[Paste Phase 0 narrative output from docs/demo-script.md]

TECHNICAL EVIDENCE SOURCES:
[Paste key file/test references from Roles A-E]

TEAM HANDOFF ORDER:
[Describe presenter sequence and who covers which section]

Your task:
1. Design a 5-7 slide deck with one core message per slide
2. Attach explicit proof references to each major slide claim
3. Write speaker transitions for smooth role handoffs
4. Keep language accessible for mixed technical/non-technical audience

Generate:
- Slide-by-slide content plan
- Speaker notes with transitions
- Evidence callouts per slide

Format: delivery-ready and aligned to 5-minute time constraint.
```

**Validation:** Every major claim has at least one file reference.  
**Pass if:** Slide deck and speaker notes complete, every claim has a proof reference.

---

## Phase 2 (Role F) – Rehearsal and Timing *(Role F, Day 5)*

**Coach note *(Role F)*:** Reserve 30–45 minutes for timed rehearsal. Tight timing and confident transitions are the difference between good and excellent delivery.

### Task F2.1 – Run Timed Rehearsal and Finalize Transitions Plus Q&A

**Owner:** Role F | **ETA:** 30 minutes

**Rehearsal checklist:**
- [ ] Full team runs through presentation reading speaker notes aloud
- [ ] Each role's section is timed (goal: stay under 5 minutes total)
- [ ] Transitions between roles are smooth and natural
- [ ] Live demo tested, fallback path clear
- [ ] Q&A likely questions anticipated and answers prepared

**Likely evaluator questions:**
- "Why did you make this architectural decision?"
- "How do you handle failure case X?"
- "What would you do differently next time?"
- "How does this align with the rubric categories?"

**Validation:**

```powershell
pytest -q
uvicorn src.main:app --reload
```

**Copilot prompt for this phase *(Role F)*:**

```
You are an expert Demo Coach hardening delivery timing, response confidence, and failure recovery.

CURRENT SCRIPT:
[Paste docs/demo-script.md draft]

LIVE DEMO PATH:
[Paste commands and expected outputs for runtime demo]

KNOWN WEAK AREAS:
[Paste sections that run long, lack evidence, or have risky transitions]

Your task:
1. Tighten script timing to 3-5 minutes total
2. Generate likely evaluator Q&A with strong evidence-based answers
3. Produce fallback transitions for demo interruptions or runtime failure
4. Preserve confidence and narrative continuity under time pressure

Generate:
- Revised timed script
- Q&A prep sheet (question, answer, evidence anchor)
- Fallback transition lines for top 3 disruption scenarios

Format: speaker-friendly, realistic, and rehearsal-ready.
```

**Pass if:** Full run completes in <5 minutes, all speakers ready, Q&A answers prepared.

---

## Phase 3 (Role F) – Final Package Handoff *(Role F, Day 5)*

**Coach note *(Role F)*:** Plan 20–30 minutes for final lock. Make sure any presenter can run the sequence even under demo-day pressure.

### Task F3.1 – Deliver Final Script, Speaking Order, and Contingency Plan

**Owner:** Role F | **ETA:** 20 minutes

**In Copilot Chat:**

```text
/opsx-verify
```

**Expected result files:**
1. `docs/demo-script.md` (finalized)
2. `docs/rubric-evidence-map.md` (finalized)
3. `docs/go-no-go-checklist.md` (finalized)

**Final package contents:**
1. **Slide deck** (PDF or online link) with speaker notes on each slide
2. **Speaker order and timing:** Who speaks when and for how long
3. **Live demo script:** Exact curl commands or UI interactions
4. **Fallback plan:** What to show if demo fails
5. **Q&A talking points:** Likely questions and prepared answers

**Copilot prompt for this phase *(Role F)*:**

```
You are an expert Capstone Delivery Manager finalizing a complete run-of-show package.

FINAL SCRIPT AND SLIDE PLAN:
[Paste finalized docs/demo-script.md and slide sequence]

EVIDENCE AND GATE STATUS:
[Paste final rubric-evidence-map and go/no-go status]

SPEAKER AVAILABILITY:
[Describe which team members are available and backup presenters]

Your task:
1. Finalize speaking order and section ownership
2. Confirm evidence alignment for every key claim
3. Define contingency actions for speaker or runtime disruptions
4. Produce a single handoff-ready presentation package

Generate:
- Final run-of-show document
- Speaker-by-speaker guide with timing
- Contingency decision tree for top 3 failure scenarios
- Final sign-off checklist

Format: any-presenter-executable under demo-day pressure.
```

**Pass if:** Final package complete, all speakers rehearsed, demo and fallback tested.

---

## Day 5 Final Gate Checks

### Gate 1 – Role D Release Recommendation

**Gate owner:** Human gate owner  
**Input:** Final go/no-go recommendation with evidence from Role D  
**Decision:** Human gate owner approves or requests additional work

> **Do NOT proceed to Gate 2 until Gate 1 is approved.**

---

### Gate 2 – Final Demo Sign-Off

**Gate owner:** Role F + Human gate owner  
**Input:** Rehearsed demo, final script, contingency plan  
**Decision:** Demo and fallback validated and approved

> **Do NOT proceed to Gate 3 until Gate 2 is approved.**

---

### Gate 3 – Final Release Approval

**Gate owner:** Human gate owner  
**Input:** Role D recommendation + Role F demo sign-off + all role completion checklists  
**Decision:** Final release approved, team ready to present

---

## Day 5 Summary Checkpoint

Before presentation day, verify:

- [ ] Daily preflight passed
- [ ] Role B Phase 3: All QA defects resolved
- [ ] Role D Phase 3: Final go/no-go recommendation delivered
- [ ] Role E Phase 3: Demo environment tested, fallback documented
- [ ] Role F Phase 1-3: Slides built, rehearsed, finalized
- [ ] Gate 1 passed: Human gate owner approved Role D recommendation
- [ ] Gate 2 passed: Demo and fallback validated
- [ ] Gate 3 passed: Final release approval received

---

# 11. Role Completion Checklists

## Role A – Completion Checklist

- [ ] Scope and non-goals approved by human gate owner
- [ ] Proposal, design, and tasks approved before /opsx-apply
- [ ] All task acceptance criteria are measurable ("done when" is testable)
- [ ] Schemas and guardrails match implementation and tests
- [ ] No contract violations in /opsx-apply output
- [ ] Spec lifecycle archived (/opsx-archive complete)
- [ ] Demo architecture narrative finalized for Role F

## Role B – Completion Checklist

- [ ] Environment ready (venv, dependencies, tests collect)
- [ ] /opsx-apply complete: all tasks implemented
- [ ] Tests passing locally
- [ ] Guardrails integrated
- [ ] Error handling hardened
- [ ] QA defects resolved
- [ ] Known risks documented for go/no-go

## Role C – Completion Checklist

- [ ] Failure policy written for at least 4 scenarios
- [ ] Role A reviewed and approved failure policy
- [ ] Safe orchestration flow implemented
- [ ] Timeout controls in place with tests
- [ ] Retry controls in place with tests
- [ ] Fallback controls in place with tests
- [ ] Idempotency controls in place with tests
- [ ] Evidence documented in docs/rapid-peer-review.md
- [ ] Residual risks clearly stated

## Role D – Completion Checklist

- [ ] Test matrix created for happy, failure, and guardrail paths
- [ ] Unit and integration tests written and passing
- [ ] Coverage >80% on happy path and guardrail paths
- [ ] Evidence package documented (test summary, risks, confidence level)
- [ ] Preliminary recommendation drafted
- [ ] Final go/no-go recommendation delivered
- [ ] RAPID and go/no-go docs complete
- [ ] Rubric evidence map current

## Role E – Completion Checklist

- [ ] App starts cleanly in <10 seconds
- [ ] Tests collect without import errors
- [ ] CI workflow exists and references pytest
- [ ] API endpoints validated (health, docs, inference)
- [ ] CI truthfulness proven (break-and-revert cycle)
- [ ] Release and runtime risks documented
- [ ] Demo environment path tested
- [ ] Fallback plan documented

## Role F – Completion Checklist

- [ ] Story outline created (4+ rubric categories covered)
- [ ] Evidence mapping complete
- [ ] Slide deck and speaker notes complete
- [ ] Every major claim has evidence anchor
- [ ] Team rehearsed (full run in <5 minutes)
- [ ] Demo and fallback paths tested
- [ ] Q&A answers prepared
- [ ] Final sign-off received

---

# 12. Success Tips by Role

## Role A – Success Tips

1. **Lock controls early** – Don't start proposing before guardrails are clear
2. **Write scenario, not implementation** – "Accept user query and return agent decision" not "implement LLM call with retry"
3. **Make tasks specific and testable** – "Create `src/models/decision.py` with Decision class" not "model the decision space"
4. **Reference files, not concepts** – "Add timeout decorator to `src/agent_core.py`" not "add resilience"
5. **Treat specification as source-of-truth** – If implementation deviates, the spec was wrong, not the code
6. **Use Copilot to generate proposal structure** – The pattern (problem → design → tasks) is standard; let Copilot generate it
7. **Archive early, archive often** – Finalize specs so teams can work in parallel without spec churn

## Role B – Success Tips

1. **Follow tasks in order** – Don't skip ahead or reorder tasks from tasks.md
2. **Make incremental changes** – Apply one task, test, commit, move to next
3. **Don't change contracts** – If schema needs adjustment, ask Role A first
4. **Test locally before handing off** – Make sure pytest passes before saying "done"
5. **Document deviations** – If you deviate from tasks.md, document why and ask Role A
6. **Use Copilot for boilerplate** – FastAPI routes, pydantic models, standard patterns – let Copilot generate them
7. **Log decisions** – Add comments at non-obvious code points so others can understand your reasoning

## Role C – Success Tips

1. **Start with failure policy, not code** – Write how each failure should behave before implementing
2. **Test failures, not just happy paths** – The most important tests are the ones that fail on purpose
3. **Keep controls independent** – One control failing should not break another
4. **Log at every decision point** – "Retrying", "using fallback", "request is idempotent" – make the control visible
5. **Don't add features during hardening** – Focus only on making failures safe
6. **Document residual risk clearly** – If something is still risky, say it explicitly

## Role D – Success Tips

1. **Test failures, not just happy paths** – The most important tests are the ones that fail on purpose
2. **Make tests self-documenting** – Test name + assertion comments = clear evidence of what was checked
3. **Mock external dependencies** – Don't call real APIs; mock them and test behavior in isolation
4. **Cover error paths** – Every error code should have at least one test that triggers it
5. **Test contracts, not implementation** – Assert on output schemas and behavior, not internal logic
6. **One assertion per test (ideally)** – If a test checks multiple things, split it into multiple tests
7. **Use Copilot to generate test boilerplate** – Standard pytest patterns, fixtures, mocks – let Copilot generate them
8. **Escalate quality gaps early** – If tests fail due to design issues, loop Role A and Role B in immediately

## Role E – Success Tips

1. **Establish baseline early** – Get a passing test run and working CI before iterating on features
2. **CI is the source of truth** – If it passes in CI but fails locally, your environment is wrong, not the code
3. **Test CI with breakage** – Intentionally break a test and verify CI catches it; this proves CI is truthful
4. **Health checks are your friend** – A /health endpoint is the first sign the app is working
5. **Logs tell the story** – Make sure logs are readable; they're your first debugging tool when things fail
6. **Demo environment ≠ dev environment** – Demo should be as close to production as possible
7. **Use Copilot for workflow boilerplate** – GitHub Actions workflows, health endpoints, OpenAPI docs – let Copilot generate them
8. **Fallback plans are not optional** – Demo always needs a backup (recorded output, static response, etc.)

## Role F – Success Tips

1. **Start with evidence, then craft narrative around it** – Don't fabricate claims
2. **Keep one central message per slide** – Don't crowd ideas
3. **Avoid architecture depth that does not affect rubric scoring** – Keep the story focused
4. **Time every section; overrun is a scoring risk** – Practice staying within the 5-minute limit
5. **Build a fallback path before final rehearsal** – Demo failures happen; be ready
6. **Use file-linked proof language** – "As shown in docs/..." – make evidence explicit
7. **Ask role owners to validate claims before final lock** – Don't misrepresent the work
8. **End with outcome and decision-readiness, not implementation detail** – Focus evaluator on the right question

---

# 13. Appendix – Commands, Definitions & Quick Reference

## OpenSpec Commands

| Command | Phase | Primary Owner | Purpose |
|---------|-------|---------------|---------|
| `/opsx-explore` | 0 | Role A | Inspect current behavior, identify gaps |
| `/opsx-propose` | 1 | Role A | Generate proposal.md, design.md, tasks.md |
| `/opsx-apply` | 2 | Role B | Execute approved tasks into source files |
| `/opsx-continue` | 2 | Role B | Resume apply after interruption |
| `/opsx-verify` | 3 | Role A | Validate implementation against proposal |
| `/opsx-archive` | 3 | Role A | Archive finalized change, update openspec/specs |

## Environment Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
uv sync
```

## Test Commands

```powershell
pytest -q                                  # Run all tests
pytest -q --collect-only                   # Collect without running
pytest -k test_name                        # Run specific test
pytest tests/test_resilience.py -v         # Run specific file verbose
pytest --cov=src --cov-report=term-missing # Coverage report
```

## Runtime Commands

```powershell
uvicorn src.main:app --reload
curl -X GET http://localhost:8000/health
curl -X GET http://localhost:8000/docs
curl -X POST http://localhost:8000/inference -H "Content-Type: application/json" -d '{"input":"value"}'
```

## Git Commands

```powershell
git branch --show-current
git checkout main
git commit -am "message"
git push origin main
```

## Resilience Definitions

| Term | Definition |
|------|-----------|
| **Timeout** | Max wait time before declaring failure (e.g., 5 seconds) |
| **Retry** | Attempt operation multiple times with delay (e.g., 3 tries: 0s, 1s, 2s) |
| **Fallback** | Safe backup behavior when primary path fails |
| **Idempotency** | Same request repeated = same effect, no duplicate side effects |
| **Residual Risk** | Risk remaining after all mitigations are in place |

## Rubric Categories

| # | Category | Primary Owner |
|---|----------|---------------|
| 1 | Agent Functionality and Correctness | Role B |
| 2 | Spec-Driven Design Quality | Role A |
| 3 | Engineering Quality | Roles B, D, E |
| 4 | RAPID Controls Execution | Role C |
| 5 | AI-Assisted Development Practice | All roles |
| 6 | Demonstration and Communication | Role F |

## Project File Structure (Expected by Day 5)

```
project-root/
├── src/
│   ├── agent_core.py         # orchestration + resilience
│   ├── main.py               # FastAPI app
│   ├── deps.py
│   ├── models/
│   │   ├── decision.py
│   │   └── tooling.py
│   ├── guardrails/
│   │   └── pipeline.py
│   └── api/
├── tests/
│   ├── test_decision_model.py
│   ├── test_guardrails.py
│   ├── test_tools.py
│   ├── test_health.py
│   └── test_resilience.py
├── docs/
│   ├── demo-script.md
│   ├── demo-startup.md
│   ├── rubric-evidence-map.md
│   ├── rapid-peer-review.md
│   ├── go-no-go-checklist.md
│   └── ai-practice-log.md
├── openspec/
│   ├── config.yaml
│   ├── specs/
│   └── changes/
│       └── <change-id>/
│           ├── proposal.md
│           ├── design.md
│           └── tasks.md
├── .github/
│   ├── copilot-instructions.md
│   ├── instructions/
│   │   ├── api.instructions.md
│   │   └── testing.instructions.md
│   └── workflows/
│       └── ci.yml
├── AGENTS.md
├── README.md
├── requirements.txt
└── pytest.ini
```

---

**This playbook is sequential. Follow it in order. Do not skip phases. Every gate must be approved before proceeding. Document everything – your work becomes evidence for the rubric.**

**Good luck. Build something great.**

---

*End of Master Playbook – consolidates Capstone_Playbook.md, roleA.md, roleB.md, roleC.md, roleD.md, roleE.md, roleF.md*
