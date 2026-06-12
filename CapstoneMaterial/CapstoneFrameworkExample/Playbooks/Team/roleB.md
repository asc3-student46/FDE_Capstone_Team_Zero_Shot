# Role B Runbook - Agent Developer

## Objective
Build the agent implementation that satisfies approved design contracts and passes quality gates.

Role B welcome note:
Hello Role B. You are the builder who turns approved intent into working behavior. Move with discipline, validate often, and treat each successful test run as proof that the team is on track.

## Rubric ownership
- Primary: Category 1 Agent Functionality and Correctness
- Supporting: Category 3 Engineering Quality

## Inputs you need
1. Approved specs from openspec/changes and openspec/specs.
2. Schema and guardrail contracts from Role A.
3. Test expectations from Role D.

## Outputs you must deliver
1. Working end-to-end agent flow.
2. Stable tool integrations with predictable response shape.
3. Runtime dependency wiring and safe execution behavior.

## Shared preflight (run once per work session)
1. Resolve active change id used in paths like openspec/changes/<change-id>/.
2. Confirm implementation is on the intended branch and not from stale artifacts.
3. Capture before/after phase notes in docs/ai-practice-log.md.

Command purpose: Run this command to complete the required step for this phase and generate verifiable evidence before moving forward.
Run this command now:
```powershell
$changeId = Get-ChildItem openspec/changes -Directory | Sort-Object LastWriteTime -Descending | Select-Object -First 1 -ExpandProperty Name
Write-Host "Active change id: $changeId"
git branch --show-current
```

Expected result files:
1. openspec/changes/<change-id>/tasks.md (resolved from $changeId)
2. docs/ai-practice-log.md

Validate immediately: confirm $changeId is not empty and tasks.md exists under that folder.
If result is wrong: ask Role A for approved change id before running /opsx-apply.

## Phase-by-phase execution

How to use this runbook:
1. Read the phase coach note first.
2. Execute commands in order.
3. Validate outcomes before moving forward.
4. Log decisions and blockers so downstream roles are never guessing.

### Phase 0 - Environment readiness (Day 1)

Coach note:
This setup phase should take around 20-30 minutes. A clean environment here saves hours of debugging later.

- [ ] Prepare local environment and dependencies.
  Status: Not Started | Owner: ENG | ETA: 20m | Notes: baseline setup before code changes.
  Why now: this removes environment noise so Role C resilience checks and Role D test evidence reflect real implementation behavior instead of setup drift.
  Command purpose: Run this command to complete the required step for this phase and generate verifiable evidence before moving forward.
  Run this command now:
  ```powershell
  python -m venv .venv
  .\.venv\Scripts\Activate.ps1
  python -m pip install --upgrade pip
  pip install -r requirements.txt
  ```
  Expected result files:
  1. .venv/
  2. Installed packages from requirements.txt
  Validate immediately:
  ```powershell
  pytest -q
  ```
  Pass if: test collection runs without import or dependency errors.
  Fail if: module-not-found, interpreter mismatch, or environment activation errors appear.
  If result is wrong: resolve dependency errors first, then rerun pytest.

  Prompt purpose: This prompt turns the current phase objective into concrete output with file-aware guidance. We use it here to reduce ambiguity, keep work aligned to specs and rubric expectations, and produce evidence-ready artifacts before handoff.

  Copilot prompt for this phase:
  ```
  You are an expert AI Agent Implementation Engineer responsible for making this repository runnable,
  repeatable, and ready for implementation work. Here is your context:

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

### Phase 1 - Build implementation from approved proposal (Day 2)

Coach note:
This is your core delivery window, usually 60-90 minutes depending on task depth. Implement in small increments and test each milestone.

- [ ] Execute approved spec tasks into source files.
  Status: Not Started | Owner: ENG | ETA: 45m | Notes: implementation must map to tasks.md order.
  Why now: this is the main build step after proposal approval.
  Command purpose: Run this command to complete the required step for this phase and generate verifiable evidence before moving forward.
  Run this command now:
  ```text
  /opsx-apply
  ```
  Expected result files:
  1. src/agent_core.py
  2. src/main.py
  3. src/models/decision.py
  4. src/models/tooling.py
  5. src/deps.py
  Validate immediately:
  ```powershell
  pytest -q
  uvicorn src.main:app --reload
  ```
  If result is wrong: stop and compare code deltas to openspec/changes/<change-id>/tasks.md.

- [ ] Resume interrupted implementation without losing completed work.
  Status: Not Started | Owner: ENG | ETA: 15m | Notes: use only when apply ended early.
  Why now: /opsx-continue completes pending tasks safely.
  Command purpose: Run this command to complete the required step for this phase and generate verifiable evidence before moving forward.
  Run this command now:
  ```text
  /opsx-continue
  ```
  Expected result files:
  1. Any unfinished files listed in tasks.md
  Validate immediately: confirm only pending tasks were touched.
  If result is wrong: split unresolved tasks into smaller steps and rerun continue.

  Prompt purpose: This prompt turns the current phase objective into concrete output with file-aware guidance. We use it here to reduce ambiguity, keep work aligned to specs and rubric expectations, and produce evidence-ready artifacts before handoff.

  Copilot prompt for this phase:
  ```
  You are an expert AI Agent Implementation Engineer. Your task is to implement approved scope exactly
  as defined by specification artifacts. Here is your context:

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

### Phase 2 - Feature hardening (Day 3)

Coach note:
Plan about 45-60 minutes for hardening. Your goal is reliability and schema consistency under both normal and error paths.

- [ ] Integrate guardrails and harden error-handling paths.
  Status: Not Started | Owner: ENG | ETA: 35m | Notes: output shape must remain deterministic.
  Why now: hardening happens after baseline implementation is functional.
  Command purpose: Run this command to complete the required step for this phase and generate verifiable evidence before moving forward.
  Run this command now:
  ```powershell
  pytest -q
  uvicorn src.main:app --reload
  ```
  Expected result files:
  1. src/guardrails/pipeline.py
  2. src/main.py
  3. src/agent_core.py
  Validate immediately: check /health and /docs and verify response shape from query endpoint.
  If result is wrong: correct contract mismatch before new feature additions.

  Prompt purpose: This prompt turns the current phase objective into concrete output with file-aware guidance. We use it here to reduce ambiguity, keep work aligned to specs and rubric expectations, and produce evidence-ready artifacts before handoff.

  Copilot prompt for this phase:
  ```
  You are an expert AI Agent Implementation Engineer focused on runtime hardening and contract-safe behavior.
  Here is your context:

  APPROVED CONTRACTS:
  [Paste schema and guardrail requirements from design.md/tasks.md]

  CURRENT IMPLEMENTATION:
  [Paste src/guardrails/pipeline.py, src/main.py, and src/agent_core.py]

  CURRENT FAILURES OR RISKS:
  [Paste pytest output, endpoint errors, or known reliability gaps]

  Your task:
  1. Harden error handling so outputs remain deterministic under failures
  2. Ensure guardrails trigger consistently and safely
  3. Preserve output schema for both success and failure paths
  4. Add or update tests for hardened behavior

  Generate:
  - Targeted code updates
  - A short hardening changelog
  - Validation evidence (tests run and results)

  Format: concrete fixes only, no speculative redesign.
  ```

### Phase 3 - Release readiness support (Day 4)

Coach note:
Treat this as the stabilization pass, around 30-45 minutes. Close defects, capture evidence, and leave QA with a clean handoff.

- [ ] Resolve QA and CI defects and provide implementation evidence.
  Status: Not Started | Owner: ENG | ETA: 30m | Notes: prioritize failing tests and critical defects first.
  Why now: release package depends on stable test and CI state.
  Command purpose: Run this command to complete the required step for this phase and generate verifiable evidence before moving forward.
  Run this command now:
  ```powershell
  pytest -q
  ```
  Expected result files:
  1. tests/* (as needed)
  2. docs/rapid-peer-review.md
  3. docs/go-no-go-checklist.md
  Validate immediately: no failing tests and evidence note added for each fixed defect.
  If result is wrong: escalate blocker to Role A and Role E with failing case details.

  Prompt purpose: This prompt turns the current phase objective into concrete output with file-aware guidance. We use it here to reduce ambiguity, keep work aligned to specs and rubric expectations, and produce evidence-ready artifacts before handoff.

  Copilot prompt for this phase:
  ```
  You are an expert AI Agent Implementation Engineer preparing a release candidate for QA and go/no-go review.
  Here is your context:

  CURRENT TEST FAILURES OR DEFECTS:
  [Paste pytest -q output and any CI failures]

  RELEVANT IMPLEMENTATION FILES:
  [Paste the sections of source files connected to each failure]

  RELEASE EVIDENCE TARGETS:
  [Paste required sections from docs/rapid-peer-review.md and docs/go-no-go-checklist.md]

  Your task:
  1. Resolve failing tests and critical defects with lowest-risk changes
  2. Document root cause for each fix
  3. Provide validation evidence per fix (test name/result)
  4. Call out residual risks not fully resolved

  Generate:
  - Defect resolution summary table (defect, root cause, file fix, evidence)
  - Updated notes suitable for QA release review
  - Explicit "ready/not ready" recommendation from implementation perspective

  Format: concise, evidence-backed, and decision-ready.
  ```

---

## SUCCESS TIPS FOR ROLE B

1. **Follow tasks in order**: Don't skip ahead or reorder tasks from tasks.md
2. **Make incremental changes**: Apply one task, test, commit, move to next
3. **Don't change contracts**: If schema needs adjustment, ask Role A first
4. **Test locally before handing off**: Make sure pytest passes before saying "done"
5. **Document deviations**: If you deviate from tasks.md, document why and ask Role A
6. **Use Copilot for boilerplate**: FastAPI routes, pydantic models, standard patterns—let Copilot generate them
7. **Log decisions**: Add comments at non-obvious code points so others can understand your reasoning

## Handoffs

Handoff from Role A:
1. Approved schema and prompt contracts.

Handoff to Role C:
1. Implemented agent functions ready for orchestration and resilience wrapping.

Handoff to Role D:
1. Candidate build with known risks list.

Handoff to Role E:
1. API behavior expectations and runtime assumptions.

## Completion checklist

1. End-to-end scenario works.
2. Output structure is consistent and validated.
3. Guardrail path is integrated.
4. Tests pass locally.
5. Known risks documented for go/no-go.

