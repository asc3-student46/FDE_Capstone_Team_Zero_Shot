# Capstone 5-Day Execution Playbook (Expert-Framed Timeline)

This guide aligns all capstone work to the same expert-framed, phase-by-phase standard used in the role runbooks.

Team kickoff note:
Okay team, this playbook is your daily navigation guide. The goal is to help you move fast without missing critical quality gates. Treat each day like a mini-sprint: complete the objective, validate outcomes, and hand off clean evidence to the next role.

**Daily startup ritual:**
At the start of each work session, paste the full context from [daily-copilot-context.md](../daily-copilot-context.md) into your Copilot Chat window. This refreshes Copilot's understanding of the project scope, rubric categories, deliverables, and critical rules. Takes 30 seconds to paste, saves hours of misdirection.

Related role runbooks:
1. roleA.md
2. roleB.md
3. roleC.md
4. roleD.md
5. roleE.md
6. roleF.md

---

## 0) Pre-Project Configuration - Setting Up Copilot (Do This First!)

Use the dedicated setup guide:
[copilot-configuration-setup.md](../copilot-configuration-setup.md)

What this gives you:
1. Templates and examples for .github/copilot-instructions.md
2. Path-scoped rules for .github/instructions/*.instructions.md
3. OpenSpec context setup for openspec/config.yaml
4. Agent guardrails in AGENTS.md
5. Custom SKILL.md patterns for developer/reviewer workflows
6. A one-time pre-Day-1 verification checklist

Time investment: 1-2 hours one time, then reuse across all teams.

---
## 1) Mission and Definition of Done

Mission:
Deliver one complete, evidence-backed capstone implementation that satisfies all rubric categories.

Definition of done:
1. End-to-end scenario works with structured output.
2. OpenSpec lifecycle is complete and archived.
3. Test suite passes locally and in CI.
4. RAPID and go/no-go artifacts are complete with evidence links.
5. Demo plus fallback path are rehearsed and approved.

## 2) Expert Role Framing

Role expertise map:
1. Role A: Solutions Architect (specification and contract governance).
2. Role B: AI Agent Implementation Engineer (feature delivery and contract adherence).
3. Role C: System Resilience and Fault Tolerance Engineer (retries, fallback, idempotency).
4. Role D: Quality Assurance and Test Automation Engineer (proof and risk evidence).
5. Role E: Platform and Site Reliability Engineer (runtime, API, CI truthfulness).
6. Role F: Technical Product Storytelling Lead (demo narrative, timing, contingency).

Decision rule:
No artifact is final until approved by the human gate owner.

## 3) Shared Daily Preflight Standard

**What is preflight?** A 2-minute health check every morning to confirm the team is on the right branch, the right folder exists, and CI infrastructure is ready. Think of it like checking your car's oil before a road trip.

Run once at the start of each day:
```powershell
$changeId = Get-ChildItem openspec/changes -Directory | Sort-Object LastWriteTime -Descending | Select-Object -First 1 -ExpandProperty Name
Write-Host "Active change id: $changeId"
Get-Location
git branch --show-current
Test-Path .github/workflows/ci.yml
```

Expected outcomes:
1. **$changeId** should be a folder name like `release-readiness-agent-001` (not empty).
2. **Get-Location** should show you're in the project root (folder with src/, tests/, openspec/).
3. **git branch** should show `main` or your team's designated branch.
4. **Test-Path** should return `True` (CI workflow exists).

If preflight fails:
- **$changeId is empty?** Run `/opsx-explore` or `/opsx-propose` first to create a change folder. Ask Role A to confirm the change-id before continuing.
- **You're in the wrong folder?** Navigate to the project root and rerun preflight.
- **Wrong branch?** Run `git checkout main` (or your team branch) and rerun preflight.
- **CI workflow doesn't exist?** Ask Role E to verify GitHub Actions setup is complete.

**Who checks preflight?** Role A or Role E, ~1 minute. If preflight fails, entire team waits for fix — don't proceed without green lights on all four checks.

## 4) Human Lane vs Agent and Tool Lane

Human lane (must approve):
1. Scope and non-goal lock.
2. Proposal approval before apply.
3. Verify and archive approval.
4. Go/no-go final decision.
5. Final demo sign-off.

Agent and tool lane (parallelized execution):
1. Draft specs, code scaffolds, tests, and evidence docs.
2. Execute command loops and validation checks.
3. Produce evidence mapping and risk summaries for human review.

## 5) Day-by-Day Phase Plan

---

## Day 1 - Spec Foundation and Constraints Lock

### What You're Doing Today
**Goal:** Lock down a written agreement (spec) that says "here's what we're building, here are the constraints, and here's the step-by-step plan to build it." This agreement is your team's north star for the next 5 days. Everything implementation does must follow this spec. Everything testing does must prove this spec is correct.

**Time budget:** 3–5 hours total team time (not per person). Expect Role A to lead 80% of the time; other roles review for feasibility.

**Definition of success:** By end of Day 1, you have **one written, approved plan** that:
- Clearly states the problem you're solving
- Lists what you're building (in-scope) and what you're NOT building (out-of-scope)
- Breaks the work into 10–20 specific, measurable tasks
- Maps each task to a file and a success condition

### Before You Start — Setup Checklist (Do This First!)

- [ ] All team members have access to the repo (can push/pull without errors)
- [ ] Python 3.10+ is installed (`python --version` in terminal)
- [ ] OpenSpec is installed (`openspec --version` returns 1.2.0 or later)
- [ ] Dependencies are synced with UV (`uv sync` completes without errors)
- [ ] Runtime credentials are configured with a real OpenAI key (`OPENAI_API_KEY` is set)
- [ ] Model setting is configured (`AI_MODEL=openai:gpt-5.4-mini`, unless your project has an approved alternative)
- [ ] GitHub Copilot is enabled in VS Code and set to **Agent Mode** (not Inline Completions)
- [ ] Role A has read the Capstone Rubric (FDE_Capstone_Rubric_v5.md) and knows the 6 categories
- [ ] All roles have read Section 1-4 of this playbook

**If any checkbox is red?** Stop. Ask the team lead or Role E to fix it before you continue.
Setup commands (run from project root):
```powershell
uv sync
```

Credential configuration (set in your runtime environment):
```text
OPENAI_API_KEY=<your_real_key>
AI_MODEL=openai:gpt-5.4-mini
```

Validation checkpoint:
1. `uv sync` finishes with no package resolution/install errors.
2. `OPENAI_API_KEY` is available to the running app process.
3. `AI_MODEL` is set to `openai:gpt-5.4-mini` unless an approved project-specific default is documented.

### Daily Preflight (Still Do This!)

```powershell
$changeId = Get-ChildItem openspec/changes -Directory | Sort-Object LastWriteTime -Descending | Select-Object -First 1 -ExpandProperty Name
Write-Host "Active change id: $changeId"
Get-Location
git branch --show-current
Test-Path .github/workflows/ci.yml
```

All four should pass. If not, see Section 3 troubleshooting.

### Phase 0 — Controls and Context Lock (Day 1, Hours 0–1.5)

**What is this phase?** Role A locks down the guardrails (configuration rules, security policies, constraints) that will protect the project. It answers: "What ARE we allowed to do? What are we forbidden from doing?"

**Who leads:** Role A
**Who reviews:** Role E, Roles B/C/D
**Time:** ~90 minutes

**Coach note:** This phase feels slow, but if you skip it, every role will invent their own guardrails and you'll have chaos by Day 2. Lock it early.

**What to do:**

1. Open `.github/copilot-instructions.md` and review what's already there. This is the rule book for Copilot.
2. Open `src/models/decision.py` and `src/models/tooling.py`. These are the data contracts (the shapes of objects the agent will return).
3. Read Section 4 of this playbook: "Human Lane vs Agent Lane." Understand who approves what.
4. Open a Copilot Chat window and paste this:

```
You are an expert Solutions Architect. Review these baseline files and generate a summary:

CONSTRAINT FILES:
[Paste content of .github/copilot-instructions.md]

BASELINE MODELS:
[Paste content of src/models/decision.py]
[Paste content of src/models/tooling.py]

Your task:
1. Summarize what constraints are already in place (1-2 sentences)
2. List any conflicts between constraints and the models
3. Create a scenario statement: "The system MUST accept [input] and return [output] for [use case]"
4. List 3–5 "specification decisions" we need to lock down before we propose

Format: crisp bullets, specific references to file names.
```

5. Review Copilot's output. **Does it make sense?** If yes, save it to `docs/control-baseline.md` (create this file). If no, refine and re-ask.

**Success looks like:**
- You have one clear, written scenario statement (1–2 sentences)
- You know what constraints apply to the agent (timeouts? retry limits? max tokens?)
- All roles agree on the scenario

**If stuck:** Ask Role A or the human gate owner to clarify scope before moving forward. Do NOT proceed to Phase 1 if Phase 0 is unclear.

### Phase 1 — Spec Proposal Ownership (Day 1, Hours 1.5–5)

**What is this phase?** Role A uses OpenSpec to generate three documents:
1. **proposal.md** — "Here's the problem we're solving"
2. **design.md** — "Here's our technical approach"
3. **tasks.md** — "Here are the 10–20 steps to build it"

These three documents are the **specification** (the spec). They are not optional. They are not guidelines. They are the law for the rest of the project.

**Who leads:** Role A
**Who reviews:** All roles (feasibility check)
**Time:** ~210 minutes

**Important terminology:**
- **Spec:** A written agreement about what you're building and how. Not code. Not comments. A document.
- **Proposal:** The "why" and "what"—the problem statement and scope boundaries.
- **Design:** The "how"—the technical approach, data flows, and critical decisions.
- **Tasks:** Specific, measurable work items. "Create src/models/decision.py with Decision class" is a task. "Model the decision space" is not.

**What to do:**

1. Open a fresh Copilot Chat window (NEW window, not the same one as Phase 0 — fresh context is crucial).
2. Paste the daily-copilot-context.md file content into Copilot (from `/daily-copilot-context.md`).
3. Run this command:

```text
/opsx-explore
```

This tells Copilot to examine the current codebase and describe what's already there. It will generate `openspec/context/exploration-<name>.md`. Review it for accuracy. **Is the description correct?** If not, re-run with a clearer prompt.

4. **Clear context.** Close the Copilot window completely. This is crucial — exploration and specification are different questions. Don't pollute the spec with exploration.

5. Open a NEW Copilot Chat window. Paste daily-copilot-context.md again.

6. Run this command:

```text
/opsx-propose
```

Copilot will ask you for:
- **Change name:** kebab-case, no spaces. E.g., `release-readiness-agent`
- **Intent:** A 2–3 sentence description of what you want to build. E.g., "Build an advisory agent that synthesizes release risks and recommends go/hold/escalate. Do NOT modify the existing pipeline; only add tools that read data."

7. Wait for Copilot to generate:
   - `openspec/changes/<change-id>/proposal.md`
   - `openspec/changes/<change-id>/design.md`
   - `openspec/changes/<change-id>/tasks.md`

8. **Review all three artifacts.** Use this checklist:

| Artifact | What to Check | Pass? |
|---|---|---|
| proposal.md | Does it clearly state the problem? Are in-scope and out-of-scope bullets realistic? | ? |
| design.md | Does the architecture make sense? Do the guardrails match your constraints? | ? |
| tasks.md | Are tasks specific (reference files, not concepts)? Does each task have a "done when" condition? | ? |

**If any check fails:** Edit the document directly (for small fixes) or ask Copilot to re-propose with clearer intent (for fundamental issues). Do NOT move forward with a broken spec.

9. **Call the human gate owner.** Show them the three artifacts and ask: "Do you approve this proposal? Can we proceed with implementation?"

**Success looks like:**
- proposal.md is coherent and realistic
- design.md matches your baseline constraints
- tasks.md has 10–20 specific, measurable tasks (not 5, not 30)
- Human gate owner has signed off (not tentatively — actually approved)

**Common mistakes to avoid:**
- Spec is too vague ("Add resilience" — what does that mean?)
- Spec is too implementation-heavy ("Use Pydantic AI with a system_prompt decorator" — that's how, not what)
- Spec has tasks that are too big ("Build the agent" — break it into smaller pieces)
- Tasks don't have success conditions ("Create src/agent_core.py" — create it with what inside it?)

**If stuck:** Do NOT guess. Ask Role A or the gate owner. The cost of clarifying now is 10 minutes. The cost of building against a broken spec is 8 hours.

### End-of-Day 1 Checklist — Don't Leave Without This

- [ ] Preflight passed (change-id, branch, location, CI workflow)
- [ ] control-baseline.md exists and describes constraints clearly
- [ ] proposal.md, design.md, tasks.md all exist and are coherent
- [ ] Human gate owner has approved the proposal (in writing or on record)
- [ ] All team members have read the three spec artifacts
- [ ] No one has started coding yet (wait for approval first!)
- [ ] docs/ai-practice-log.md has been created (empty is fine; just exists)

**If any checkbox is unchecked?** The day is not done. Do not move to Day 2. Finish it.

---

## Day 2 - Core Implementation and Contract Conformance

### What You're Doing Today
**Goal:** Build the agent and its core tools so the happy-path scenario works end-to-end. Today is about **getting something working**, not about perfecting it. By day's end, you should be able to run the agent, pass it an input, and see a structured output.

**Time budget:** 4–6 hours total team time.

**Definition of success:** By end of Day 2, you have:
- A working agent that accepts input and returns a structured Decision (matches Pydantic model)
- One complete tool that the agent can call
- Core scenario runs without crashing
- Tests exist for both (even if minimal)

### Daily Preflight

Run the preflight checklist from Section 3. Should take 2 minutes.

### Critical Preparation — Before Implementation Starts

**STOP — Read this carefully.** Today you will run `/opsx-apply`, which tells Copilot to automatically edit multiple files in your repo. This is powerful but risky. You MUST:

1. Commit your current work (`git add . && git commit -m "Day 1 complete: spec approved"`)
2. Create a new branch for Day 2 work (`git checkout -b day2-implementation`)
3. Open the approved `tasks.md` from Day 1 and **print it out or keep it visible** — this is your roadmap

**Why?** If `/opsx-apply` makes a mistake, you can revert to the Day 1 commit and try again. Never apply changes to main.

### Phase 2a — Implement Core Agent (Day 2, Hours 0–2)

**What is this phase?** Role B uses Copilot's Agent Mode to automatically implement the first set of tasks from Day 1's tasks.md. Agent Mode is like having a very smart junior developer who reads files, makes edits, and runs tests — all without you typing.

**Who leads:** Role B
**Who supervises:** Role A
**Who validates:** Role E
**Time:** ~120 minutes

**Important terminology:**
- **Agent Mode:** Copilot runs autonomously, making multiple file edits and running commands. Supervision is YOUR job — you review every proposed change before accepting.
- **Plan Agent:** Before Agent Mode executes changes, it produces a written plan. You read the plan, ask questions, and approve it before execution starts.
- **Diff:** The line-by-line comparison showing what changed. You review diffs before accepting them.

**What to do:**

1. Open a Copilot Chat window in VS Code.
2. Paste the daily-copilot-context.md content.
3. Say this to Copilot:

```
I need to implement the first 5 tasks from my approved Day 1 spec.
Before you write any code, produce a structured implementation plan with:
1. Assumptions (what's already in place, what we're building)
2. File inventory (which files will be created/modified, what each contains)
3. Ordered sequence of changes (step 1, step 2, etc.)
4. Verification steps after each major change

Reference: openspec/changes/<change-id>/tasks.md (paste the first 5 tasks here)
```

4. Review Copilot's plan. Ask yourself:
   - Does it make sense?
   - Does it follow the tasks.md order?
   - Are there assumptions you disagree with?
   - Are there files being modified that shouldn't be (like docs/ or test files)?

**If the plan is bad:** Ask Copilot to revise before it touches any code. E.g., "Your plan modifies config.yaml without approval. Remove that step."

**If the plan looks good:** Say "Proceed with the plan" and Copilot will start making changes.

5. **As Copilot makes changes,** review every proposed file edit:
   - Does the code match the plan step?
   - Are there lines that look wrong or incomplete?
   - Does the code reference undefined variables?

**If a diff looks wrong:** Say "Stop. I disagree with lines X–Y in src/agent_core.py. Here's why..." and Copilot will fix it.

**If all diffs look good:** Accept each one.

6. After Copilot finishes, run:

```powershell
pytest -q
```

**What should happen?** Tests pass (or at least you see a clear error message, not a crash).

**If tests fail:**
- Read the error. Is it a real problem or a missing import?
- If missing import: Run `python -m pytest tests/ --collect-only` to see what tests exist. Are there gaps?
- If real problem: Ask Role A if this is a spec violation or an implementation detail. If spec violation, document it in docs/ai-practice-log.md. If implementation detail, ask Copilot to fix it.

**Success looks like:**
- src/agent_core.py exists and has an Agent class
- src/main.py exists and has a FastAPI app
- src/models/decision.py matches Day 1 spec
- pytest -q returns mostly green (0–2 failures are OK)
- Commit this work (`git add . && git commit -m "Day 2: core agent implementation"`)

**Common mistakes:**
- Skipping the plan review — just letting Copilot code
- Accepting diffs without reading them
- Not running tests until the end (run often, catch issues early)
- Trying to implement all tasks at once (do 5 tasks, validate, commit, then do the next 5)

**If stuck:** Call Role A. Implementation questions are architecture questions in disguise.

### Phase 2b — Test the Happy Path (Day 2, Hours 2–3.5)

**What is this phase?** Role D writes a minimal test that proves the core scenario works: input ? agent ? structured output.

**Who leads:** Role D
**Who reviews:** Role B
**Time:** ~90 minutes

**What to do:**

1. Open `tests/test_agent.py` (create it if it doesn't exist).
2. Write a simple test:

```python
def test_core_scenario():
    """Test that agent accepts input and returns structured Decision."""
    deps = create_dependencies()  # from your implementation
    agent = create_agent()        # from your implementation

    result = agent.run_sync("Sample input", deps=deps)

    assert isinstance(result, Decision), "Result should be a Decision"
    assert result.recommendation in ["go", "hold", "escalate"], "Recommendation should be valid"
    assert result.rationale, "Rationale should not be empty"
```

3. Run:

```powershell
pytest tests/test_agent.py -v
```

**What should happen?** Test passes or gives you a clear error.

**If test fails:**
- Read the error carefully. Is it a schema mismatch? Import error? Logic error?
- If schema mismatch: Ask Role A if this violates the spec or if implementation needs adjustment.
- If import error: Check that the file you imported from actually exists.
- If logic error: Debug with Role B.

**Success looks like:**
- Test passes (green checkmark)
- You can run the agent interactively and see it return structured output
- Commit this work (`git add . && git commit -m "Day 2: happy-path test"`)

### Phase 2c — Validate No Contract Drift (Day 2, Hours 3.5–5)

**What is this phase?** Role A does a quick review to ensure the implementation matches the design.md from Day 1. This is called a **contract check** — did we build what we said we'd build?

**Who does this:** Role A
**Time:** ~90 minutes

**What to do:**

1. Open `openspec/changes/<change-id>/design.md`. Find the section that describes:
   - What the Decision model should contain (fields, types)
   - What guardrails should exist (input validation, output validation, etc.)
   - What the agent's system prompt should say

2. Check the implementation:
   - Open `src/models/decision.py`. Does it match design.md? (Same fields? Same types?)
   - Open `src/agent_core.py`. Is there a system_prompt? Does it match design.md intent?
   - Open `src/guardrails/` (if it exists). Are guardrails mentioned in design.md implemented?

3. Create a checklist and mark each item:

| Item | Spec Says | Code Does | Match? |
|---|---|---|---|
| Decision fields | (list from design.md) | (list from decision.py) | ? |
| System prompt | (copy from design.md) | (copy from agent_core.py) | ? |
| Input validation | (from design.md) | (check if implemented) | ? |

4. **If there's a mismatch:** Document it. Is this a spec problem or an implementation problem? Talk to Role B and the gate owner. Do NOT ignore it.

5. **If everything matches:** Good! Move to Day 3.

**Success looks like:**
- Implementation matches design.md
- Any deviations are documented and approved
- Commit this work (`git add . && git commit -m "Day 2: contract validation"`)

### End-of-Day 2 Checklist — Don't Leave Without This

- [ ] Preflight passed
- [ ] Day 1 spec (proposal/design/tasks.md) is approved
- [ ] Core agent implementation is complete (src/agent_core.py, src/main.py, src/models/)
- [ ] Happy-path test passes (agent accepts input, returns Decision)
- [ ] Implementation matches design.md (no unauthorized deviations)
- [ ] All changes are committed to day2-implementation branch
- [ ] No UNRESOLVED deviations from design.md (if there are any, they're documented and approved)

**If any checkbox is unchecked?** Don't move to Day 3. Finish it.

---

## Day 3 - Resilience Completion and Test Depth

### What You're Doing Today
**Goal:** Finish the agent implementation (all tools, all guardrails) and prove it works under both success AND failure conditions. Today is about making the system reliable, not just functional.

**Time budget:** 4–6 hours total team time.

**Definition of success:** By end of Day 3, you have:
- All tools from Day 1 tasks.md are implemented
- Guardrails (input validation, output validation, error handling) are in place
- Tests cover happy path (works) AND failure paths (breaks safely)
- 70%+ test coverage on agent tools and decision logic

### Daily Preflight

Run the preflight checklist from Section 3. Should take 2 minutes.

### Phase 3a — Complete Tools and Guardrails (Day 3, Hours 0–2.5)

**What is this phase?** Role C and Role B implement the remaining tools from tasks.md and add protective guardrails around the agent (input validation, output validation, error handling).

**Who leads:** Role C (resilience), Role B (implementation)
**Who supervises:** Role A
**Time:** ~150 minutes

**Important terminology:**
- **Tool:** A function the agent can call. E.g., "fetch security issues," "lookup CVE," "read test logs."
- **Guardrail:** A protective layer. Input validation = "reject bad inputs before agent sees them." Output validation = "reject bad outputs before returning them."
- **Fallback:** When something fails, return a safe, structured response instead of crashing.

**What to do:**

1. Review Day 1 tasks.md. Count how many tools need to exist. List them:
   - Tool 1: [name]
   - Tool 2: [name]
   - ...

2. Check `src/agent_core.py`. For each tool in the list:
   - Is it registered with `@agent.tool` or `@agent.tool_plain`?
   - Does it have a docstring explaining what it does and when to use it?
   - Does it handle errors gracefully (return error envelope, not crash)?

**If a tool is missing:** Ask Role B or Copilot to implement it. Reference the tasks.md description and the design.md guardrail policy.

3. Check for guardrails. Open `src/guardrails/pipeline.py` (or create it). Verify:
   - [ ] Input validation: Does the code reject invalid inputs before calling the agent?
   - [ ] Output validation: Does the code reject invalid outputs before returning?
   - [ ] Error handling: Does the code return a fallback Decision if a tool fails?
   - [ ] PII redaction: Are sensitive patterns stripped from outputs?

**If any guardrail is missing:** Ask Role C to implement it. Reference design.md guardrail policy.

4. Run:

```powershell
pytest tests/ -v --cov=src
```

**What should this show?**
- Test count: should see 10+ tests (happy path + failure paths)
- Coverage: should see 60%+ coverage on src/
- Failures: should see 0–2 failures (some failure-path tests intentionally fail to prove fallback works)

**If coverage is low (<60%):** Role D needs to write more tests. See Phase 3b.

**Success looks like:**
- All tools are implemented
- Guardrails are in place
- Test coverage is rising (aim for 70%+)
- Commit this work (`git add . && git commit -m "Day 3: tools and guardrails complete"`)

### Phase 3b — Test Failure Paths (Day 3, Hours 2.5–5)

**What is this phase?** Role D writes tests that prove the agent fails gracefully. These tests intentionally break things (timeout a tool, return garbage data, etc.) and verify the fallback works.

**Who leads:** Role D
**Time:** ~150 minutes

**Important terminology:**
- **Happy path test:** Input is valid, tool succeeds, agent returns good output.
- **Failure path test:** Input is valid, tool fails (timeout, error, bad data), agent returns fallback output.
- **Guardrail test:** Invalid input is rejected before agent sees it; invalid output is rejected before returning.

**What to do:**

1. Open `tests/test_guardrails.py` (create if it doesn't exist).

2. Write these test categories:

```python
# Test 1: Input validation
def test_input_validation_rejects_empty_input():
    """Verify empty input is rejected before agent is called."""
    result = validate_input("")
    assert result.is_valid == False
    assert result.error is not None

# Test 2: Tool failure
def test_tool_failure_returns_fallback():
    """Verify agent returns fallback when tool times out."""
    deps = create_dependencies()
    deps.security_db.timeout = True  # Force timeout

    result = agent.run_sync("Valid input", deps=deps)

    assert isinstance(result, Decision)
    assert result.recommendation == "escalate"  # Safe default
    assert "tool failure" in result.rationale.lower()

# Test 3: Output validation
def test_output_validation_rejects_invalid_output():
    """Verify invalid output is rejected."""
    invalid_output = {"recommendation": "invalid_value"}
    result = validate_output(invalid_output)
    assert result.is_valid == False

# Test 4: Partial data
def test_partial_data_returns_valid_decision():
    """Verify agent returns valid decision even with partial data."""
    deps = create_dependencies()
    deps.security_db.data = {}  # Empty, no security data

    result = agent.run_sync("Valid input", deps=deps)

    assert isinstance(result, Decision)
    assert result.recommendation in ["go", "hold", "escalate"]  # Must be valid
```

3. Run:

```powershell
pytest tests/test_guardrails.py -v
```

**What should happen?** Most tests pass. Some may fail — that's OK. Failures mean we need to improve guardrails.

**If test_tool_failure_returns_fallback fails:** It means the guardrail doesn't have a fallback yet. Ask Role C to add one.

4. Keep writing tests until you have:
   - [ ] At least 3 happy-path tests
   - [ ] At least 3 failure-path tests
   - [ ] At least 2 guardrail tests
   - [ ] Coverage =70% on src/agent_core.py

5. Commit this work (`git add . && git commit -m "Day 3: failure-path tests"`)

**Success looks like:**
- Coverage is 70%+
- Tests include both success and failure paths
- All safety guardrails have tests
- Commit complete

### End-of-Day 3 Checklist — Don't Leave Without This

- [ ] Preflight passed
- [ ] All tools from tasks.md are implemented (check src/agent_core.py)
- [ ] Guardrails are in place (input validation, output validation, error handling, PII redaction)
- [ ] Test coverage is 70%+ (`pytest --cov` shows 70+%)
- [ ] Tests cover happy path, failure path, and guardrails (at least 8–10 tests)
- [ ] pytest -q passes with minimal failures
- [ ] Implementation matches design.md (no unauthorized deviations)
- [ ] All changes committed to day3-implementation branch

**If any checkbox is unchecked?** Don't move to Day 4. Finish it.

---

## Day 4 - RAPID Evidence and Go/No-Go Readiness

### What You're Doing Today
**Goal:** Package your evidence (code, tests, risks, decisions) into FedEx governance artifacts and make a **go/no-go decision** — should this ship to production or not? This is where you prove your work is safe and complete.

**Time budget:** 3–4 hours total team time.

**Definition of success:** By end of Day 4, you have:
- rapid-peer-review.md — completed peer review artifact with 6 RAPID criteria addressed
- go-no-go-checklist.md — completed decision document with evidence-backed recommendation
- rubric-evidence-map.md — traceable links from all 6 rubric categories to proof files
- ai-practice-log.md — examples of where you accepted/rejected Copilot output and why

### Daily Preflight

Run the preflight checklist from Section 3. Should take 2 minutes.

### Phase 4a — Complete RAPID Peer Review (Day 4, Hours 0–1.5)

**What is this phase?** Role D completes the rapid-peer-review.md artifact. This is FedEx's **peer review gate** (ITC.009) — the checkpoint before release where humans verify the code is safe, complete, and follows architecture.

**Who leads:** Role D
**Who provides evidence:** Roles A, B, C, E
**Time:** ~90 minutes

**Important terminology:**
- **RAPID:** FedEx's governance framework. ITC.009 is peer review. ITC.004 is go/no-go.
- **Criteria:** 6 things that MUST be true for a peer review to pass: modified files inventory, author ID, reviewer ID, InfoSec alignment, architecture alignment, docs adequacy, scope compliance.
- **Evidence:** Specific proof. Not "code is clean" (assertion). But "all 47 modified files are in src/ and tests/; git log shows author and reviewer; security scan found 0 critical CVEs" (evidence).

**What to do:**

1. Open `docs/rapid-peer-review.md`.

2. Fill in each of the 6 criteria:

| Criterion | What to Do | Example Evidence |
|---|---|---|
| **1. Modified files inventory** | List every file you created or changed. Group by directory (src/, tests/, docs/). | src/agent_core.py, src/models/decision.py, tests/test_agent.py, ... |
| **2. Author & reviewer ID** | Who wrote the code? Who reviewed it? | Author: Alice (Role B). Reviewer: Bob (Role A). Review date: June 5. |
| **3. InfoSec alignment** | Are there secrets in the code? Are tool calls validated? | ? No secrets found (use .env.example). ? Tool calls validated in guardrails/pipeline.py. |
| **4. Ref Architecture alignment** | Does the code match design.md? | ? Agent matches design. ? Guardrails match policy. See src/agent_core.py lines 45–67. |
| **5. Documentation adequacy** | Are there comments? Is behavior clear? | ? Tools have docstrings (src/agent_core.py). ? Guardrails are documented (docs/design.md). |
| **6. Behavioral scope compliance** | Does code do ONLY what tasks.md said? No side quests? | ? 15/15 tasks from tasks.md are implemented. No extra features. |

3. For each criterion, provide SPECIFIC evidence:
   - Not: "Code looks good"
   - But: "Ran `grep -r 'api_key' src/` and found 0 matches. API keys are in .env, not code."

4. Write a **summary recommendation** at the bottom:
   - **Approved** = All 6 criteria pass; ship it.
   - **Approved with conditions** = 5/6 criteria pass; 1 criterion has minor issues (document the issue and fix).
   - **Not approved** = 2+ criteria fail; stop; fix issues before returning.

5. Have the human gate owner sign off. (Just a confirmation is fine: "Reviewed by [Name], Date.")

**Success looks like:**
- All 6 criteria are filled with specific evidence
- Recommendation is clear and justified
- Gate owner has reviewed
- Commit this work (`git add . && git commit -m "Day 4: peer review complete"`)

### Phase 4b — Complete Go/No-Go Checklist (Day 4, Hours 1.5–3)

**What is this phase?** Role D completes the go-no-go-checklist.md artifact. This is FedEx's **release decision gate** (ITC.004) — the final decision document that says "yes, ship" or "no, hold."

**Who leads:** Role D
**Who provides evidence:** Roles A, B, C, E
**Time:** ~90 minutes

**What to do:**

1. Open `docs/go-no-go-checklist.md`.

2. Fill in each section:

| Section | What to Include | Example |
|---|---|---|
| **Requirements documented** | Does your proposal.md describe the requirement? ? Yes | ? Requirement: "Agent returns go/hold/escalate recommendation." See proposal.md line 12. |
| **Code review complete** | Have you completed rapid-peer-review.md? ? Yes | ? Peer review complete. 6/6 criteria pass. See docs/rapid-peer-review.md. |
| **Test results summary** | How many tests pass? Coverage? | ? 18 tests pass, 1 test skipped (known issue). Coverage: 72%. See pytest output. |
| **Outstanding issues** | Are there known bugs? Incomplete features? | ? 1 known issue: timeout on slow security DB (mitigation: escalate decision). Documented in docs/ai-practice-log.md. |
| **Backout plan** | If this ships and breaks, how do you roll back? | ? Rollback: `git revert <commit>`. Rollback time: 5 min. Risk: none (agent is advisory, not operational). |
| **Decision & rationale** | Go, no-go, or go-with-conditions? Why? | ? **Go with conditions:** Agent is functionally complete, tests pass, no critical issues. Condition: monitor security DB timeout; escalate if threshold exceeded. |

3. For EVERY row, provide SPECIFIC evidence:
   - Not: "Tests look good"
   - But: "18 tests pass (16 success, 2 controlled failures for guardrail proof). Coverage: 72%. Command: `pytest -v --cov`"

4. Write the final decision:
   - **Go** = All criteria pass; no known issues; ship it immediately.
   - **Go with conditions** = Criteria pass; 1–2 minor issues; ship, but monitor these things.
   - **No-go** = Criteria don't pass; unresolved critical issues; do not ship.

5. Have the human gate owner sign and date the decision.

**Success looks like:**
- All 6 sections are filled with specific evidence
- Decision is explicit (go, go-with-conditions, or no-go)
- Any conditions are specific and actionable
- Gate owner has signed
- Commit this work (`git add . && git commit -m "Day 4: go-no-go decision"`)

### Phase 4c — Evidence Traceability Map (Day 4, Hours 3–3.5)

**What is this phase?** Role A and D complete rubric-evidence-map.md, which links every rubric category to the files that prove you completed it.

**Who leads:** Roles A & D
**Time:** ~30 minutes

**What to do:**

1. Open `docs/rubric-evidence-map.md`.

2. For each of the 6 rubric categories, fill in:

| Category | Evidence Files | Reviewer Check |
|---|---|---|
| **1. Functionality** | src/agent_core.py, tests/test_agent.py, docs/demo-script.md | ? Agent runs end-to-end? Yes (lines 45–67). ? Output structured? Yes (Decision model, src/models/decision.py). |
| **2. Spec Design** | openspec/changes/<change-id>/proposal.md, design.md, tasks.md, openspec/specs/* | ? Proposal coherent? Yes (problem stated clearly). ? Tasks match work? Yes (15/15 tasks implemented). |
| **3. Engineering Quality** | src/guardrails/pipeline.py, tests/test_guardrails.py, pytest --cov output | ? Tools tested? Yes (src/agent_core.py tools have 78% coverage). ? Error handling? Yes (fallback in pipeline.py). |
| **4. RAPID Controls** | docs/rapid-peer-review.md, docs/go-no-go-checklist.md | ? Peer review complete? Yes (6/6 criteria pass). ? Go-no-go signed? Yes (dated, approved). |
| **5. AI Practice** | .github/copilot-instructions.md, git log (commits), docs/ai-practice-log.md | ? Copilot rules project-specific? Yes (references Pydantic, FastAPI, pytest). ? Iteration visible? Yes (git log shows 3 proposal iterations). |
| **6. Demo & Communication** | docs/demo-script.md, docs/rubric-evidence-map.md | ? Demo 3–5 min? Yes (5:00 total). ? Design choices explained? Yes (architecture narrative, lines 12–35). |

3. For EVERY evidence file, provide the specific line numbers or sections where the proof is.

**Success looks like:**
- All 6 categories have evidence files listed
- Reviewer checks are filled with specific line numbers
- Commit this work (`git add . && git commit -m "Day 4: evidence map complete"`)

### End-of-Day 4 Checklist — Don't Leave Without This

- [ ] Preflight passed
- [ ] rapid-peer-review.md is complete with 6 criteria addressed and specific evidence
- [ ] go-no-go-checklist.md is complete with decision and rationale
- [ ] rubric-evidence-map.md is complete with evidence files and line numbers
- [ ] ai-practice-log.md has at least 2 examples of Copilot feedback (accepted and rejected)
- [ ] All gate decisions have been reviewed and signed by human gate owner
- [ ] No "TBD" or placeholder text remains in any RAPID artifact
- [ ] All changes committed

**If any checkbox is unchecked?** Don't move to Day 5. Finish it.

---

## Day 5 - Verify, Archive, and Demo Delivery

### What You're Doing Today
**Goal:** Finalize the specification (archive), prove everything works in production-like conditions, and deliver a rehearsed 3–5 minute presentation to stakeholders.

**Time budget:** 3–5 hours total team time.

**Definition of success:** By end of Day 5, you have:
- OpenSpec lifecycle complete and archived
- Demo script written, rehearsed, and timed
- All team members can explain design choices and tradeoffs
- Fallback plan tested and documented

### Daily Preflight

Run the preflight checklist from Section 3. Should take 2 minutes.

### Phase 5a — Verify Implementation and Archive (Day 5, Hours 0–1.5)

**What is this phase?** Role A runs OpenSpec verify and archive commands to formally confirm the implementation satisfies the proposal from Day 1 and to finalize the spec for the project record.

**Who leads:** Role A
**Who provides evidence:** Roles B, C, D, E
**Time:** ~90 minutes

**Important terminology:**
- **Verify:** Check that every requirement in proposal.md is satisfied by the implementation.
- **Archive:** Finalize the spec and move it to openspec/specs/ so it becomes the official record of what was built.

**What to do:**

1. Open a Copilot Chat and paste daily-copilot-context.md.

2. Run:

```text
/opsx-verify
```

Copilot will examine the implementation against the Day 1 proposal. It will generate a verification report showing:
- Which tasks are complete
- Which tests pass
- Any deviations from the original proposal

3. Review the verification report:
   - Does it match reality? (Are all tasks actually done?)
   - Are there any critical deviations? (Did you build something not in the spec?)
   - Are there unresolved risks? (Things not implemented but in the proposal?)

**If there are critical deviations:** Talk to Role A and the gate owner. Document them in docs/ai-practice-log.md as "deviations accepted" or "deviations to fix."

**If everything matches:** Proceed to archive.

4. Run:

```text
/opsx-archive
```

Copilot will move the spec to openspec/specs/, marking it as complete and finalized.

5. Verify the archive:

```powershell
Get-ChildItem openspec/specs
Get-ChildItem openspec/changes/archive
```

Both should show your change-id. If yes, the spec is officially archived.

6. Commit this work:

```powershell
git add .
git commit -m "Day 5: verification and archive complete"
```

**Success looks like:**
- Verification passes (0 blocking deviations)
- Archive succeeds (folders exist in openspec/specs and openspec/changes/archive)
- Commit is clean

### Phase 5b — Build the Demo Script (Day 5, Hours 1.5–3)

**What is this phase?** Role F builds the 3–5 minute demo narrative. This is the story you tell stakeholders: problem ? approach ? proof ? outcome.

**Who leads:** Role F
**Time:** ~90 minutes

**Important terminology:**
- **Narrative:** The story. "We solved X by doing Y and here's the proof."
- **Claim-to-evidence mapping:** Every claim has proof. Not "the agent is resilient" but "the agent is resilient — see lines 45–67 in pipeline.py where we handle tool failures."
- **Fallback path:** Plan B if the live demo crashes.

**What to do:**

1. Open `docs/demo-script.md`.

2. Fill in these sections:

| Section | Time | Content | Example |
|---|---|---|---|
| **Context (Problem)** | 0:00–0:30 | Why does this matter? What problem are we solving? | "FedEx releases rely on binary test signals. We built an agent that synthesizes risk data to recommend go/hold/escalate." |
| **Live Demo** | 0:30–2:30 | Run the agent on a real input. Show the output. | "Watch as we pass a code update with 2 flagged CVEs. The agent reads security data, ranks risks, and recommends hold." |
| **Design Choices** | 2:30–3:30 | Why did you make specific decisions? What tradeoffs? | "We chose to escalate when data conflicts rather than guess, prioritizing safety over automation." |
| **Outcome & Future** | 3:30–4:30 | What did you deliver? What would you do next? | "We delivered a functioning advisory agent. Next, we'd integrate live security feeds and add cost analysis." |
| **Fallback Path** | (offline) | If live demo fails, what do you show instead? | "We have a recorded demo video and test output screenshots in the backup folder." |

3. For the **live demo section**, create a step-by-step run order:

```
1. Start the agent: uvicorn src.main:app --reload
2. Go to http://127.0.0.1:8000/docs
3. Test endpoint: POST /v1/query with body: {"update": "code change with 2 CVEs"}
4. Show the response: Decision model with "hold" recommendation
5. Explain the rationale: "CVEs require review before release"
```

4. Rehearse the demo:
   - [ ] Can you explain the problem in 30 seconds?
   - [ ] Can you run the live demo without errors?
   - [ ] Can you explain design choices in 60 seconds?
   - [ ] Can you fit it all in 5 minutes (with buffer)?
   - [ ] Can you execute the fallback if live demo fails?

5. Time yourself. If you're over 5 minutes, cut or speed up.

6. Commit:

```powershell
git add docs/demo-script.md
git commit -m "Day 5: demo script rehearsed and timed"
```

**Success looks like:**
- Demo script is written and timed (under 5 minutes)
- Live demo runs without errors
- Fallback path is documented
- Team has rehearsed at least once

### Phase 5c — Final Validation and Presentation Prep (Day 5, Hours 3–5)

**What is this phase?** Team does final checks before presenting, prepares Q&A answers, and rehearses the full presentation.

**Who leads:** Role F (presentation), all roles (Q&A)
**Time:** ~120 minutes

**What to do:**

1. **Final validation checklist:**

```powershell
# Ensure everything works
pytest -q                           # Tests pass?
uvicorn src.main:app --reload       # App starts without error?
Get-ChildItem openspec/specs        # Spec is archived?
```

All should be green. If not, fix before presenting.

2. **Q&A preparation:** Expect the gate owner to ask:

| Question | Your Answer Should Include |
|---|---|
| "Why this architecture?" | Reference design.md decisions. Explain tradeoffs. |
| "What would you do differently?" | Honest reflection. See demo-script.md "Future" section. |
| "How did Copilot help?" | Specific examples from ai-practice-log.md (accepted suggestions, rejected suggestions). |
| "What's the biggest risk?" | Reference go-no-go-checklist.md "outstanding issues." Have mitigation ready. |
| "Can you run it now?" | Yes — demo is rehearsed and tested. |

3. **Presentation run-through:**
   - [ ] Role F presents the context and narrative (2:00)
   - [ ] Role B or C runs the live demo (2:00)
   - [ ] Role A explains design choices (1:00)
   - [ ] All roles can answer Q&A (fallback: defer to gate owner)
   - [ ] Total time: < 5:00

4. **Rehearse at least twice.** Time it both times. If you're under 5 minutes on both rehearsals, you're ready.

5. **Prepare fallback media:**
   - [ ] Screenshot of successful agent output (PNG or PDF)
   - [ ] Test output showing all tests passing (copy-paste from pytest -v)
   - [ ] demo-script.md printed or saved as PDF

6. **Final commit:**

```powershell
git add .
git commit -m "Day 5: final validation and demo prep complete"
git checkout main
git merge day5-implementation
```

**Success looks like:**
- Tests pass locally
- App starts without error
- Demo runs without crashing (or fallback works)
- Team has rehearsed at least twice
- All changes merged to main

### End-of-Day 5 Checklist — Don't Leave Without This

- [ ] Preflight passed
- [ ] /opsx-verify ran successfully (0 blocking deviations)
- [ ] /opsx-archive completed (specs are in openspec/specs/)
- [ ] demo-script.md is written, rehearsed, and timed (< 5:00)
- [ ] Live demo runs without crashing (or fallback works)
- [ ] Team can answer all Q&A questions
- [ ] All tests pass locally (pytest -q returns 0 failures)
- [ ] App starts without error (uvicorn runs)
- [ ] All code merged to main
- [ ] Gate owner has approved and signed everything
- [ ] Fallback media (screenshots, logs) is prepared

**If any checkbox is unchecked?** Don't present. Finish it.

---

## 6) Daily Standup and Handoff Protocol

**What is a standup?** A 15–20 minute meeting at the start of each day where each role shares:
- What they completed yesterday (with proof files)
- What they'll work on today (and for how long)
- Any blockers waiting for human decisions

**Why it matters:** Without standups, roles work in silos and miss critical dependencies. E.g., Role B can't implement unless Role A's spec is approved. Role D can't test unless Role B's code exists.

**Daily standup agenda (15 min):**

| Role | Report | Evidence Files | Time |
|---|---|---|---|
| **Role A** | "Spec is locked? Approved? Tasks clear?" | proposal.md, design.md, tasks.md | 2 min |
| **Role B** | "Core implementation done? Tests passing?" | src/agent_core.py, pytest output | 2 min |
| **Role C** | "Guardrails added? Fallbacks working?" | src/guardrails/pipeline.py, test output | 2 min |
| **Role D** | "Test coverage? Evidence checklist?" | pytest --cov output, test file list | 2 min |
| **Role E** | "CI passing? Runtime working?" | .github/workflows/ci.yml, uvicorn output | 2 min |
| **Role F** | "Demo script ready? Team ready?" | docs/demo-script.md, rehearsal notes | 2 min |
| **Gate owner** | "Any blockers? Approvals ready?" | RAPID docs, go/no-go decision | 1 min |

**Sample standup report (Role B, Day 2 morning):**

"Yesterday: Implemented core agent with 3 tools. Code is in src/agent_core.py. Locally, 15 tests pass. One tool has a timeout issue. Today: I'm fixing the timeout and adding one more tool (3 hours). Then Role D will test it. Blocker: Role A needs to confirm the timeout behavior is spec-compliant. Can you review design.md line 45?"

**Handoff checklist — every role must fill this before passing work to the next role:**

| Item | Role Responsibility | Example |
|---|---|---|
| **What changed?** | List the files you created or modified. | "Created src/agent_core.py. Modified src/models/decision.py (added reasoning field)." |
| **What was validated?** | What proof do you have that this works? | "Ran pytest. 18 tests pass. Coverage 72%." |
| **What remains risky?** | What didn't work? What's still unclear? | "Tool timeout on slow DB. Mitigation: escalate recommendation if timeout occurs." |
| **Evidence files?** | Where can the next role find proof? | "See src/guardrails/pipeline.py (lines 45–67) and docs/ai-practice-log.md (timeout scenario)." |
| **Next role owner?** | Who does this next? | "Next: Role D (testing). Role D: see Phase 3b in Capstone_Playbook.md." |

**Sample handoff (Role B to Role D, Day 2 afternoon):**

```
## Handoff: Role B ? Role D (Day 2, 3:00 PM)

**What changed:**
- Created src/agent_core.py (160 lines, 3 tools registered)
- Created tests/test_agent.py (basic happy-path test)
- Modified src/models/decision.py (added reasoning field to match design.md)

**What was validated:**
- Happy-path test passes (input ? agent ? Decision output)
- Locally: pytest 18/18 pass
- No schema violations found

**What remains risky:**
- Tool #2 timeout on slow security database (mitigated by escalate fallback)
- Tool #3 needs integration test (Role D's job)

**Evidence files:**
- Code: src/agent_core.py, src/models/decision.py
- Tests: tests/test_agent.py
- Proof: git log shows all 3 commits
- Risks logged: docs/ai-practice-log.md (timeout scenario, line 34)

**Next role owner:**
Role D. Start Phase 3b (write failure-path tests). See Capstone_Playbook.md section Day 3, Phase 3b.
```

---

## 7) Final Cross-Day Checklist

**What is this?** A master checklist that confirms all 5 days of work are complete, all artifacts exist, and nothing is missing. Think of it as your final pre-flight inspection before presenting to stakeholders.

**When to use?** At the end of Day 5, before the demo presentation. If any checkbox is unchecked, you're not ready.

**Master checklist:**

| Day | Checkpoint | Success Criteria | Evidence File(s) | Verified? |
|---|---|---|---|---|
| **Day 1** | Spec is locked and approved | proposal.md + design.md + tasks.md exist; gate owner signed | openspec/changes/<change-id>/ | ? |
| **Day 1** | Measurable tasks exist | tasks.md has 10+ atomic tasks with success criteria | openspec/changes/<change-id>/tasks.md | ? |
| **Day 1** | Preflight passing | All 4 preflight checks are green | git log, branch check, .github/workflows/ | ? |
| **Day 2** | Core implementation runs | src/agent_core.py, src/main.py, src/models/ exist | pytest -q (no crashes) | ? |
| **Day 2** | Happy-path test passes | tests/test_agent.py runs and passes | pytest tests/test_agent.py -v | ? |
| **Day 2** | Contract validation passed | Implementation matches design.md (no unauthorized deviations) | docs/ai-practice-log.md (deviations logged if any) | ? |
| **Day 3** | All tools implemented | All tools from tasks.md are registered in src/agent_core.py | src/agent_core.py (count @agent.tool decorators) | ? |
| **Day 3** | Guardrails in place | Input validation + output validation + error handling + PII redaction exist | src/guardrails/pipeline.py (or equivalent) | ? |
| **Day 3** | Happy-path tests pass | At least 3 happy-path tests (success scenarios) | pytest -v (count passing tests) | ? |
| **Day 3** | Failure-path tests pass | At least 3 failure-path tests (tool timeouts, bad data, fallback) | pytest -v (count passing tests) | ? |
| **Day 3** | Test coverage =70% | pytest --cov shows 70%+ coverage on src/ | pytest --cov=src | ? |
| **Day 4** | Peer review complete | rapid-peer-review.md filled (6 criteria + evidence + recommendation) | docs/rapid-peer-review.md | ? |
| **Day 4** | Go/no-go signed | go-no-go-checklist.md filled (6 sections + evidence + decision signed) | docs/go-no-go-checklist.md (signed by gate owner) | ? |
| **Day 4** | Evidence map complete | rubric-evidence-map.md filled (6 rubric categories + evidence files + line numbers) | docs/rubric-evidence-map.md | ? |
| **Day 4** | AI practice logged | ai-practice-log.md has 2+ examples (Copilot accepted/rejected with rationale) | docs/ai-practice-log.md | ? |
| **Day 5** | Spec verified | /opsx-verify ran with 0 blocking deviations | openspec/changes/<change-id>/verification.md | ? |
| **Day 5** | Spec archived | /opsx-archive completed; spec in openspec/specs/ | Get-ChildItem openspec/specs/ | ? |
| **Day 5** | Demo script written | docs/demo-script.md filled (context, live demo, design choices, outcome, fallback) | docs/demo-script.md | ? |
| **Day 5** | Demo timed and rehearsed | Demo runs in < 5:00; team rehearsed at least 2x | Rehearsal notes (spreadsheet or markdown) | ? |
| **Day 5** | Live demo works or fallback ready | Agent runs without crashing (or fallback screenshots/logs prepared) | uvicorn start (no errors) | ? |
| **Day 5** | All code merged to main | Implementation branch merged to main; main is clean | git log main (shows merge commit) | ? |

**How to verify each checkpoint:**

1. **Day 1 Spec locked:** Open openspec/changes/<change-id>/proposal.md. Does it read like a complete problem statement? Can someone else read it and understand what you're building? ? Yes = checked.

2. **Day 2 Core implementation runs:** Run `pytest -q` and `uvicorn src.main:app --reload`. Do both complete without crashes? ? Yes = checked.

3. **Day 3 Test coverage =70%:** Run `pytest -q --cov=src --cov-report=term-missing`. Does the report show 70+%? ? Yes = checked.

4. **Day 4 Go/no-go signed:** Open docs/go-no-go-checklist.md. Is there a signature line with date? Is the recommendation explicit (go, no-go, go-with-conditions)? ? Yes = checked.

5. **Day 5 Demo timed:** Rehearse the full demo from docs/demo-script.md. Use a stopwatch. Is it < 5:00 including transitions? ? Yes = checked.

**If any checkbox is unchecked:**

| Unchecked Item | What to Do | Time to Fix |
|---|---|---|
| Day 1 spec not signed | Ask gate owner for approval. If approval blocked, ask why (unclear scope? feasibility concern?). | 30 min–2 hours |
| Day 2 tests failing | Run `pytest -v` and read the error. Is it a missing import? Logic bug? Talk to Role B. | 30 min–1 hour |
| Day 3 coverage <70% | Run `pytest --cov-report=term-missing`. It will list uncovered lines. Ask Role D to write tests for those lines. | 1–2 hours |
| Day 4 go/no-go unsigned | Talk to gate owner. Is there a blocker? An unresolved risk? Resolve it; then sign. | 30 min–2 hours |
| Day 5 demo doesn't run | Execute fallback path (show recorded demo or test logs). Ensure fallback is polished. | 1 hour |

**Success criteria — the team is capstone-ready if:**
- All 21 checkpoints are checked
- All tests pass (pytest -q returns 0 failures)
- All gate owners have signed artifacts
- Demo runs (live or fallback)
- All code is merged to main
- No "TBD" or placeholder text remains in any artifact

---



