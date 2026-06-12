# Role E Runbook - API and Deployment Engineer

## Objective
Deliver reliable API behavior, execution observability, and CI readiness for capstone demonstration and evaluation.

Role E welcome note:
Hello Role E. You own runtime truth and deployment confidence. Your checks make sure the team’s work actually runs the same way in front of reviewers as it does in development.

## Rubric ownership
- Primary: Category 3 Engineering Quality
- Supporting: Category 1 Agent Functionality and Correctness
- Supporting: Category 4 RAPID Controls Execution

## Inputs you need
1. Agent behavior contract from Roles A, B, C.
2. Test requirements from Role D.
3. Release gates from human gate owner.

## Outputs you must deliver
1. Stable FastAPI runtime with clear endpoint behavior.
2. CI workflow that truthfully passes and fails with tests.
3. Deployment and demo runtime readiness evidence.

## Shared preflight (run once per work session)
1. Resolve active change id used in paths like openspec/changes/<change-id>/.
2. Confirm runtime command path and CI file target are the ones used by the team.
3. Capture CI and runtime evidence in docs/ai-practice-log.md.

Command purpose: Run this command to complete the required step for this phase and generate verifiable evidence before moving forward.
Run this command now:
```powershell
$changeId = Get-ChildItem openspec/changes -Directory | Sort-Object LastWriteTime -Descending | Select-Object -First 1 -ExpandProperty Name
Write-Host "Active change id: $changeId"
Test-Path .github/workflows/ci.yml
```

Expected result files:
1. openspec/changes/<change-id>/ (resolved from $changeId)
2. .github/workflows/ci.yml
3. docs/ai-practice-log.md

Validate immediately: CI workflow exists and references test execution for this branch.
If result is wrong: create/fix workflow before running release-readiness checks.

## Phase-by-phase execution

How to use this runbook:
1. Read the phase coach note first.
2. Run operational checks exactly in sequence.
3. Validate runtime plus CI behavior before signoff.
4. Document evidence for each pass/fail decision.

### Phase 0 - Runtime and CI baseline (Day 1)

Coach note:
This baseline phase should take around 30-45 minutes. Stable startup and truthful CI are prerequisites for every other role’s confidence.

- [ ] Validate environment, startup path, and CI baseline behavior.
  Status: Not Started | Owner: OPS | ETA: 30m | Notes: perform before feature hardening.
  Why now: Role D and gate reviewers depend on truthful CI and repeatable startup logs, so this baseline must be locked before endpoint validation.
  Command purpose: Run this command to complete the required step for this phase and generate verifiable evidence before moving forward.
  Run this command now:
  ```powershell
  python -m venv .venv
  .\.venv\Scripts\Activate.ps1
  python -m pip install --upgrade pip
  pip install -r requirements.txt
  pytest -q
  uvicorn src.main:app --reload
  ```
  Expected result files:
  1. src/main.py (validated startup path)
  2. .github/workflows/ci.yml (present and parseable)
  3. docs/go-no-go-checklist.md (baseline note)
  Validate immediately: app starts, tests execute, and CI workflow file references test command.
  Pass if: uvicorn prints "Uvicorn running on", pytest -q shows 0 import errors, and .github/workflows/ci.yml contains "pytest".
  Fail if: app crashes on startup, pytest has import errors, or CI workflow is missing pytest reference.
  If result is wrong: fix startup or workflow syntax before moving to endpoint checks.

  Prompt purpose: This prompt turns the current phase objective into concrete output with file-aware guidance. We use it here to reduce ambiguity, keep work aligned to specs and rubric expectations, and produce evidence-ready artifacts before handoff.

  Copilot prompt for this phase:
  ```
  You are an expert Platform Engineer and Site Reliability Engineer. Your task is to establish a
  reproducible runtime and CI baseline that the team can trust. Here is your context:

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

### Phase 1 - Endpoint and operational hardening (Day 2-3)

Coach note:
Expect 35-50 minutes for endpoint and safeguard verification. Treat contracts as non-negotiable and verify with explicit checks.

- [ ] Validate endpoint contract behavior and operational safeguards.
  Status: Not Started | Owner: OPS | ETA: 35m | Notes: include auth and rate-limit behavior if enabled.
  Why now: this is where implementation truth is confirmed before Role D final evidence capture and before any Go/No-Go recommendation is credible.
  Command purpose: Run this command to complete the required step for this phase and generate verifiable evidence before moving forward.
  Run this command now:
  ```powershell
  pytest -q
  uvicorn src.main:app --reload
  ```
  Expected result files:
  1. src/main.py
  2. docs/go-no-go-checklist.md
  Validate immediately: /health and /docs load and endpoint responses follow agreed envelope.
  If result is wrong: coordinate contract correction with ENG and QA before CI hardening.

  Prompt purpose: This prompt turns the current phase objective into concrete output with file-aware guidance. We use it here to reduce ambiguity, keep work aligned to specs and rubric expectations, and produce evidence-ready artifacts before handoff.

  Copilot prompt for this phase:
  ```
  You are an expert Platform Engineer. Your task is to validate API endpoint behavior against approved
  contracts and operational safeguards. Here is your context:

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

### Phase 2 - CI truthfulness and release readiness (Day 4)

Coach note:
Reserve about 30-45 minutes here. Your job is to prove CI tells the truth under both passing and failing conditions.

- [ ] Ensure CI fails when tests fail and passes when tests pass.
  Status: Not Started | Owner: OPS | ETA: 30m | Notes: this protects release confidence.
  Why now: go/no-go should never be based on a non-truthful pipeline.
  Command purpose: Run this command to complete the required step for this phase and generate verifiable evidence before moving forward.
  Run this command now:
  ```powershell
  pytest -q
  ```
  Expected result files:
  1. .github/workflows/ci.yml
  2. docs/go-no-go-checklist.md
  3. docs/rubric-evidence-map.md
  Validate immediately: CI config clearly runs tests and stops on failure.
  If result is wrong: patch workflow steps and re-run validation with a known failing test scenario.

  Prompt purpose: This prompt turns the current phase objective into concrete output with file-aware guidance. We use it here to reduce ambiguity, keep work aligned to specs and rubric expectations, and produce evidence-ready artifacts before handoff.

  Copilot prompt for this phase:
  ```
  You are an expert Site Reliability Engineer. Your task is to prove CI truthfulness so release decisions
  are based on real quality signals. Here is your context:

  CURRENT CI WORKFLOW:
  [Paste .github/workflows/ci.yml]

  TEST BEHAVIOR EVIDENCE:
  [Paste outputs for both passing and intentionally failing test runs]

  RELEASE DOCUMENTATION TARGETS:
  [Paste relevant sections of docs/go-no-go-checklist.md and docs/rubric-evidence-map.md]

  Your task:
  1. Verify CI fails on failing tests and passes on healthy runs
  2. Detect false-positive pipeline patterns (e.g., ignored failures)
  3. Recommend and apply fixes to enforce truthful signaling
  4. Summarize CI readiness in release language for non-operators

  Generate:
  - CI truthfulness evidence summary
  - Workflow correction list with exact step-level changes
  - Final CI readiness statement for go/no-go

  Format: concise, auditable, and release-oriented.
  ```

### Phase 3 - Demo environment support (Day 5)

Coach note:
Plan 20-35 minutes to prepare demo reliability. A good fallback plan is not optional; it is part of delivery quality.

- [ ] Prepare reliable demo runtime path and fallback startup guidance.
  Status: Not Started | Owner: OPS | ETA: 20m | Notes: fallback path must be executable by presenter.
  Why now: demo reliability depends on verified startup instructions.
  Command purpose: Run this command to complete the required step for this phase and generate verifiable evidence before moving forward.
  Run this command now:
  ```powershell
  uvicorn src.main:app --reload
  ```
  Expected result files:
  1. docs/demo-script.md
  2. docs/go-no-go-checklist.md
  Validate immediately: presenter can execute startup path without engineering intervention.
  If result is wrong: add backup command path and dependency pre-checks in demo script.

  Prompt purpose: This prompt turns the current phase objective into concrete output with file-aware guidance. We use it here to reduce ambiguity, keep work aligned to specs and rubric expectations, and produce evidence-ready artifacts before handoff.

  Copilot prompt for this phase:
  ```
  You are an expert Platform Engineer responsible for demo-day runtime reliability. Here is your context:

  FINAL API RUNTIME STATE:
  [Paste latest startup command, health checks, and known runtime caveats]

  DEMO FLOW REQUIREMENTS:
  [Paste relevant sections of docs/demo-script.md]

  KNOWN RISKS:
  [Paste unresolved issues from go/no-go checklist]

  Your task:
  1. Produce a clear runbook for demo startup and validation
  2. Define fallback startup path if primary runtime fails
  3. Add pre-demo checks and live troubleshooting steps
  4. Ensure instructions are executable by a non-owner teammate

  Generate:
  - Demo runtime checklist
  - Primary and fallback command path
  - Fast troubleshooting matrix (symptom -> likely cause -> fix)

  Format: high clarity, low ambiguity, and demo-safe.
  ```

---

## SUCCESS TIPS FOR ROLE E

1. **Establish baseline early**: Get a passing test run and working CI before iterating on features
2. **CI is the source of truth**: If it passes in CI but fails locally, your environment is wrong, not the code
3. **Test CI with breakage**: Intentionally break a test and verify CI catches it; this proves CI is truthful
4. **Health checks are your friend**: A /health endpoint is the first sign the app is working
5. **Logs tell the story**: Make sure logs are readable; they're your first debugging tool when things fail
6. **Demo environment ? dev environment**: Demo should be as close to production as possible (dependencies, startup, etc.)
7. **Use Copilot for workflow boilerplate**: GitHub Actions workflows, health endpoints, OpenAPI documentation—let Copilot generate them
8. **Fallback plans are not optional**: Demo always needs a backup (recorded output, static response, etc.)

## Handoffs

Handoff from Roles B and C:
1. Candidate implementation and behavior expectations.

Handoff to Role D:
1. API and CI validation status with known issues.

Handoff to Role F:
1. Demo runtime checklist and fallback instructions.

## Completion checklist

1. API endpoints behave as expected.
2. Health and docs endpoints validate successfully.
3. CI is truthful and stable.
4. Release and runtime risks documented.
5. Demo environment path is ready.

