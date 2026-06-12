# Role D Runbook - Tester and Evaluator

## Objective
Prove functionality, safety, and quality with objective evidence suitable for rubric scoring and release decisions.

Role D welcome note:
Hello Role D. You are the team�s proof engine. Your work turns assumptions into evidence and gives leadership confidence in the final decision.

## Rubric ownership
- Primary: Category 3 Engineering Quality
- Primary: Category 4 RAPID Controls Execution
- Supporting: Category 6 Demo and Communication

## Inputs you need
1. Approved acceptance criteria from Role A.
2. Current implementation candidate from Roles B and C.
3. API and CI behavior expectations from Role E.

## Outputs you must deliver
1. Passing test suite with success and failure coverage.
2. Evidence package for quality, risk, and release decision.
3. Completed RAPID and go/no-go documentation support.

## Shared preflight (run once per work session)
1. Resolve active change id used in paths like openspec/changes/<change-id>/.
2. Confirm acceptance criteria and test scope are from the latest approved artifacts.
3. Capture test evidence snapshots before and after each QA phase.

Command purpose: Run this command to complete the required step for this phase and generate verifiable evidence before moving forward.
Run this command now:
```powershell
$changeId = Get-ChildItem openspec/changes -Directory | Sort-Object LastWriteTime -Descending | Select-Object -First 1 -ExpandProperty Name
Write-Host "Active change id: $changeId"
Get-Content "openspec/changes/$changeId/tasks.md" | Select-Object -First 30
```

Expected result files:
1. openspec/changes/<change-id>/tasks.md (resolved from $changeId)
2. docs/rubric-evidence-map.md
3. docs/rapid-peer-review.md

Validate immediately: each major task has at least one mapped test objective.
If result is wrong: request task clarification from Role A before writing tests.

## Phase-by-phase execution

How to use this runbook:
1. Read the phase coach note first.
2. Execute test tasks in order of risk.
3. Capture evidence immediately after each run.
4. Escalate ambiguity early rather than guessing.

### Phase 0 - Test strategy and baseline (Day 1)

Coach note:
This planning phase should take about 25-35 minutes. A clear matrix now makes implementation and reporting much faster later.

- [ ] Build test matrix for happy path, failure path, and guardrail path.
  Status: Not Started | Owner: QA | ETA: 25m | Notes: matrix should map directly to acceptance criteria.
  Why now: test plan must be set before test authoring and evidence collection.
  Command purpose: Run this command to complete the required step for this phase and generate verifiable evidence before moving forward.
  Run this command now:
  ```text
  /opsx-explore
  ```
  Expected result files:
  1. docs/rubric-evidence-map.md
  2. docs/ai-practice-log.md
  Validate immediately: matrix includes at least one positive and one negative case per key behavior.
  Pass if: test matrix table shows at least 3 positive cases and 3 negative/failure cases.
  Fail if: unbalanced coverage (all pass, no fail) or missing major behavior area.
  If result is wrong: tighten acceptance criteria references and regenerate matrix notes.

  Prompt purpose: This prompt turns the current phase objective into concrete output with file-aware guidance. We use it here to reduce ambiguity, keep work aligned to specs and rubric expectations, and produce evidence-ready artifacts before handoff.

  Copilot prompt for this phase:
  ```
  You are an expert Quality Assurance and Test Automation Engineer. Your task is to build a complete,
  risk-driven test strategy that maps directly to acceptance criteria and rubric evidence. Here is your context:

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
  - Test naming guidance that links major tests to evidence statements in docs/rubric-evidence-map.md

  Format: practical QA planning artifact with explicit traceability.
  ```

### Phase 1 - Unit and integration implementation (Day 3)

Coach note:
Budget roughly 60-90 minutes for authoring and stabilizing tests. Focus on deterministic coverage for happy, failure, and guardrail behavior.

- [ ] Author and run tests for schema, guardrails, tools, and health behavior.
  Status: Not Started | Owner: QA | ETA: 45m | Notes: include assertions for invalid data and error envelopes.
  Why now: this is the primary quality proof phase.
  Command purpose: Run this command to complete the required step for this phase and generate verifiable evidence before moving forward.
  Run this command now:
  ```powershell
  pytest -q
  ```
  Expected result files:
  1. tests/test_decision_model.py
  2. tests/test_guardrails.py
  3. tests/test_tools.py
  4. tests/test_health.py
  Validate immediately: test output should show stable pass/fail behavior without flaky cases.
  If result is wrong: isolate one failing test at a time and coordinate fix with ENG.

  Prompt purpose: This prompt turns the current phase objective into concrete output with file-aware guidance. We use it here to reduce ambiguity, keep work aligned to specs and rubric expectations, and produce evidence-ready artifacts before handoff.

  Copilot prompt for this phase:
  ```
  You are an expert Quality Assurance and Test Automation Engineer. Your task is to author deterministic tests
  that validate both contract correctness and failure behavior. Here is your context:

  TEST TARGET FILES:
  [Paste or list src/models/decision.py, src/guardrails/pipeline.py, src/main.py, and tool integrations]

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

### Phase 2 - Evidence and quality reporting (Day 4)

Coach note:
Plan 35-50 minutes to package objective proof. Every risk and recommendation should map to real output, not interpretation.

- [ ] Capture quality evidence and draft recommendation package.
  Status: Not Started | Owner: QA | ETA: 35m | Notes: keep findings linked to files and test output.
  Why now: go/no-go requires explicit evidence, not verbal confidence.
  Command purpose: Run this command to complete the required step for this phase and generate verifiable evidence before moving forward.
  Run this command now:
  ```powershell
  pytest -q
  uvicorn src.main:app --reload
  ```
  Expected result files:
  1. docs/rapid-peer-review.md
  2. docs/go-no-go-checklist.md
  3. docs/rubric-evidence-map.md
  4. docs/ai-practice-log.md
  Validate immediately: each major risk includes severity, evidence, and owner.
  If result is wrong: mark unknown items as unresolved and escalate before gate review.

  Prompt purpose: This prompt turns the current phase objective into concrete output with file-aware guidance. We use it here to reduce ambiguity, keep work aligned to specs and rubric expectations, and produce evidence-ready artifacts before handoff.

  Copilot prompt for this phase:
  ```
  You are an expert Quality Assurance and Test Automation Engineer preparing evidence for release governance.
  Here is your context:

  TEST EXECUTION OUTPUT:
  [Paste output from pytest -q and any coverage command]

  TEST ARTIFACTS:
  [Paste key test files and notable assertions]

  GOVERNANCE DOCS:
  [Paste current docs/rapid-peer-review.md and docs/go-no-go-checklist.md sections]

  Your task:
  1. Package objective quality evidence linked to actual test output
  2. Identify coverage gaps and classify risk severity (high/medium/low)
  3. Propose remediation owners and priority for unresolved defects

  Generate:
  - Evidence summary section for docs/rapid-peer-review.md
  - Risk table with severity, owner, and mitigation
  - QA recommendation draft for go/no-go

  Format: evidence-first, reviewer-friendly, and traceable to files/tests.
  ```

### Phase 3 - Final release support (Day 4-5)

Coach note:
This final QA pass usually takes 20-30 minutes. Make the recommendation explicit and readable for non-engineering decision makers.

- [ ] Deliver final recommendation: go, no-go, or go-with-conditions.
  Status: Not Started | Owner: QA | ETA: 20m | Notes: recommendation must be tied to objective evidence.
  Why now: final decision requires QA summary package.
  Command purpose: Run this command to complete the required step for this phase and generate verifiable evidence before moving forward.
  Run this command now:
  ```text
  /opsx-verify
  ```
  Expected result files:
  1. docs/go-no-go-checklist.md with final recommendation
  2. docs/rapid-peer-review.md final status section
  Validate immediately: recommendation explicitly states blockers and conditions.
  If result is wrong: request one final defect triage pass with ENG and OPS.

  Prompt purpose: This prompt turns the current phase objective into concrete output with file-aware guidance. We use it here to reduce ambiguity, keep work aligned to specs and rubric expectations, and produce evidence-ready artifacts before handoff.

  Copilot prompt for this phase:
    ```
    You are an expert Quality Assurance and Test Automation Engineer. Your task is to finalize a decision-ready
    recommendation for release governance using objective evidence only. Here is your context:

    FINAL QA EVIDENCE:
    [Paste final pass/fail summary, critical defects, and coverage notes]

    CURRENT GO/NO-GO CHECKLIST:
    [Paste docs/go-no-go-checklist.md]

    RAPID PEER REVIEW STATUS:
    [Paste docs/rapid-peer-review.md status section]

    Your task:
    1. Produce a clear go/no-go or go-with-conditions recommendation
    2. Explicitly list blockers, release conditions, and rationale
    3. Provide a non-technical summary for decision makers

    Generate:
    - Final recommendation statement
    - Blocker and condition checklist
    - Confidence level and follow-up actions

    Format: direct, accountable, and suitable for leadership review.
    ```

---

## SUCCESS TIPS FOR ROLE D

1. **Test failures, not just happy paths**: The most important tests are the ones that fail on purpose
2. **Make tests self-documenting**: Test name + assertion comments = clear evidence of what was checked
3. **Mock external dependencies**: Don't call real APIs; mock them and test behavior in isolation
4. **Cover error paths**: Every error code should have at least one test that triggers it
5. **Test contracts, not implementation**: Assert on output schemas and behavior, not internal logic
6. **One assertion per test (ideally)**: If a test checks multiple things, split it into multiple tests
7. **Use Copilot to generate test boilerplate**: Standard pytest patterns, fixtures, mocks�let Copilot generate them
8. **Escalate quality gaps early**: If tests fail due to design issues, loop Role A and Role B in immediately

## Handoffs

Handoff from Roles B, C, E:
1. Current build, API behavior, and known risk list.

Handoff to human gate owner:
1. Pass/fail summary.
2. Critical issue list.
3. Recommendation decision and rationale.

Handoff to Role F:
1. Metrics and quality evidence for presentation.

## Completion checklist

1. Test suite passes.
2. Failure and safety cases are covered.
3. RAPID and go/no-go docs are complete.
4. Rubric evidence map is current.
5. Recommendation delivered and acknowledged.

