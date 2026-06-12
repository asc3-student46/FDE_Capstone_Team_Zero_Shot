# Copilot Configuration Setup Guide

This guide contains the full pre-project Copilot configuration setup, extracted from the capstone playbook for easier reuse and team onboarding.

> Source integration point: RolePlaybooks/Capstone_Playbook.md Section 0

## 0) Pre-Project Configuration - Setting Up Copilot (Do This First!)

**What is this section?** Before Day 1 starts, your team must configure Copilot's behavior through 6 configuration files. These files tell Copilot what you're building, what rules to follow, and what to do when things go wrong. Think of this as "training Copilot on your project."

**Why it matters:** Without configuration, Copilot treats every project the same. With configuration, Copilot understands FDE Capstone's specific constraints, patterns, and safety requirements.

**Time to complete:** 1-2 hours (one-time setup, done before Day 1 even starts).

**Dependencies:** Role E leads this. Roles A and B review.

### File 1: `.github/copilot-instructions.md` (Project-Wide Rules)

**What is it?** The primary rule book. Every prompt you send to Copilot includes these rules automatically.

**Why?** Copilot needs to know:
- What technology stack you're using
- What your operating philosophy is (e.g., "decision-support, not autonomous")
- What safety constraints apply
- What output format you expect

**What to include:**

Create (or review) `.github/copilot-instructions.md` with these sections:

```markdown
# [Project Name] Repository Instructions

You are assisting with [project description].

## Operating Intent
- [Your primary philosophy, e.g., "Prioritize business outcomes over code volume"]
- [Your approach, e.g., "Treat this project as decision-support, not autonomous"]
- [Your discipline, e.g., "Every change must include objective KPI and rollback plan"]

## Technology Stack
- [Language and version]
- [Framework(s)]
- [Testing framework]
- [Other critical tools]

## Code Quality Standards
- [Documentation expectations]
- [Testing thresholds, e.g., "70%+ coverage"]
- [Error handling patterns]

## Safety and Reliability
- [What NOT to do, e.g., "Never recommend print-based debugging"]
- [What TO do, e.g., "Always include fallback behavior"]

## Delivery Discipline
- [Workflow, e.g., "Follow propose -> review -> apply -> verify -> archive"]
- [Commit standards, e.g., "Keep history inspectable"]
```

**FDE Capstone example:**

```markdown
# FDE Capstone Repository Instructions

You are assisting with an FDE capstone project.

## Operating Intent
- Prioritize business outcomes over code volume.
- Treat this project as a decision-support assistant, not an autonomous final decision maker.
- Every non-trivial change must include objective, measurable KPI, constraints, risks, out-of-scope, and rollback plan.

## Technology Stack
- Python 3.10+
- FastAPI
- Pydantic and pydantic-ai
- pytest
- OpenSpec-driven change lifecycle

## Agent Behavior Requirements
- Use structured output models for decisions.
- Include rationale and evidence in every decision response.
- Escalate when confidence is low or required evidence is missing.
- Never fabricate domain values.

## Safety and Reliability
- Never recommend print-based debugging for production fixes.
- Never introduce blocking sync calls in async handlers.
- Handle tool failures explicitly with structured fallback behavior.
- Apply input/output guardrails and redact sensitive data before returning.

## Delivery Discipline
- Follow propose -> review -> apply -> verify -> archive.
- Keep commit history inspectable.
- Prefer minimal, test-backed changes.
```

**Success looks like:**
- File exists and is clear (can someone else read it and understand your rules?)
- Team reviews it and agrees
- Commit with message: `git add .github/copilot-instructions.md && git commit -m "Setup: project-wide Copilot rules"`

---

### File 2: `.github/instructions/*.instructions.md` (Path-Scoped Rules)

**What is it?** Specialized rules that apply only to specific folders. E.g., "When working in src/api/, use FastAPI best practices. When working in tests/, write isolated unit tests."

**Why?** Different parts of your project have different standards. Path-scoped instructions keep Copilot focused.

**What to include:** One file per subsystem, named after the folder it governs:

```markdown
---
applyTo: "src/[subsystem]/**"
---

# [Subsystem] Implementation Rules

- [Rule 1]
- [Rule 2]
- [Rule 3]
```

**FDE Capstone example:**

Create `.github/instructions/api.instructions.md`:
```markdown
---
applyTo: "src/api/**"
---

# API Implementation Rules

- FastAPI endpoints use typed request and response models.
- Decision responses include decision, rationale, evidence, confidence, escalation_reason.
- Keep business logic out of route handlers.
- Use service functions for decision generation.
- Return consistent error shapes.
- Keep handlers async-safe.
```

Create `.github/instructions/testing.instructions.md`:
```markdown
---
applyTo: "tests/**"
---

# Test Implementation Rules

- Write isolated unit tests (no external dependencies).
- Use pytest fixtures for common setup.
- Happy-path tests: input is valid, dependencies work, output is expected.
- Failure-path tests: tool timeouts, bad data, partial info - verify fallback works.
- Target 70%+ coverage on src/.
- Each test has a docstring explaining what it proves.
```

Create `.github/instructions/guardrails.instructions.md`:
```markdown
---
applyTo: "src/guardrails/**"
---

# Guardrail Implementation Rules

- Input validation: reject invalid inputs before agent sees them.
- Output validation: reject invalid outputs before returning.
- Error handling: return fallback Decision when tools fail.
- PII redaction: strip sensitive patterns (API keys, internal IDs) from outputs.
- All guardrails must have corresponding tests in tests/test_guardrails.py.
```

**Success looks like:**
- Folder `.github/instructions/` exists
- Each file has the `---applyTo---` frontmatter
- Rules match your code organization
- Commit with message: `git add .github/instructions/ && git commit -m "Setup: path-scoped Copilot rules"`

---

### File 3: `openspec/config.yaml` (OpenSpec Context)

**What is it?** A YAML file that prepends project context to every OpenSpec command (`/opsx-explore`, `/opsx-propose`, `/opsx-apply`, etc.). It ensures OpenSpec understands your project structure and goals.

**Why?** When you run `/opsx-propose`, OpenSpec needs to know your tech stack, constraints, and desired output format. This file automates that.

**What to include:**

```yaml
profile: core

context:
  project_name: "[Your project name]"
  mission: "[One-line mission]"
  stack:
    language: "[Language and version]"
    api: "[API framework]"
    agent: "[Agent framework]"
    tests: "[Test framework]"
  architecture:
    pattern: "[Architecture pattern]"
    dependency_direction: "[Dependency rules]"
  operating_constraints:
    - "[Constraint 1]"
    - "[Constraint 2]"
  quality_gates:
    - "[Gate 1]"
    - "[Gate 2]"
  out_of_scope_defaults:
    - "[Out of scope 1]"
    - "[Out of scope 2]"
```

**FDE Capstone example:**

```yaml
profile: core

context:
  project_name: "FDE Capstone Agent"
  mission: "Decision-support assistant for operational go/no-go recommendations"
  stack:
    language: "Python 3.10+"
    api: "FastAPI"
    agent: "pydantic-ai"
    tests: "pytest"
  architecture:
    pattern: "API -> Service -> Tools/Adapters"
    dependency_direction: "outer layers depend on inner contracts"
  operating_constraints:
    - "No fabricated business values"
    - "Escalate on insufficient evidence"
    - "Human retains final decision authority"
  quality_gates:
    - "proposal reviewed before apply"
    - "verify run before archive"
    - "tests cover tool failures and partial-data decisions"
  out_of_scope_defaults:
    - "Unrequested infra redesign"
    - "Unapproved auth model changes"
    - "Unspecified adjacent feature expansion"
```

**Where to put it:** `openspec/config.yaml` (check that the folder exists first)

**Success looks like:**
- File exists and is valid YAML
- Every field matches your project reality
- Commit with message: `git add openspec/config.yaml && git commit -m "Setup: OpenSpec configuration"`

---

### File 4: `AGENTS.md` (Autonomous Execution Guardrails)

**What is it?** Rules for when Copilot runs autonomously (Agent Mode). Tells Copilot what it CAN do and what it CANNOT do.

**Why?** When you run `/opsx-apply`, Copilot makes multiple file edits without asking permission for each one. You need guardrails to prevent it from:
- Deleting important files
- Editing areas of the code you haven't approved
- Breaking CI

**What to include:**

```markdown
# Agent Execution Guardrails

## Do not do
- [What NOT to do, e.g., "Do not delete openspec/specs"]
- [What NOT to do, e.g., "Do not flatten git history"]

## Change control
- [How to manage changes, e.g., "Update specs before behavior changes"]
- [Risk management, e.g., "Produce rollback notes for risky operations"]

## Domain-specific boundaries
- [Project-specific rules, e.g., "Agent provides recommendation support only"]
```

**FDE Capstone example:**

```markdown
# Agent Execution Guardrails

## Do not do
- Do not flatten history or suggest force-push.
- Do not delete openspec/specs.
- Do not edit docs artifacts without explicit request.
- Do not modify .github/workflows without Role E approval.

## Change control
- Update specs before or with behavior changes.
- Produce rollback notes for risky operations.
- Stop and request clarification when ambiguity is unresolved.
- Never apply changes to main; use feature branches.

## FDE-Specific Boundaries
- Agent provides recommendation support only.
- Human owns final go/no-go decision.
- Escalate when evidence is incomplete or confidence is low.
- Guardrails (validation, fallback, redaction) are never optional.
```

**Where to put it:** Root of repo (same level as `.github/`, `src/`, `tests/`, `openspec/`)

**Success looks like:**
- File exists and is clear
- Team reviews and agrees
- Commit with message: `git add AGENTS.md && git commit -m "Setup: Agent execution guardrails"`

---

### File 5: `.github/skills/[subsystem]/SKILL.md` (Custom Domain Knowledge)

**What is it?** Reusable domain knowledge for Copilot. Teaches Copilot patterns specific to your project so it can apply them consistently.

**Why?** SKILLs reduce repetition. Instead of telling Copilot "follow the developer process" 20 times, you write it once in a SKILL.md and reference it.

**What to include:**

```markdown
# [Skill Name]

## Invoke when
- [When to use this skill, e.g., "Proposing features"]
- [When to use this skill, e.g., "Implementing tasks"]

## Process
1. [Step 1]
2. [Step 2]
3. [Step 3]
```

**FDE Capstone example:**

Create `.github/skills/developer/SKILL.md`:
```markdown
# Developer Skill - FDE Capstone

## Invoke when
- Proposing features
- Implementing approved tasks
- Summarizing changes

## Process
1. Restate objective, KPI, constraints, out-of-scope.
2. Draft implementation plan with risks and rollback notes.
3. Implement minimal scoped changes.
4. Add or update tests.
5. Summarize outcomes and residual risks.
```

Create `.github/skills/reviewer/SKILL.md`:
```markdown
# Reviewer Skill - FDE Capstone

## Invoke when
- Reviewing implementations against specs
- Validating test coverage
- Checking contract conformance
- Preparing go/no-go evidence

## Process
1. Open proposal.md, design.md, tasks.md.
2. Check: does implementation match each spec section?
3. List any deviations (spec problem vs. impl problem).
4. Check tests: happy path, failure path, guardrails.
5. Run coverage: `pytest --cov` should show 70%+.
6. Summarize approval or blockers.
```

**Where to put it:** `.github/skills/[subsystem]/SKILL.md` (create folder structure as needed)

**Success looks like:**
- Folder structure exists
- Each SKILL has clear "Invoke when" and "Process" sections
- Commit with message: `git add .github/skills/ && git commit -m "Setup: Custom domain knowledge skills"`

---

### Configuration Setup Checklist

Before Day 1 starts, complete this checklist:

- [ ] `.github/copilot-instructions.md` exists and is reviewed by the team
- [ ] `.github/instructions/` folder exists with at least 2 path-scoped instructions (api.instructions.md, testing.instructions.md)
- [ ] `openspec/config.yaml` exists and matches your project
- [ ] `AGENTS.md` exists and defines guardrails
- [ ] `.github/skills/` folder exists with developer/SKILL.md and reviewer/SKILL.md
- [ ] All files have been reviewed by Role A and Role E
- [ ] All files have been committed to main

**Time estimate:** 1-2 hours (one-time investment before any coding starts)

**Verification command:**

```powershell
# Check all files exist
Get-ChildItem .github/copilot-instructions.md
Get-ChildItem .github/instructions/*.instructions.md
Get-ChildItem openspec/config.yaml
Get-ChildItem AGENTS.md
Get-ChildItem .github/skills/*/SKILL.md

# Check git log
git log --oneline | grep Setup
```

All should return clean results.

---


