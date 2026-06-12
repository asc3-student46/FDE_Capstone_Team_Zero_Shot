# Role C Runbook - Reliability and Resilience (Beginner Version)

## What Your Job Is
Your job is to make sure the system still behaves safely when something goes wrong.

In simple words:
1. Make failures predictable.
2. Prevent crashes from spreading.
3. Make sure the app returns a valid response even during problems.
4. Give the team clear proof that your protections work.

If you do Role C well, the team looks calm and prepared in the demo.

## What Success Looks Like
By the end of your work, you should have:
1. Timeout, retry, fallback, and idempotency behavior in place.
2. Tests that prove failure paths are handled safely.
3. Clear evidence in docs for peer review and go/no-go.
4. No confusion about what still has risk.

## Quick Definitions (No Jargon)
- Timeout: Stop waiting after a limit (example: 5 seconds).
- Retry: Try again a small number of times (example: up to 3 tries).
- Fallback: Safe backup behavior when the main path fails.
- Idempotency: Same request repeated should not cause duplicate side effects.
- Residual risk: Risk that still exists after your controls are in place.

## What You Need From Other Roles
1. From Role A: Approved proposal.md and design.md.
2. From Role B: Current implementation files.
3. From Role D: Test expectations and naming style.
4. From Role E: Runtime and CI constraints.

If any of these is missing, pause and ask before coding.

## Daily Start (5-10 minutes)
Command purpose: Run these startup checks to confirm you are working against the correct active change and design scope before making resilience changes.

Run this command now:

```powershell
$changeId = Get-ChildItem openspec/changes -Directory |
  Sort-Object LastWriteTime -Descending |
  Select-Object -First 1 -ExpandProperty Name
Write-Host "Active change id: $changeId"
Get-Content "openspec/changes/$changeId/proposal.md" | Select-Object -First 20
Get-Content "openspec/changes/$changeId/design.md" | Select-Object -First 20
```

Pass if:
1. `proposal.md` and `design.md` clearly refer to the same change scope.
2. You understand which flow you are hardening today.

If fail:
1. Ask Role A to confirm authoritative spec files.
2. Do not add resilience code until scope is clear.

---

## Phase 0 (Day 1): Write Failure Policy First

### Goal
Define how the system should behave during failures before writing resilience code.

### Time
30-45 minutes.

### Why this matters
If failure behavior is not defined first, everyone implements different assumptions.

### Step-by-step
1. Open `openspec/changes/<change-id>/proposal.md`.
2. Open `openspec/changes/<change-id>/design.md`.
3. List major failure scenarios:
   - Tool call error
   - Slow response / timeout
   - Bad input shape
   - Partial data from dependency
   - Dependency unavailable
4. For each scenario, decide:
   - Timeout limit
   - Retry count
   - Fallback response
   - Logging requirement
5. Add this policy into `docs/rapid-peer-review.md` under a Role C section.

Prompt purpose: This prompt turns the current phase objective into concrete output with file-aware guidance. We use it here to reduce ambiguity, keep work aligned to specs and rubric expectations, and produce evidence-ready artifacts before handoff.

Copilot prompt for this phase:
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

### Done checklist
- [ ] At least 4 failure scenarios documented.
- [ ] Each scenario has timeout, retry, fallback, and logging guidance.
- [ ] Role A reviewed and agreed.

### If stuck
Say this in team chat:
"Role C blocked: failure policy unclear for <scenario>. Need Role A decision before implementation."

---

## Phase 1 (Day 2): Build Safe Execution Flow

### Execution lane callout
- Use terminal for: `/opsx-apply`, `pytest`, and file checks.
- Use Copilot Chat for: code generation, orchestration design, and refactor proposals.

Prompt purpose: This prompt turns the current phase objective into concrete output with file-aware guidance. We use it here to reduce ambiguity, keep work aligned to specs and rubric expectations, and produce evidence-ready artifacts before handoff.

Copilot prompt for this phase:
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
3. Quick validation steps (`pytest -q --collect-only` and one happy-path test).
```

Prompt purpose: This prompt turns the current phase objective into concrete output with file-aware guidance. We use it here to reduce ambiguity, keep work aligned to specs and rubric expectations, and produce evidence-ready artifacts before handoff.

Copilot prompt for this phase:
```text
I ran `pytest -q --collect-only` and got errors.
Help me fix only import/syntax/collection issues first.
Do not implement resilience controls yet.
After fixes, show a short summary of what changed.
```


### Goal
Make the orchestration flow clear and stable before advanced controls.

### Time
45-60 minutes.

### Step-by-step
Command purpose: Run these commands to apply planned work, inspect tasks, and confirm the codebase is test-collectable before deeper resilience implementation.

1. Run this command now:

```powershell
/opsx-apply
Get-Content openspec/changes/<change-id>/tasks.md
pytest -q --collect-only
```

2. Confirm these files exist:
- `src/agent_core.py`
- `src/main.py`

3. In `src/agent_core.py`, ensure there is a clear step order.
4. Ensure each step has defined input and output expectations.
5. Ensure one step failing does not corrupt data passed to next step.

### Done checklist
- [ ] Flow order is obvious and documented.
- [ ] No hidden side effects between steps.
- [ ] Basic tests collect and run.

### If tests fail here
1. Fix import/syntax errors first.
2. Do not add retry/fallback yet.
3. Ask Role B for current intended control flow if unclear.

---

## Phase 2 (Day 3): Add Resilience Controls

### Execution lane callout
- Use terminal for: running tests repeatedly and checking logs/output.
- Use Copilot Chat for: generating timeout/retry/fallback/idempotency implementations one control at a time.

Command purpose: Run this command pack in order to establish a baseline, validate each control incrementally, and capture coverage evidence before sign-off.

Run this command now (in this order):
```powershell
# 1) Baseline tests before changes
pytest -q

# 2) Implement one control, then run focused tests
pytest tests/test_resilience.py -v

# 3) Run full suite after each control passes
pytest -q

# 4) Coverage check before ending day
pytest --cov=src --cov-report=term-missing
```

Prompt purpose: This prompt turns the current phase objective into concrete output with file-aware guidance. We use it here to reduce ambiguity, keep work aligned to specs and rubric expectations, and produce evidence-ready artifacts before handoff.

Copilot prompt for this phase:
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

Prompt purpose: This prompt turns the current phase objective into concrete output with file-aware guidance. We use it here to reduce ambiguity, keep work aligned to specs and rubric expectations, and produce evidence-ready artifacts before handoff.

Copilot prompt for this phase:
```text
Now implement fallback only.
If retries fail, return a safe schema-valid response.
Include fallback reason in rationale.
Do not change retry policy in this step.
Give exact code edits and one focused fallback test.
```

Prompt purpose: This prompt turns the current phase objective into concrete output with file-aware guidance. We use it here to reduce ambiguity, keep work aligned to specs and rubric expectations, and produce evidence-ready artifacts before handoff.

Copilot prompt for this phase:
```text
Now implement idempotency only.
Identify side-effect paths and prevent duplicate side effects for repeated same request.
Use a simple idempotency key approach.
If any path cannot be safely idempotent, list it as residual risk text for docs/rapid-peer-review.md.
Provide exact code edits and one idempotency test.
```

Prompt purpose: This prompt turns the current phase objective into concrete output with file-aware guidance. We use it here to reduce ambiguity, keep work aligned to specs and rubric expectations, and produce evidence-ready artifacts before handoff.

Copilot prompt for this phase:
```text
Create/extend tests/test_resilience.py with these tests:
1) timeout -> fallback returns schema-valid response
2) transient failure -> retries then success
3) retry limit reached -> fallback activated
4) repeated same request -> no duplicate side effect
5) all failure paths preserve required response fields
Keep tests readable and short.
```


### Goal
Implement controls one at a time and test each one.

### Time
75-105 minutes.

### Rule
Do not implement all controls at once.
Use this order:
1. Timeout
2. Retry
3. Fallback
4. Idempotency

### Part A: Timeout + Retry
1. Add timeout wrappers for risky calls.
2. Add retry logic for transient failures only.
3. Use bounded retries (example: max 3 attempts).
4. Log attempt number and reason.

Suggested retry schedule:
- Try 1: immediate
- Try 2: after 1 second
- Try 3: after 2 seconds

### Part B: Fallback
1. When all retries fail, return safe fallback result.
2. Fallback output must match the same schema as success output.
3. Include reason in rationale field.

### Part C: Idempotency
1. Identify side-effect operations (writes, external triggers).
2. Use a request key so repeated same input does not double-run side effects.
3. If idempotency cannot be applied, document it as residual risk.

Command purpose: Run these focused tests to verify resilience behavior quickly before running broader checks.

Run this command now:
```powershell
pytest -q
pytest tests/test_resilience.py -v
```

### Required tests (minimum)
1. Timeout triggers and fallback returns valid schema.
2. Retry succeeds after temporary failures.
3. Retry stops at max attempts.
4. Fallback path executes when retries fail.
5. Idempotency prevents duplicate side effects.
6. All failure responses keep required schema fields.

### Done checklist
- [ ] All 4 controls are implemented.
- [ ] At least 6 failure-path tests exist and pass.
- [ ] Failure responses remain schema-valid.

### If stuck
Use this escalation order:
1. Role B (implementation behavior)
2. Role A (spec decision)
3. Role E (runtime behavior)

---

## Phase 3 (Day 4): Package Evidence for Decision

### Execution lane callout
- Use terminal for: collecting test outputs and coverage evidence.
- Use Copilot Chat for: converting technical results into business-friendly risk statements.

Prompt purpose: This prompt turns the current phase objective into concrete output with file-aware guidance. We use it here to reduce ambiguity, keep work aligned to specs and rubric expectations, and produce evidence-ready artifacts before handoff.

Copilot prompt for this phase:
```text
You are helping Role C package resilience evidence.
Use my latest pytest and coverage outputs.
Write two sections:
1) docs/rapid-peer-review.md -> Control Evidence + Residual Risk
2) docs/go-no-go-checklist.md -> Role C Notes for non-engineers

Rules:
- Every claim must reference a test result.
- Mark each control as [x], [~], or [ ].
- Keep language short, business-friendly, and honest about risk.
```


### Goal
Make resilience evidence clear for non-engineers and gate owner.

### Time
35-50 minutes.

### Step-by-step
Command purpose: Run these commands to collect the exact test and coverage evidence needed for peer review and go/no-go documentation.

1. Run this command now:

```powershell
pytest -q --tb=short > test_output.txt
pytest tests/test_resilience.py -v
pytest --cov=src --cov-report=term-missing
```

2. Update `docs/rapid-peer-review.md` with:
   - Control evidence table (timeout, retry, fallback, idempotency)
   - Test name that proves each control
   - Pass/fail status
   - Residual risks

3. Update `docs/go-no-go-checklist.md` with:
   - What is fully validated `[x]`
   - What is partial `[~]`
   - What is not done `[ ]`
   - Role C Notes in plain business language

Prompt purpose: This prompt turns the current phase objective into concrete output with file-aware guidance. We use it here to reduce ambiguity, keep work aligned to specs and rubric expectations, and produce evidence-ready artifacts before handoff.

Copilot prompt for this phase:
```text
Rewrite my resilience evidence for non-engineers.
Keep it short and direct:
- what was tested
- what passed
- what is still risky
- what monitoring is needed
No jargon.
```

### Done checklist
- [ ] Evidence table exists and is readable.
- [ ] Residual risks have owner and mitigation.
- [ ] Go/no-go checklist has Role C Notes.

---

## Team Leadership Script (Use in Standup)
Say this when leading as Role C:

"Today I am protecting reliability. I will first confirm failure policy, then implement controls in this order: timeout, retry, fallback, idempotency. I will not stack controls without tests. By end of day, I will provide evidence showing what is safe, what is partial, and what risk remains. If any spec is unclear, I will pause and escalate instead of guessing."

## 60-Second Command Reference (Role C)
```powershell
# Daily start
$changeId = Get-ChildItem openspec/changes -Directory |
  Sort-Object LastWriteTime -Descending |
  Select-Object -First 1 -ExpandProperty Name

# Phase 1 structure check
/opsx-apply
pytest -q --collect-only

# Phase 2 resilience loop
pytest tests/test_resilience.py -v
pytest -q

# Phase 3 evidence capture
pytest -q --tb=short > test_output.txt
pytest --cov=src --cov-report=term-missing
```

## Handoff Templates

### Handoff to Role D (Testing)
```text
Role C -> Role D handoff
1. Implemented controls: <list>
2. Expected failure behavior: <list>
3. Tests to run first: <test names>
4. Known weak spots: <list>
```

### Handoff to Role E (Runtime/CI)
```text
Role C -> Role E handoff
1. Runtime expectations under failure: <list>
2. Required logs/metrics to watch: <list>
3. Known degraded-mode behavior: <list>
```

## Final Completion Checklist
- [ ] Failure policy approved.
- [ ] Orchestration flow stable.
- [ ] Timeout, retry, fallback, idempotency implemented.
- [ ] Failure-path tests pass.
- [ ] Evidence and residual risk documented.
- [ ] Team can explain resilience story in demo.

## Confidence Notes for You (Role C)
If you feel nervous, use this simple rule:
1. Do one small control.
2. Test it.
3. Log evidence.
4. Repeat.

You do not need to be perfect. You need to be clear, safe, and evidence-driven.

