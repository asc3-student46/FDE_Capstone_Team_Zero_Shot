# Role A Runbook - Architect and Designer

## Objective
Define and control technical contracts so implementation, testing, and demo evidence stay aligned to rubric requirements.

Role A welcome note:
Hello Role A. You are setting direction for the whole team, so clarity matters more than speed. Read each phase fully before acting, keep decisions traceable, and make sure every instruction leaves the next role with less ambiguity.

## Rubric ownership
- Primary: Category 2 Spec-Driven Design Quality
- Supporting: Category 4 RAPID Controls, Category 6 Demo and Communication

## Inputs you need
1. Scope expectations from team lead and human gate owner.
2. Existing scaffold under src, tests, openspec, docs.
3. Constraints in .github/copilot-instructions.md and AGENTS.md.

## Outputs you must deliver
1. Problem and scenario definition.
2. Agent and data flow design.
3. Schema and guardrail contracts.
4. Prompt contracts per agent and tool behavior.
5. Acceptance criteria used by Roles B, C, D, and E.

## Shared preflight (run once per work session)
1. Resolve active change id used in paths like openspec/changes/<change-id>/.
2. Create or append an evidence log entry before and after each phase.
3. Confirm branch and workspace root are correct before running OpenSpec commands.

Command purpose: Run this command to complete the required step for this phase and generate verifiable evidence before moving forward.
Run this command now:
```powershell
$changeId = Get-ChildItem openspec/changes -Directory | Sort-Object LastWriteTime -Descending | Select-Object -First 1 -ExpandProperty Name
Write-Host "Active change id: $changeId"
Get-Location
git branch --show-current
```

Expected result files:
1. openspec/changes/<change-id>/ (resolved from $changeId)
2. docs/ai-practice-log.md (updated during each phase)

Validate immediately: confirm $changeId is not empty and references the intended change folder.
If result is wrong: run /opsx-explore or /opsx-propose first to create a change, then rerun preflight.

## OpenSpec command map
1. /opsx-explore: inspect current behavior and identify gaps before writing specs.
2. /opsx-propose: generate proposal.md, design.md, tasks.md for a change.
3. /opsx-apply: execute approved tasks into source and test files.
4. /opsx-continue: resume apply after interruption or partial completion.
5. /opsx-verify: validate implementation against proposal and tasks.
6. /opsx-archive: merge finalized deltas into openspec/specs and archive the change.

## Phase-by-phase execution

How to use this runbook:
1. Read the phase coach note first.
2. Execute commands in order.
3. Validate outcomes immediately.
4. Log evidence and handoff notes before moving on.

### Phase 0 - Controls and context lock (Day 1)

Coach note:
This phase is your foundation. From planning calculations, this should take about 45 minutes total. If you rush here, every downstream role will inherit confusion.

- [ ] Review constraints in .github/copilot-instructions.md, .github/instructions/api.instructions.md, .github/instructions/testing.instructions.md, and AGENTS.md.
  Status: Not Started | Owner: ARCH | ETA: 20m | Notes: This is your control baseline.
  Why now: Guardrails must be loaded before generating spec artifacts.
  Command purpose: Run this command to complete the required step for this phase and generate verifiable evidence before moving forward.
  Run this command now:
  ```powershell
  openspec --version
  openspec init
  openspec config profile expanded
  ```
  Expected result files:
  1. openspec/config.yaml
  2. openspec/specs/ (directory)
  3. openspec/changes/ (directory)
  Validate immediately:
  ```powershell
  Get-ChildItem openspec
  ```
  Pass if: all three directories exist (config.yaml, specs/, changes/).
  Fail if: any directory is missing or config.yaml is empty.
  If result is wrong: rerun openspec init from repository root and reload VS Code.

- [ ] Define scenario statement in docs/demo-script.md and confirm baseline contracts in src/models/decision.py and src/models/tooling.py.
  Status: Not Started | Owner: ARCH | ETA: 25m | Notes: Keep scenario to problem plus expected outcome.
  Why now: Proposal scope must anchor to one clear scenario.
  Command purpose: Run this command to complete the required step for this phase and generate verifiable evidence before moving forward.
  Run this command now:
  ```powershell
  pytest -q
  ```
  Expected result files:
  1. docs/demo-script.md
  2. docs/ai-practice-log.md (optional checkpoint entry)
  Validate immediately: Confirm scenario text has explicit in-scope and out-of-scope language.
  If result is wrong: rewrite scenario to remove implementation details and keep business outcome first.

  Prompt purpose: This prompt turns the current phase objective into concrete output with file-aware guidance. We use it here to reduce ambiguity, keep work aligned to specs and rubric expectations, and produce evidence-ready artifacts before handoff.

  Copilot prompt for this phase:
  ```
  You are an expert Solutions Architect specializing in specification-driven design and AI system contracts.
  Your task is to review and lock the control baseline that governs all downstream implementation. Here is your context:

  CONSTRAINT FILES:
  [Paste content of .github/copilot-instructions.md, .github/instructions/api.instructions.md, .github/instructions/testing.instructions.md, and AGENTS.md]

  BASELINE MODELS:
  [Paste content of src/models/decision.py and src/models/tooling.py]

  TEAM SCOPE:
  [Describe team size, availability, and demo time constraints]

  Your task: Review and document the control baseline:
  1. Identify what control constraints are already in place
  2. Note any conflicts between constraints and baseline models
  3. Define what the scenario statement should cover (problem, scope, expected outcome)
  4. List any constraints that require specification design decisions

  Generate:
  - A controls summary (2-3 sentences)
  - A scenario statement for docs/demo-script.md (clear problem + expected outcome, no implementation)
  - A list of "specification decisions needed" before proposal

  Format: clear, specific, tied to actual files.
  ```

Gate check:
1. Human gate owner signs off on scope and scenario.

### Phase 1 - Spec proposal ownership (Day 1)

Coach note:
This is your highest leverage phase and usually takes 60-80 minutes. Your goal is to produce a proposal package that is specific enough for ENG and QA to execute without guessing.

- [ ] Explore current behavior and gap list before generating proposal artifacts.
  Status: Not Started | Owner: ARCH | ETA: 20m | Notes: This mirrors Part 2 labs.
  Why now: /opsx-explore provides grounded context and avoids speculative scope.
  Command purpose: Run this command to complete the required step for this phase and generate verifiable evidence before moving forward.
  Run this command now:
  ```text
  /opsx-explore
  ```
  Expected result files:
  1. openspec/changes/<change-id>/proposal.md (draft scope and gap statements)
  Validate immediately: Verify proposal draft lists in-scope and out-of-scope bullets.
  If result is wrong: rerun with prompt "list only observed gaps tied to current files".

- [ ] Generate proposal, design, and tasks for the change.
  Status: Not Started | Owner: ARCH | ETA: 40m | Notes: This is the source package for ENG and QA execution.
  Why now: /opsx-propose creates artifacts consumed by apply, verify, and archive.
  Command purpose: Run this command to complete the required step for this phase and generate verifiable evidence before moving forward.
  Run this command now:
  ```text
  /opsx-propose
  ```
  Expected result files:
  1. openspec/changes/<change-id>/proposal.md
  2. openspec/changes/<change-id>/design.md
  3. openspec/changes/<change-id>/tasks.md
  Validate immediately:
  ```powershell
  Get-ChildItem openspec/changes/<change-id>
  ```
  Pass if: proposal.md, design.md, and tasks.md are all present.
  Fail if: any file is missing or file size is 0 bytes.
  If result is wrong: regenerate only missing or ambiguous files while keeping scope fixed.

- [ ] Add measurable acceptance criteria to each task in tasks.md.
  Status: Not Started | Owner: ARCH | ETA: 20m | Notes: Every task should map to at least one test or file check.
  Why now: Ambiguous tasks create apply drift and unreliable verification.
  Command purpose: Run this command to complete the required step for this phase and generate verifiable evidence before moving forward.
  Run this command now:
  ```text
  /opsx-propose
  ```
  Expected result files:
  1. openspec/changes/<change-id>/tasks.md with explicit done criteria
  Validate immediately: each task includes target file and success condition.
  If result is wrong: manually refine tasks.md, then rerun propose on unclear sections only.

  Prompt purpose: This prompt turns the current phase objective into concrete output with file-aware guidance. We use it here to reduce ambiguity, keep work aligned to specs and rubric expectations, and produce evidence-ready artifacts before handoff.

  Copilot prompt for this phase:
  ```
  You are an expert Solutions Architect. Your task is to generate a specification proposal and design
  that serves as the source-of-truth for implementation, testing, and demo work. Here is your context:

  APPROVED SCENARIO:
  [Paste content of docs/demo-script.md scenario section]

  CONTROL BASELINE:
  [Paste content of docs/control-baseline.md or summary from Phase 0]

  CURRENT GAPS (optional, from /opsx-explore output):
  [Paste openspec/changes/<change-id>/proposal.md draft if available]

  Your task: Generate a complete specification package:
  1. Proposal: clear statement of what problem is being solved
  2. Design: architecture, data flows, decision points, guardrails
  3. Tasks: specific, measurable implementation tasks with done criteria

  Each task must include:
  - Target file(s)
  - Success condition (not implementation, but verifiable outcome)
  - Test or file check that proves it's done

  Generate:
  - proposal.md: problem statement, scope, non-goals
  - design.md: architecture diagram or narrative, flow description, guardrail policy
  - tasks.md: 10-20 specific, measurable tasks with file targets and done conditions

  Format: all claims are testable or verifiable.
  ```

Gate check:
1. Proposal approved by human gate owner before /opsx-apply.

### Phase 2 - Contract enforcement during build (Day 2-3)

Coach note:
Here you protect the architecture from drift. Plan for 45-60 minutes across apply and continue checks. If implementation diverges from design, pause the pipeline and correct it early.

- [ ] Confirm apply output matches approved contracts for schemas, tools, and guardrails.
  Status: Not Started | Owner: ARCH | ETA: 30m | Notes: Review against design.md and tasks.md only.
  Why now: /opsx-apply can move quickly; this catches drift before QA scaling.
  Command purpose: Run this command to complete the required step for this phase and generate verifiable evidence before moving forward.
  Run this command now:
  ```text
  /opsx-apply
  ```
  Expected result files:
  1. src/models/decision.py
  2. src/models/tooling.py
  3. src/guardrails/pipeline.py
  4. src/agent_core.py
  Validate immediately:
  ```powershell
  pytest -q
  ```
  If result is wrong: block progression, log mismatch in docs/rapid-peer-review.md, send correction request to ENG.

- [ ] Resume incomplete apply runs only after clarifying unresolved tasks.
  Status: Not Started | Owner: ARCH | ETA: 15m | Notes: Use continue for partial implementation only.
  Why now: /opsx-continue safely resumes pending work without restarting completed tasks.
  Command purpose: Run this command to complete the required step for this phase and generate verifiable evidence before moving forward.
  Run this command now:
  ```text
  /opsx-continue
  ```
  Expected result files:
  1. Remaining files from openspec/changes/<change-id>/tasks.md updated
  Validate immediately: compare pending checklist in tasks.md to changed files.
  If result is wrong: split large unresolved tasks and rerun continue with narrower prompt.

  Prompt purpose: This prompt turns the current phase objective into concrete output with file-aware guidance. We use it here to reduce ambiguity, keep work aligned to specs and rubric expectations, and produce evidence-ready artifacts before handoff.

  Copilot prompt for this phase:
  ```
  You are an expert Solutions Architect. Your task is to verify that implementation matches the approved
  contracts (schemas, guardrails, behavior) before it moves to testing and demo. Here is your context:

  APPROVED DESIGN:
  [Paste content of openspec/changes/<change-id>/design.md]

  IMPLEMENTATION CANDIDATE:
  [Paste src/models/decision.py, src/models/tooling.py, src/guardrails/pipeline.py]

  TEST OUTPUT:
  [Paste output of pytest -q]

  Your task: Verify contract alignment:
  1. Do implemented schemas match design.md contracts?
  2. Are guardrails implemented as specified in design.md?
  3. Do all tests pass?
  4. Are there implementation shortcuts or deviations?

  Generate:
  - Contract verification report for docs/rapid-peer-review.md
  - List of any deviations (with business impact: high/medium/low)
  - Approval or blockers for progression to testing

  Format: specific references to file lines and test results.
  ```

Gate check:
1. Contracts match implementation and tests.

### Phase 3 - Verification and release decision support (Day 4-5)

Coach note:
This is your evidence quality gate and usually takes 35-45 minutes. Focus on proof: each requirement should map to code and test evidence, not assumptions.

- [ ] Verify spec-to-code alignment and update evidence docs.
  Status: Not Started | Owner: ARCH | ETA: 20m | Notes: Verify before archive every cycle.
  Why now: /opsx-verify checks that implementation satisfies proposal requirements.
  Command purpose: Run this command to complete the required step for this phase and generate verifiable evidence before moving forward.
  Run this command now:
  ```text
  /opsx-verify
  ```
  Expected result files:
  1. docs/rubric-evidence-map.md
  2. docs/rapid-peer-review.md
  Validate immediately: every requirement in proposal.md points to code and test evidence.
  If result is wrong: return to /opsx-continue for unresolved tasks, then rerun verify.

- [ ] Archive finalized change and move specs to source of truth.
  Status: Not Started | Owner: ARCH | ETA: 15m | Notes: Archive is the formal completion signal.
  Why now: /opsx-archive publishes finalized behavior in openspec/specs.
  Command purpose: Run this command to complete the required step for this phase and generate verifiable evidence before moving forward.
  Run this command now:
  ```text
  /opsx-archive
  ```
  Expected result files:
  1. openspec/specs/* updated
  2. openspec/changes/archive/* contains completed change
  Validate immediately:
  ```powershell
  Get-ChildItem openspec/specs
  Get-ChildItem openspec/changes/archive
  ```
  If result is wrong: run openspec validate, fix reported issue, and retry archive.

  Prompt purpose: This prompt turns the current phase objective into concrete output with file-aware guidance. We use it here to reduce ambiguity, keep work aligned to specs and rubric expectations, and produce evidence-ready artifacts before handoff.

  Copilot prompt for this phase:
  ```
  You are an expert Solutions Architect. Your task is to verify final implementation against the original
  proposal and prepare the specification for archival. Here is your context:

  APPROVED PROPOSAL AND TASKS:
  [Paste content of openspec/changes/<change-id>/proposal.md and tasks.md]

  FINAL IMPLEMENTATION:
  [Paste src/models/decision.py, src/models/tooling.py, src/main.py, src/agent_core.py]

  FINAL TEST RESULTS:
  [Paste output of pytest -q and pytest --cov]

  Your task: Verify specification fulfillment:
  1. Has every task in tasks.md been completed?
  2. Do all tests pass?
  3. Does implementation match design.md contracts?
  4. Are there residual risks or deviations documented?

  Generate:
  - Verification report for /opsx-verify command
  - Summary of what was built vs. what was proposed (deltas section)
  - Approval or conditional approval for archival

  Format: clear yes/no on each task, with evidence.
  ```

Gate check:
1. Human gate owner approves verify and archive completion.

### Phase 4 - Demo design support (Day 5)

Coach note:
Final architecture storytelling should take around 25-35 minutes. Keep it simple: decision made, tradeoff accepted, outcome proven.

- [ ] Finalize architecture narrative and evidence links for the 5-minute demo.
  Status: Not Started | Owner: ARCH | ETA: 25m | Notes: Keep focus on decision, tradeoff, and outcome.
  Why now: Demo narrative should be written after archive locks the final truth.
  Command purpose: Run this command to complete the required step for this phase and generate verifiable evidence before moving forward.
  Run this command now:
  ```powershell
  pytest -q
  ```
  Expected result files:
  1. docs/demo-script.md
  2. docs/rubric-evidence-map.md
  Validate immediately: each architecture claim references at least one file path.

  Prompt purpose: This prompt turns the current phase objective into concrete output with file-aware guidance. We use it here to reduce ambiguity, keep work aligned to specs and rubric expectations, and produce evidence-ready artifacts before handoff.

  Copilot prompt for this phase:
  ```
  You are an expert Solutions Architect. Your task is to write the architecture narrative that will
  support the 5-minute capstone demo. This narrative must be grounded in actual implementation and evidence.
  Here is your context:

  APPROVED DESIGN:
  [Paste content of openspec/changes/<change-id>/design.md]

  FINAL IMPLEMENTATION:
  [Paste key sections of src/agent_core.py, src/guardrails/pipeline.py]

  RUBRIC EVIDENCE MAP:
  [Paste content of docs/rubric-evidence-map.md or create bullet summary of categories]

  Your task: Create demo narrative section for docs/demo-script.md:
  1. Problem statement (why this matters)
  2. Architecture approach (core decision, 1-2 paragraphs)
  3. Key proof points (3-5 specific claims with file/test references)
  4. Outcome (what did we deliver)

  Each claim must reference:
  - A specific file and line number, OR
  - A test name and result, OR
  - An implementation choice documented in design.md

  Generate:
  - Architecture narrative (300-400 words)
  - Claim evidence table showing each claim + file reference
  - Demo flow that walks from problem -> approach -> proof

  Format: suitable for a non-engineer to understand; every claim is verifiable.
  ```

---
```

---

## SUCCESS TIPS FOR ROLE A

1. **Lock controls early**: Don't start proposing before guardrails are clear
2. **Write scenario, not implementation**: "Accept a user query and return agent decision" not "implement LLM call with retry"
3. **Make tasks specific and testable**: "Create src/models/decision.py with Decision class" not "model the decision space"
4. **Reference files, not concepts**: "Add timeout decorator to src/agent_core.py" not "add resilience"
5. **Treat specification as source-of-truth**: If implementation deviates, the spec was wrong, not the code
6. **Use Copilot to generate proposal structure**: The pattern (problem ? design ? tasks) is standard; let Copilot generate it
7. **Archive early, archive often**: Finalize specs so teams can work in parallel without spec churn

## Handoffs

Handoff to Roles B, C, E:
1. Approved schemas and prompt contracts.
2. Guardrail policy and acceptance criteria.

Handoff to Role D:
1. Test expectations tied to design criteria.

Handoff to Role F:
1. Architecture story, visuals, and proof references.

## Completion checklist

1. Scope and non-goals approved.
2. Proposal, design, and tasks approved.
3. Schemas and guardrails match implementation and tests.
4. Spec lifecycle archived.
5. Demo architecture narrative finalized.

