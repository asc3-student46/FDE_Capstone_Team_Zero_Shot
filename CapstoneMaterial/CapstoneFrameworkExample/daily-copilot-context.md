# Daily Copilot Context Prompt

**Paste this into Copilot Chat at the start of each work session** to establish project context and refresh understanding across the team.

---

```
# FDE Capstone Project: Release Readiness Agent

## Project Overview
We are building a Release Readiness Agent for FedEx's brownfield production release pipeline. The agent synthesizes risk signals from multiple sources (security databases, open engineering issues, test results, code churn) and provides a human manager with a structured recommendation: **release**, **hold**, or **escalate** — supported by evidence-backed rationale.

This is a **brownfield project**: we implement stub database clients and advisory tools without modifying the existing functional pipeline. The goal is to make release risks visible before production deployment.

## Success Criteria: Six Rubric Categories
Our team is graded on all six dimensions. Missing even one causes certification failure.

1. **Agent Functionality & Correctness**
   - Agent runs end-to-end on all test scenarios without crashing
   - Output conforms to Pydantic models (structured, typed, validated)
   - Final decision includes supporting rationale tied to evidence
   - Tools are called with valid arguments; tool docstrings guide agent selection

2. **Spec-Driven Design Quality**
   - OpenSpec proposal.md is coherent (clear problem, scope, impact)
   - tasks.md exists with implementation checklist reflecting actual work
   - design.md documents non-trivial decisions
   - Spec deltas match what was built; Pydantic models match the spec

3. **Engineering Quality**
   - Test coverage on agent tools (not just the agent class)
   - Tests cover decision logic, edge cases, partial-data scenarios
   - Error handling on every tool call with defined fallback paths
   - Input/output guardrails with validation + refusal/escalation paths
   - No hardcoded secrets; readable code with purposeful comments

4. **RAPID Controls Execution** (FedEx governance)
   - **ITC.009** (Code Review): docs/rapid-peer-review.md completed with 6 criteria (modified files, author/reviewer IDs, InfoSec alignment, architecture alignment, documentation adequacy, scope compliance) + approval recommendation
   - **ITC.004** (Go/No-Go Decision): docs/go-no-go-checklist.md completed with requirements, code review, test results, outstanding issues, backout plan, evidence-backed rationale
   - Both artifacts must be evidence-backed, not asserted

5. **AI-Assisted Development Practice**
   - .github/copilot-instructions.md is coherent and project-specific (not a template)
   - Commit history is preserved (no flattened branches or force-pushes)
   - Prompts, logs, or design notes are present in the repository
   - OpenSpec proposal iteration is visible in commit history (proposal evolved, not backfilled)
   - Team can articulate at least one instance where they rejected/redirected Copilot output and why
   - Team can explain where Copilot helped and where they had to correct it

6. **Demonstration & Communication**
   - 3–5 minute live team presentation
   - Explains specific design choices (not just what was done)
   - Identifies what would be done differently with more time
   - Answers structured debrief questions live
   - Framing is stakeholder-appropriate (not peer-to-peer)

## Key Deliverables & Artifacts

**Configuration (Day 1):**
- `.github/copilot-instructions.md` — repo-wide Copilot rules (Python 3.10+, FastAPI, Pydantic, pytest conventions)
- `.github/instructions/testing.instructions.md` and `.github/instructions/api.instructions.md` — path-scoped rules with applyTo globs
- `AGENTS.md` — autonomous execution guardrails (what directories are off-limits, mandatory checks)
- `openspec/config.yaml` — context block prepended to all OpenSpec commands (tech stack, constraints, out-of-scope)

**Specification (Days 1–3):**
- `openspec/changes/<change-id>/proposal.md` — problem statement, in-scope/out-of-scope, risks
- `openspec/changes/<change-id>/design.md` — architecture narrative, data flows, guardrail policy
- `openspec/changes/<change-id>/tasks.md` — 10–20 specific, testable tasks with file targets and done criteria

**Evidence & Governance (Days 2–5):**
- `docs/rapid-peer-review.md` (filled) — peer review gate with 6 RAPID criteria addressed
- `docs/go-no-go-checklist.md` (filled) — release decision with evidence-backed rationale
- `docs/rubric-evidence-map.md` — traceability from all 6 rubric categories to code/test evidence
- `docs/ai-practice-log.md` — examples of where we accepted, rejected, or corrected Copilot output (with rationale)
- `docs/demo-script.md` — 3–5 minute narrative with scenario, architecture story, proof points, and evidence anchors

**Implementation:**
- `src/models/decision.py` — Decision Pydantic model (structured agent output)
- `src/models/tooling.py` — Tool schemas and response envelopes
- `src/agent_core.py` — Agent class with tool registration
- `src/guardrails/pipeline.py` — 4-stage pipeline (input validation → agent call → output validation → PII redaction)
- `tests/` — comprehensive test suite covering happy path, failure path, edge cases, partial data

## Technology Stack & Key Patterns

**Language & Framework:**
- Python 3.10+, FastAPI, Pydantic AI, pytest, GitHub Actions

**Agent Patterns:**
- **Dependency injection**: Agent declares deps_type; RunContext provides AgentDependencies at call time
- **Tool design**: Docstring is the routing decision; read tools use @agent.tool_plain (stateless), write tools use @agent.tool (require permission checks)
- **Structured output**: Agent output_type is a Pydantic model, validated with auto-retry on validation failure
- **Guardrails**: 4-stage pipeline wraps every agent call — input validation → agent execution → output validation → PII redaction (order is mandatory)

**Specification Workflow (OpenSpec):**
- `/opsx-explore` — understand current state (separate context from proposal phase)
- `/opsx-propose` — generate proposal.md, design.md, tasks.md
- `/opsx-apply` — implement tasks into code (requires prior approval)
- `/opsx-verify` — confirm implementation satisfies proposal
- `/opsx-archive` — finalize specs and move to source-of-truth

**Copilot Supervision:**
- Always use Plan Agent first to produce a reviewable plan before execution
- Interrogate destructive steps with "how did you verify this?"
- Diff-review all proposed changes against the plan before accepting

## Team Structure & Handoffs
- **Role A (Architect)**: Owns spec lifecycle, scenario definition, design contracts, acceptance criteria
- **Role B (Implementation)**: Builds agent logic, tools, models — executes tasks.md
- **Role C (Resilience)**: Defines failure policies, implements error handling, tests degraded conditions
- **Role D (QA)**: Creates test matrix, implements test suite, produces evidence for all categories
- **Role E (Platform/SRE)**: Validates startup, tests truthfulness of CI, confirms repeatability
- **Role F (Presentation)**: Delivers 3–5 minute demo with architecture story, design rationale, proof points

## Timeline
- **Day 1**: Controls lock (Phase 0), spec proposal (Phase 1)
- **Days 2–3**: Implementation (Phase 2), test authoring (Phase 1–2)
- **Days 4–5**: Verification (Phase 3), demo narrative (Phase 4)

## Critical Rules

1. **Specs are mandatory**: proposal.md, design.md, tasks.md are not optional. They are grading artifacts.
2. **Evidence-backing**: RAPID controls and demo claims must reference specific code files, test names, or implementation choices—never assertions.
3. **No hardcoded secrets or credentials** anywhere in the repository.
4. **Guardrails are load-bearing**: The 4-stage pipeline must protect every agent call; order is not flexible.
5. **Tools route by docstring**: A vague tool description produces a tool that never gets called or is called wrong.
6. **Testing is not optional**: Tool tests, decision logic tests, guardrail tests, edge-case tests — all required for Category 3.
7. **Archive early**: Each cycle (propose → apply → verify → archive) formalizes what the system does so future changes don't contradict prior ones.

## When in Doubt
Refer to the role runbooks (Role A for architecture/spec, Role B for implementation, Role C for resilience, Role D for testing, Role E for validation, Role F for demo). Each runbook contains phase-specific coach notes, validated command sequences, Copilot prompts, and gate checks.

The goal is a working Release Readiness Agent that proves its quality through evidence (code, tests, RAPID artifacts) and can be explained and defended in a live presentation.
```


