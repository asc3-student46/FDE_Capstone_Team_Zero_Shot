# FDE Capstone Implementation Guide

> **Purpose:** This document maps every learning objective from FDE Parts 1, 2, and 3 onto the six rubric categories in the FDE Capstone Rubric v5.0. Work through the phases in order — each one builds on the last. By the end, every rubric checkbox will have a corresponding, verified artifact in your repository.

---

## How to Use This Guide

Each phase corresponds to a cluster of labs and maps directly to one or more rubric categories. At the end of each phase, a **Phase Verification** block lists what to check before moving on. The final section is a complete rubric checklist you can walk through on Certification Day.

**Technology stack assumed:** Python 3.10+, FastAPI, Pydantic AI, `uv` package manager, pytest, GitHub Actions, GitHub Copilot (Agent Mode, VS Code).

---

## Phase 0 — Repository Setup and Configuration Engineering

*Covers: Part 1 Labs 5, 6 | Maps to: Rubric Category 5 (AI-assisted development practice)*

This phase establishes the configuration foundation that every subsequent phase depends on. Do this before writing a single line of application code.

### 0.1 Initialize the Repository

1. Create (or confirm you have) a GitHub repository. Enable branch protections on `main`: require PR reviews, require status checks.
2. Clone the repo locally and open it in VS Code.
3. Commit a meaningful initial structure — at minimum: `src/`, `tests/`, `docs/`, `openspec/`, `.github/`.

### 0.2 Configure the Five-Layer Copilot Instruction Hierarchy

This is the configuration engineering discipline from Part 1 Lab 5. Each rule belongs in exactly one layer.

**Layer 1 — Repo-wide conventions (`.github/copilot-instructions.md`)**

Create `.github/copilot-instructions.md`. This file applies to every Copilot interaction in the repository.

Contents should define:
- Language and version (e.g., Python 3.10+)
- Web framework (e.g., FastAPI)
- Test framework (pytest)
- Pydantic version and usage conventions
- Naming conventions (snake_case for modules, PascalCase for Pydantic models)
- Response shape expectations (complete, runnable code)
- What NOT to do (e.g., never suggest print-based debugging, never propose synchronous blocking calls inside async handlers)

This must reflect your actual project — not a copied template. The rubric checks that it is "coherent and reflects the project."

**Layer 2 — Path-specific rules (`.github/instructions/*.instructions.md`)**

Create at minimum:
- `.github/instructions/testing.instructions.md` with `applyTo: "tests/**"` front-matter — pytest conventions, fixture patterns, no tautological assertions, coverage requirements
- `.github/instructions/api.instructions.md` with `applyTo: "src/api/**"` — FastAPI route patterns, Pydantic validation, error response shapes

**Layer 3 — Agentic guardrails (`AGENTS.md`)**

Create `AGENTS.md` in the repository root. This file is for autonomous execution guardrails, not style rules.

Include:
- Never flatten or force-push commit history
- Never edit migration files — always add a new numbered migration
- Never modify files in `docs/` without explicit instruction (your RAPID artifacts live there)
- Never delete `openspec/specs/` — it is the source-of-truth

**Layer 4 — Content Exclusion**

In VS Code Settings > Copilot > Content Exclusion, configure exclusion patterns for:
- `**/__pycache__/**`
- `**/.venv/**`
- `**/node_modules/**`
- `**/openspec/changes/archive/**`
- Any generated or vendored directories

**Layer 5 — Agent Skills (`.github/skills/`)**

Create two skills (these are the Developer and Reviewer roles used in Phase 7):

`.github/skills/developer/SKILL.md` — Action-oriented. Invoked when: proposing a feature, implementing from specs, summarizing a change. Actions: run `propose`, run `apply`, produce commit message, write implementation plan.

`.github/skills/reviewer/SKILL.md` — Verification-oriented. Invoked when: reviewing a PR, auditing spec alignment, checking rubric criteria. Actions: criterion-by-criterion checklist, one finding per criterion, no holistic impression.

### 0.3 Validate Configuration Layers Are Active

Run a baseline task three times in three separate Copilot Chat sessions (e.g., "Add a simple health-check endpoint"). After each session, verify the response respects your configuration rules and document the delta each layer produces.

> **Why:** Chat reads only `copilot-instructions.md`; Agent Mode reads both instructions and `AGENTS.md`. A rule in the wrong layer will not fire at the right time. The rubric checks that `.github/copilot-instructions.md` is coherent and reflects the project — not the starter template left untouched.

### Phase 0 Verification

- [ ] `.github/copilot-instructions.md` exists, coherent, project-specific (not the starter template)
- [ ] At least two `.github/instructions/*.instructions.md` files with `applyTo` globs
- [ ] `AGENTS.md` exists with autonomous execution guardrails
- [ ] Content Exclusion configured in VS Code
- [ ] Two Agent Skills created (Developer, Reviewer)
- [ ] Configuration validated against actual Copilot output (baseline task run three times)

---

## Phase 1 — OpenSpec Initialization and First Cycle

*Covers: Part 2 Lab 1 | Maps to: Rubric Category 2 (Spec-driven design quality)*

### 1.1 Install and Initialize OpenSpec

```bash
openspec --version   # should report 1.2.0 or later
openspec init        # select your AI agent when prompted
```

After init, reload VS Code (`Ctrl+Shift+P` → "Developer: Reload Window") so the agent picks up commands.

Confirm the directory structure was created:
```
openspec/
  specs/       <- source-of-truth (empty until first archive)
  changes/     <- active work area
  config.yaml  <- project configuration
```

### 1.2 Configure the Context Block

Edit `openspec/config.yaml`. The context block is prepended to every command — without it, the agent guesses about your stack and constraints.

Define:
- Tech stack (language, version, framework)
- Architecture pattern (service layer, repository pattern, etc.)
- API endpoint inventory (routes, methods, response shapes)
- Data models and storage approach
- Explicit constraints (in-memory storage only, no authentication, no database)
- Out-of-scope at project level

### 1.3 Execute the First Propose-Apply-Archive Cycle

**Step 1 — Explore (context hygiene):**

1. Open a fresh Copilot Chat window.
2. Ask the agent to describe your project structure, data models, and existing functionality.
3. When you have an accurate picture, **clear the context** before proposing. Exploration asks "what is here?" — specification asks "what should change?" These are different questions requiring different context windows.

**Step 2 — Propose:**

1. Open a new context window.
2. Invoke: `/opsx-propose` (GitHub Copilot) | `/opsx:propose` (Claude Code) | `@opsx-propose` (Amazon Q)
3. Provide a change name (kebab-case, no spaces) and intent text that includes what the feature does and an explicit out-of-scope statement.

Four artifacts will be generated in `openspec/changes/<change-name>/`.

**Step 3 — Review all four artifacts before applying:**

- `proposal.md` — Does the objective match your intent? Is the out-of-scope list correct?
- `specs/` — Are all requirements ADDED markers? Are financial fields fully specified with no invented values?
- `design.md` — Does the technical approach match your stack and constraints?
- `tasks.md` — Is the order logical (data layer → service → API → frontend)?

Correct problems by editing Markdown directly (small fixes) or re-proposing with clearer intent (fundamental misalignment).

**Step 4 — Apply:**

1. Open a fresh context window (never apply in the same session as propose).
2. Invoke: `/opsx-apply`
3. Verify the feature works manually.

**Step 5 — Archive:**

1. Invoke: `/opsx-archive`
2. Confirm specs appear in `openspec/specs/`

> **Critical:** The rubric checks that `proposal.md` exists and is coherent, `tasks.md` exists and reflects completed work, and spec deltas are present in `specs/`. None of these exist until you complete this cycle.

### Phase 1 Verification

- [ ] `openspec/config.yaml` contains a meaningful context block
- [ ] At least one completed propose-apply-archive cycle
- [ ] `openspec/specs/` contains at least one archived spec
- [ ] `proposal.md` for the first change is coherent
- [ ] `tasks.md` checklist items reflect what was actually built

---

## Phase 2 — Structured Exploration and Spec Depth

*Covers: Part 2 Lab 2 | Maps to: Rubric Category 2 (Spec-driven design quality)*

### 2.1 Use the Explore Command

Before proposing any non-trivial feature, run the explore command with a scope hint:

```
/opsx-explore scope: "<describe the codebase area you need to understand>"
```

The explore command writes a structured summary to `openspec/context/exploration-<name>.md` — not code and not a spec, but documented understanding.

Review the exploration document for accuracy (data model description, API contracts, flagged ambiguities). Correct any misunderstandings, then **clear context before proposing**. Reference the exploration file in your propose intent: `context file: openspec/context/exploration-<name>.md`

### 2.2 Write Precise In-Scope and Out-of-Scope Boundaries

The out-of-scope section actively constrains the agent during apply — treat it as load-bearing. For every feature, explicitly exclude:
- Adjacent features not part of this change
- Database changes (if using in-memory storage)
- Authentication/authorization (if not in scope)
- Infrastructure changes

### 2.3 Artifact Review Discipline

Errors caught in artifact review cost minutes. The same errors caught in code review cost hours.

- `proposal.md`: Read the objective aloud. Does it match your intent exactly?
- `specs/`: For each spec point — is it falsifiable? Are MODIFIED specs preserving both old and new formulations?
- `design.md`: Would your tech lead approve this approach?
- `tasks.md`: Execute the task list mentally. Would following it produce the correct result?

> **Why this matters for the rubric:** Spec drift (divergence between `openspec/specs/` and actual behavior) is silent and cumulative. Each new feature built on drifted specs is one step further from documented understanding.

### Phase 2 Verification

- [ ] `openspec/context/` contains at least one exploration document
- [ ] Proposals reference exploration documents where applicable
- [ ] Out-of-scope declarations are explicit and specific
- [ ] Artifact review completed before each apply

---

## Phase 3 — Dependent Features and Spec Management

*Covers: Part 2 Labs 3, 5 | Maps to: Rubric Category 2 (Spec-driven design quality)*

### 3.1 Structuring Dependent Features

When a feature builds on previously archived specs, reference those specs by name — do not re-define existing behavior.

- **Correct (reference):** "depends on `feature-name` spec"
- **Wrong (re-definition):** copy the spec content into the new proposal

In the spec review for dependent features, verify: ADDED items are net-new; MODIFIED items show both old and new formulations; no accidental REMOVED entries.

### 3.2 Spec Markers

| Marker | Meaning | When present |
|---|---|---|
| `ADDED` | Requirement didn't exist before this change | Most items in a feature-adding cycle |
| `MODIFIED` | Existing requirement changed | Preserve both old and new; reference original spec ID |
| `REMOVED` | Requirement explicitly deleted | Rare — investigate if present in a feature-adding cycle |

If you see a `REMOVED` entry in a feature-adding change, stop and investigate. The agent may have dropped behavior that should stay.

### 3.3 Avoiding Spec Ambiguity

Ambiguous intent is an invitation for the agent to make decisions only you should make. The risk is highest for financial fields: tax rates, pricing rules, rounding conventions.

If the agent invents a specific value, use the debug command:

```
/opsx-debug change: "<change-name>" issue: "<describe what was wrongly invented>"
```

After debugging, edit the spec file directly or re-propose with a precise intent.

### 3.4 Writing Specs by Hand

For features where you know exactly what the system should do:

1. Create `openspec/changes/<feature-name>/specs/<filename>.md`
2. Write ADDED/MODIFIED/REMOVED spec points, each with a unique ID (e.g., `SPEC-ABC-001`)
3. Have the agent review for: internal consistency, consistency with archived specs, completeness, and ambiguity

Properties of a well-written spec point:
1. States behavior, not implementation
2. Falsifiable (a test would fail if violated)
3. Self-contained (understood without reading other specs)
4. References the predecessor spec ID when modifying existing behavior
5. Avoids undecided implementation choices

### 3.5 Tracing Spec Evolution

Before the capstone presentation, trace at least one spec point across the archive history (`openspec/changes/archive/`): where it was first defined, what changes modified it, and its current state in `openspec/specs/`. This prepares you to answer debrief questions about design decisions.

### Phase 3 Verification

- [ ] At least one dependent feature correctly references (not re-defines) prior archived specs
- [ ] Spec markers used correctly across all changes
- [ ] No financial or calculated fields with agent-invented values
- [ ] `openspec/specs/` accurately describes the current system behavior
- [ ] Spec evolution story prepared for at least one significant spec point

---

## Phase 4 — Expanded Profile and Anchor Features

*Covers: Part 2 Lab 4 | Maps to: Rubric Category 2 (Spec-driven design quality)*

### 4.1 Switching to Expanded Profile

For features that other features will depend on, or for any first-time domain, use the expanded profile:

```bash
openspec config profile expanded   # switch
openspec config profile            # verify (should show "expanded")
```

The expanded profile generates one artifact at a time and pauses for review at each gate:

`new` → review proposal → `continue` → review specs → `continue` → review design → `continue` → review tasks → `apply` → `verify` → `archive`

### 4.2 Gate-by-Gate vs. Fast-Forward

**Use `continue` (gate-by-gate) when:**
- Building an anchor feature that others will depend on
- Working in a new domain for the first time
- You caught errors in proposal review that need a clean base before continuing

**Use `ff` (fast-forward) when:**
- You have reviewed the proposal and trust the intent is accurate
- This is a well-understood follow-on feature with no domain surprises

### 4.3 The Verify Command

After every apply, run:

```
/opsx-verify
```

This compares the codebase against `openspec/specs/` and reports spec points with no code evidence and implementation patterns with no corresponding spec. Address all gaps before archiving.

| Profile | When to use |
|---|---|
| Core | Small, self-contained, familiar territory |
| Expanded | Anchor features, first-time domains, high-control changes |
| `verify` | Post-implementation, always, regardless of profile |

### Phase 4 Verification

- [ ] At least one feature built with the expanded profile
- [ ] `verify` command run and gaps addressed before archiving
- [ ] Anchor features serve as source-of-truth for subsequent dependent features

---

## Phase 5 — Building the AI Agent

*Covers: Part 3 Labs 1–11 | Maps to: Rubric Category 1 (Agent functionality and correctness)*

Build each capability in the order presented. Later capabilities depend on earlier ones.

### 5.1 Basic Agent Instantiation

```python
from pydantic_ai import Agent
import os

agent = Agent(
    model=os.getenv('AI_MODEL'),   # never hardcoded — use environment variable
    system_prompt='...'
)
```

Key decisions to document in `design.md`:
- **Execution mode:** Use `await agent.run()` (async) for FastAPI integration; `run_sync()` for scripts and tests
- **Model selection:** Environment variables `AI_MODEL`, `AI_MODEL_FAST`, `AI_MODEL_CAPABLE` — never hardcode model names
- **System prompt:** Use `@agent.system_prompt` decorator for prompts that read injected dependencies

```python
@agent.system_prompt
def build_system_prompt(ctx: RunContext[AgentDependencies]) -> str:
    return f"You are a {ctx.deps.config.role} assistant. {ctx.deps.config.instructions}"
```

Multiple `@agent.system_prompt` functions are concatenated in definition order.

### 5.2 Defining Pydantic Output Models

The rubric requires: outputs conform to Pydantic models, and final decisions include supporting rationale tied to evidence.

```python
from pydantic import BaseModel, Field, field_validator
from typing import Literal

class AgentDecision(BaseModel):
    decision: Literal['go', 'no_go', 'escalate']
    rationale: str = Field(min_length=1)        # required — rubric checks this
    evidence: list[str] = Field(min_length=1)   # at least one evidence item required
    confidence: float = Field(ge=0.0, le=1.0)

    @field_validator('evidence')
    @classmethod
    def go_requires_evidence(cls, v, info):
        if info.data.get('decision') == 'go' and not v:
            raise ValueError('A "go" decision requires at least one evidence item')
        return v
```

Enforce on the agent:
```python
agent = Agent(model=..., output_type=AgentDecision, retries=3)
```

`retries=3` handles validation errors — the agent receives the error message and retries. These Pydantic models **must match the specs** in `openspec/specs/` — this is a direct rubric check.

### 5.3 Tool Design and Integration

The rubric requires: agent selects appropriate tools with valid arguments, and tool docstrings are clear enough for reliable selection.

**From Part 1 Lab 7 — description is the product:**
- The docstring decides if the tool gets called, not the implementation body
- For write tools: include "WRITE" in caps, state "modifies [resource]", state "Do NOT use in read-only flow"
- Test with clear-match prompts (exactly one tool should win) and overlapping-intent prompts

**ToolResponse envelope pattern (from Part 3 Lab 6):**

```python
from dataclasses import dataclass, field
from typing import Any, Optional

@dataclass
class ToolError:
    code: str
    message: str
    details: dict = field(default_factory=dict)

@dataclass
class ToolResponse:
    success: bool
    data: Any = None
    error: Optional[ToolError] = None

    @classmethod
    def ok(cls, data): return cls(success=True, data=data)

    @classmethod
    def err(cls, code, message, details=None):
        return cls(success=False, error=ToolError(code, message, details or {}))
```

**Tool implementation:**

```python
@agent.tool
async def get_order_status(ctx: RunContext[AgentDependencies], order_id: str) -> dict:
    """
    Look up the current status and details of an order by its ID.
    Returns order status, items, and timestamps.
    Use when the user needs information about an existing order.
    Do NOT use for creating or modifying orders.
    """
    try:
        result = await ctx.deps.database.get_order(order_id)
        if result is None:
            return ToolResponse.err('NOT_FOUND', f'Order {order_id} not found').dict()
        return ToolResponse.ok(result).dict()
    except Exception as e:
        return ToolResponse.err('INTERNAL_ERROR', str(e)).dict()
```

Never raise exceptions from tools — always return error dicts. The agent receives the error response and incorporates it into its rationale.

### 5.4 Dependency Injection

```python
from typing import Protocol
from dataclasses import dataclass

class DatabaseProtocol(Protocol):
    async def get_order(self, order_id: str) -> dict | None: ...

@dataclass
class AgentDependencies:
    database: DatabaseProtocol
    config: AgentConfig

def create_dependencies(settings: Settings) -> AgentDependencies:
    db = DatabaseClient(settings.database_url)
    return AgentDependencies(database=db, config=AgentConfig(...))
```

Use `Protocol` (from `typing`) for service contracts — allows tests to provide in-memory implementations without inheritance.

**Lifecycle management for services with connections:**

```python
class LifecycleManager:
    async def initialize(self): ...  # connect services in correct order
    async def shutdown(self): ...    # disconnect in reverse order
    def get_dependencies(self) -> AgentDependencies: ...
```

Integrate with FastAPI's `lifespan` context manager for graceful startup/shutdown.

### 5.5 Guardrails

The rubric requires: guardrails on agent inputs and outputs — schema validation plus refusal or escalation paths for out-of-policy requests.

**4-stage pipeline (from Part 3 Lab 11):**

```python
import re
from dataclasses import dataclass

INJECTION_PATTERNS = [
    r'ignore previous instructions',
    r'disregard (?:your )?prompt',
    r'jailbreak',
]

@dataclass
class GuardrailResult:
    passed: bool
    reason: str
    sanitized_input: str | None

def validate_input(text: str) -> GuardrailResult:
    if not text or not text.strip():
        return GuardrailResult(False, 'empty_input', None)
    if len(text) > 10000:
        return GuardrailResult(False, 'input_too_long', None)
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, text, re.IGNORECASE):
            return GuardrailResult(False, 'injection_detected', None)
    return GuardrailResult(True, 'ok', text.strip())

REFUSAL_PHRASES = ['i cannot', 'i am unable']

def validate_output(response: str) -> GuardrailResult:
    if len(response) < 10:
        return GuardrailResult(False, 'response_too_short', None)
    for phrase in REFUSAL_PHRASES:
        if phrase in response.lower():
            return GuardrailResult(False, 'agent_refused', None)
    return GuardrailResult(True, 'ok', response)

PII_PATTERNS = {
    'email': r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
    'ssn': r'\b\d{3}-\d{2}-\d{4}\b',
    'credit_card': r'\b\d{4}[- ]?\d{4}[- ]?\d{4}[- ]?\d{4}\b',
}

def redact_pii(text: str) -> str:
    for label, pattern in PII_PATTERNS.items():
        text = re.sub(pattern, f'[REDACTED_{label.upper()}]', text)
    return text
```

Pipeline stages: (1) validate input → (2) call agent → (3) validate output with retry → (4) redact PII before returning.

### 5.6 End-to-End Scenario Verification

Define your capstone scenarios explicitly before Certification Day. For each scenario:
- What is the input?
- What is the expected output shape?
- What is the expected decision (go/no-go/escalate)?
- What are the edge cases? (partial data, missing required fields, out-of-policy input)

Run all scenarios and document results before the capstone.

### Phase 5 Verification

- [ ] Agent runs end to end on all defined scenarios without crashing
- [ ] All outputs conform to Pydantic models (`output_type=` enforced)
- [ ] Final decision includes `rationale` and `evidence` (both populated with substance)
- [ ] Edge cases handled (partial-data scenarios, out-of-policy requests)
- [ ] Tool selection verified via Agent Logs for at least two scenarios
- [ ] Tool docstrings tested with clear-match and overlapping-intent prompts
- [ ] 4-stage guardrails pipeline implemented (input → agent → output → PII)

---

## Phase 6 — Engineering Quality

*Covers: Part 1 Labs 10, 11 | Part 3 Labs 7, 11, 17 | Maps to: Rubric Category 3 (Engineering quality)*

### 6.1 Test Coverage

**Test each tool function directly (from Part 3 Lab 17):**

```python
from unittest.mock import AsyncMock

def test_get_order_tool_not_found():
    mock_db = AsyncMock()
    mock_db.get_order.return_value = None
    deps = AgentDependencies(database=mock_db, config=AgentConfig(...))
    result = asyncio.run(get_order_status_fn(mock_ctx(deps), 'NONEXISTENT'))
    assert result['success'] is False
    assert result['error']['code'] == 'NOT_FOUND'
```

**Test decision logic with partial-data scenarios:**
- What does the agent return if only two of three required inputs are present?
- What does the agent return when a critical tool fails?

**Use `TestModel` for agent-level tests:**
```python
from pydantic_ai.models.test import TestModel
# No real API calls, no cost, deterministic
test_agent = Agent(TestModel(), output_type=AgentDecision, retries=3)
```

**Build a `GOLDEN_DATASET` (authoritative regression baseline):**

```python
from dataclasses import dataclass

@dataclass
class TestCase:
    id: str
    input: str
    expected_keywords: list[str]
    forbidden_keywords: list[str]
    description: str

GOLDEN_DATASET = [
    TestCase('go-001', '...', ['go', 'approved'], ['no_go', 'escalate'], 'Standard approval scenario'),
    TestCase('nogo-001', '...', ['no_go', 'risk'], ['go'], 'Risk detected — no go'),
    TestCase('escalate-001', '...', ['escalate'], ['go', 'no_go'], 'Ambiguous — escalate'),
]
```

**Test quality check — mutation testing (from Part 1 Lab 11):**

Break one function's logic. Does your test suite catch it? If not, fix the test.
- **Tautological test:** re-computes expected using the same formula as the implementation → passes even when implementation is wrong → fix with hard-coded expected values
- **Trivial test:** asserts `is not None` → no useful signal → strengthen or delete
- **Mirrored test:** duplicates another test's structure → differentiate or delete

### 6.2 Error Handling

Every tool call must have a defined fallback. In the agent's system prompt: "If a tool returns `success: false`, include the error code in your rationale and provide a partial recommendation based on available data."

### 6.3 No Hardcoded Secrets

Audit:
```bash
git grep -n "password\|secret\|api_key\|token\|bearer" -- "*.py" "*.yaml" "*.yml" "*.json"
```

All secrets via `pydantic-settings`:

```python
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8')
    ai_model: str = Field(alias='AI_MODEL')
    database_url: str = Field(alias='DATABASE_URL')
    api_key: str = Field(alias='API_KEY')
```

Add `.env` to `.gitignore`. Commit a `.env.example` with placeholder values only.

### 6.4 Code Readability

Use the Reviewer Agent Skill (Phase 0) to audit readability after each significant implementation phase. It will flag unclear naming, missing type hints on public interfaces, and violations of the conventions in `.github/copilot-instructions.md`.

### Phase 6 Verification

- [ ] Tests for each tool function (direct call — not through the agent class)
- [ ] Decision logic tests cover partial-data scenarios
- [ ] `GOLDEN_DATASET` defined and all cases passing
- [ ] At least one mutation test performed (break function → confirm suite catches it)
- [ ] Error handling on every tool call with defined fallback
- [ ] No hardcoded secrets (`git grep` clean)
- [ ] Readability reviewed by Reviewer Skill

---

## Phase 7 — RAPID Controls Execution

*Covers: Part 1 Lab 13 | Maps to: Rubric Category 4 (RAPID controls execution)*

Both controls are graded together. Both must be completed for the category to pass.

### 7.1 ITC.009 — Code Review and Approval

**Output artifact:** `docs/rapid-peer-review.md`

Invoke the GitHub Copilot RAPID peer-review prompt from your starter repository. Use the **Reviewer Agent Skill** in a **separate Copilot session** from your Developer session — separate sessions prevent confirmation bias.

The artifact must address all six RAPID Code Work Product criteria:

1. **Modified-file inventory** — every file changed and what changed in each
2. **Author and reviewer identification** — who wrote it, who is reviewing
3. **InfoSec alignment** — security risks? Reference OWASP Top 10: injection, broken auth, insecure data exposure, broken access control, security misconfiguration
4. **Reference Architecture alignment** — does the change follow your documented architecture (service layer, dependency direction)?
5. **Documentation adequacy** — are specs, design decisions, and tool docstrings sufficient for a new team member?
6. **Behavioral scope compliance** — does the change do only what was specified?

End with a **summary recommendation**: `approved`, `approved with conditions`, or `not approved`.

### 7.2 ITC.004 — Go/No-Go Decision

**Output artifact:** `docs/go-no-go-checklist.md`

Complete the Go/No-Go checklist template from your starter repository. All six sections must be filled:

1. **Requirements documented** — reference specific `openspec/specs/` entries
2. **Code review complete** — reference `docs/rapid-peer-review.md`
3. **Test results summary** — paste or link pytest output (pass/fail counts, coverage)
4. **Outstanding issues** — explicit list from ITC.009, or explicitly state "none"
5. **Backout plan** — specific command(s) to revert if needed
6. **Decision with rationale** — Go or No-Go, tied to items 1–5 above

The rationale must be **evidence-backed**. "Tests pass and security is clear" is insufficient — reference the specific test output and the specific clearance statement from ITC.009.

**Brownfield track only:** Explicitly compare your agent's own go/no-go output against the team's checklist. Document where they agree and where they diverge, and articulate why.

### 7.3 Conjunctive Merge Gate

Before merging to `main`, all four conditions must hold **simultaneously**:
1. All acceptance criteria verified (from `openspec/specs/`)
2. No unresolved security findings (from ITC.009)
3. Configuration layers active (Phase 0 artifacts committed)
4. CI passing (Phase 8 workflow green)

"Conjunctive" means all conditions simultaneously — not "mostly" or "except for one."

### Phase 7 Verification

- [ ] `docs/rapid-peer-review.md` exists and addresses all six RAPID criteria
- [ ] Summary recommendation present (approved / approved with conditions / not approved)
- [ ] `docs/go-no-go-checklist.md` fully completed (all six sections with substantive content)
- [ ] Rationale is evidence-backed (references specific test run and ITC.009 findings)
- [ ] Both artifacts committed to the repository

---

## Phase 8 — CI/CD Integration

*Covers: Part 1 Labs 12, 13 | Maps to: Rubric Categories 3 and 5*

### 8.1 GitHub Actions Workflow

Create `.github/workflows/ci.yml`:

```yaml
name: CI

on:
  push:
    branches: [main, "feature/**"]
  pull_request:
    branches: [main]

permissions:
  contents: read      # minimum — no write access for CI jobs

jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@v4
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - name: Install dependencies
        run: pip install -r requirements.txt
      - name: Run tests
        continue-on-error: true    # allows artifact upload even on failure
        run: pytest tests/ --tb=short -v | tee test-output.txt
      - name: Upload test artifacts
        uses: actions/upload-artifact@v4
        with:
          name: test-results
          path: test-output.txt
      - name: Fail if tests failed
        if: failure()
        run: exit 1    # keep build truthful despite continue-on-error above
```

The `continue-on-error: true` + `exit 1` pattern: `continue-on-error` allows artifact collection even when tests fail; `exit 1` ensures the build still fails. Without `exit 1`, a failing test suite would show a green build.

### 8.2 Harden the Workflow

From Part 1 Labs 12 and 13:
- `timeout-minutes` on all jobs (prevents hanging pipelines)
- `permissions: contents: read` at the job level (analysis jobs need no write access)
- If using `--allow-all-tools`, pair with a `preToolUse` hook that denies dangerous categories: recursive delete, permission escalation, remote code execution, git destructive operations (`reset --hard`, `push --force`), sensitive path writes

### 8.3 Copilot CLI in CI (Optional Enhancement)

- Use the `-p` flag: `gh copilot -p "prompt"` — without it the CLI blocks waiting for input
- Structured prompts produce parseable artifacts; unstructured produce prose that cannot be automated
- Scope to analysis only — never grant write tools in the CI context
- Cap diff size to mitigate prompt injection via PR diff content

### Phase 8 Verification

- [ ] CI workflow runs on every push/PR
- [ ] Tests run and results are surfaced in CI artifacts
- [ ] Minimum permissions configured (`contents: read`)
- [ ] Build fails when tests fail
- [ ] Timeout configured on all jobs

---

## Phase 9 — Commit History and AI Practice Evidence

*Covers: Part 1 Labs 1–4, 6 | Maps to: Rubric Category 5 (AI-assisted development practice)*

These rubric checks cannot be manufactured at the end — they must be accumulated during the build.

### 9.1 Commit Steadily and Preserve History

- Commit after every meaningful unit of work (each propose-apply-archive cycle, each bug fix, each test addition)
- **Never flatten branches or force-push** — the rubric explicitly checks that commit history is preserved and inspectable
- Use meaningful commit messages; the Developer Agent Skill can generate these

### 9.2 OpenSpec Proposal Iteration Must Be Visible

The rubric checks: "The proposal evolved — it was not backfilled after the build."

This means:
1. Commit `proposal.md` when generated, **before** applying
2. Commit `tasks.md` with items unchecked before applying
3. Commit `tasks.md` again with items checked after verifying
4. If you revise `proposal.md` before applying, that revision must be a separate commit

Commit timestamps reveal retroactive spec generation. Build steadily and commit as you go.

### 9.3 Prompts and Design Notes

Create `docs/ai-practice-log.md` and commit to it throughout the build. Include:
- Prompts used to produce significant outputs (RAPID review prompt, CI diagnostic prompts)
- Structured reasoning exchanges — assumption surfacing, per-step interrogation (Part 1 Lab 4)
- Instances where you rejected or redirected Copilot output
- Observations about where Copilot helped you move faster

The rubric checks that prompts, prompt logs, or design notes are present. This file is the primary evidence artifact.

### 9.4 Prepare Your Rejection Story

The rubric requires: team can articulate at least one instance where they rejected or redirected Copilot output. Prepare a specific example:

1. What did Copilot propose?
2. What was wrong with it?
3. What did you do instead?
4. Why was your alternative correct?

Good examples from the course material:
- Copilot suggested a database schema when you were using in-memory storage
- Copilot generated a tautological test (asserted code equals itself)
- Copilot proposed a design that violated dependency direction
- Copilot invented a financial field value in a spec (e.g., an 8.5% tax rate)
- Copilot added out-of-scope functionality despite explicit out-of-scope declarations

Document in `docs/ai-practice-log.md`.

### Phase 9 Verification

- [ ] Commit history is linear, inspectable, not flattened
- [ ] `proposal.md` committed before `apply` was invoked (timestamps confirm)
- [ ] `tasks.md` shows unchecked → checked progression in commit history
- [ ] `docs/ai-practice-log.md` contains prompts, logs, and design notes
- [ ] Rejection/redirection story documented with specific, concrete example

---

## Phase 10 — Testing Depth and Deployment Readiness

*Covers: Part 3 Labs 12, 17, 18 | Maps to: Rubric Category 3 (Engineering quality)*

### 10.1 Four-Layer Test Suite

**Layer 1 — Tool unit tests** (no agent, no API calls)
Test each tool function directly with mocked dependencies. Cover: happy path, error path (tool unavailable), boundary conditions.

**Layer 2 — Agent structure tests** (using `TestModel`)
No real API calls, no cost, deterministic. Verify: correct `output_type` enforced, tools registered, dependencies wired.

**Layer 3 — Integration tests** (in-memory services, real agent logic)
Use in-memory implementations of all services. Test the full request-to-response flow with real Pydantic validation.

**Layer 4 — Performance/SLA tests**

```python
SLA_LATENCY_MS = 5000
MIN_PASS_RATE = 0.95

def test_golden_dataset_pass_rate():
    results = evaluator.run_suite(GOLDEN_DATASET)
    assert results.pass_rate >= MIN_PASS_RATE, \
        f"Pass rate {results.pass_rate:.2%} below minimum {MIN_PASS_RATE:.2%}"
```

### 10.2 FastAPI Integration

If your capstone exposes an HTTP interface (from Part 3 Lab 18):

- `APIKeyMiddleware` — verify `X-API-Key` header; exclude `/health`, `/docs`, `/openapi.json`
- `RateLimitMiddleware` — sliding window per client IP; order: auth before rate limit
- `/health` endpoint — required for demo day
- `/v1/query` endpoint — agent queries with optional streaming (SSE)
- `/metrics` endpoint — total requests, success rate, avg/p95 latency
- `lifespan` context manager for graceful startup/shutdown

### 10.3 Cost and Evaluation Tracking

Track token usage and estimated cost per request using a `CostTracker`. Alert if average cost per request exceeds a defined threshold. Run your golden dataset through the full evaluation pipeline and record the pass rate in `docs/ai-practice-log.md`.

### Phase 10 Verification

- [ ] Four-layer test suite implemented (tools, agent structure, integration, performance)
- [ ] All golden dataset test cases pass
- [ ] `/health` endpoint returns 200 for demo day
- [ ] Cost tracking captures at least token counts per request

---

## Phase 11 — Demonstration Preparation

*Covers: Part 1 Lab 13 capstone structure | Maps to: Rubric Category 6 (Demonstration and communication)*

### 11.1 Structure the 3–5 Minute Demo

**Section 1 — Context (30 seconds)**
Stakeholder framing first. State the problem in terms a sponsor cares about. "Our agent reduces manual go/no-go decision time from 2 hours to 90 seconds" is stakeholder framing. Lead with outcome, not technology.

**Section 2 — Live demonstration (2 minutes)**
Show the agent processing a real capstone scenario end to end. Show the structured output. Show the `decision`, `rationale`, and `evidence` fields populated with actual content.

**Section 3 — Design choices (1 minute)**
Pick two or three specific choices and explain *why*. Examples:
- "We used Pydantic output models with a required `rationale` field because our spec requires evidence-backed decisions — validation enforces this structurally."
- "We chose the expanded OpenSpec profile for the go/no-go feature because it is an anchor feature with two downstream features depending on its specs."
- "We separated Developer and Reviewer agent skills into separate sessions to prevent confirmation bias during the RAPID review."

**Section 4 — What we'd do differently (30 seconds)**
Be specific. "We would add streaming output to the FastAPI endpoint so the decision rationale builds incrementally rather than waiting for the full response" is specific. "We would improve performance" is not.

### 11.2 Prepare Debrief Question Answers

The rubric checks that you answer the structured debrief question live — do not defer entirely to slides.

Prepare answers for likely questions:
- "Where did GitHub Copilot help you move faster?" → Specific phase or task, quantified if possible
- "Where did you have to step in and correct it?" → The rejection story from Phase 9
- "Walk us through one design decision." → A decision from `design.md`

### 11.3 Stakeholder Framing Checklist

- [ ] Opening states value and outcome before mentioning technology
- [ ] Technical details are in the design-choices section, not the opening
- [ ] No unexplained acronyms in the first minute
- [ ] The demo makes sense to a sponsor who does not know what Pydantic is

### Phase 11 Verification

- [ ] Demo script written and timed (target 3:30–4:30 with buffer)
- [ ] Two or three specific design-choice explanations prepared with reasoning
- [ ] "What would you do differently" answer is specific
- [ ] Three debrief question answers prepared and rehearsed
- [ ] Opening is stakeholder-framed (outcome before technology)

---

## Final Rubric Verification Checklist

Walk through this before Certification Day. Every item maps to a rubric checkbox.

### Category 1 — Agent Functionality and Correctness

- [ ] Agent runs end to end on all defined capstone scenarios without crashing
- [ ] Outputs conform to Pydantic models (`output_type=` enforced, all fields validated)
- [ ] Final decision includes supporting rationale tied to evidence (not asserted — field is populated)
- [ ] Handles test inputs including edge cases (partial data, missing fields, out-of-policy requests)
- [ ] Agent selects appropriate tools with valid arguments — verified via Agent Logs for at least two scenarios
- [ ] Tool docstrings tested with clear-match and overlapping-intent prompts; routing is reliable

### Category 2 — Spec-Driven Design Quality

- [ ] `proposal.md` exists and is coherent for the primary capstone feature
- [ ] `tasks.md` exists with a checklist that reflects actual work completed
- [ ] `design.md` present for non-trivial design decisions (or written justification for absence)
- [ ] Spec deltas in `openspec/specs/` match what was built (`/opsx-verify` confirms)
- [ ] Pydantic output models match the spec definitions in `openspec/specs/`

### Category 3 — Engineering Quality

- [ ] Tests cover each tool function (direct call — not just through the agent class)
- [ ] Tests cover decision logic and edge cases including partial-data scenarios
- [ ] Error handling on every tool call with a defined fallback path
- [ ] Input and output guardrails implemented (schema validation + refusal/escalation paths)
- [ ] No hardcoded secrets or credentials (`git grep` confirms clean)
- [ ] Code is readable — naming, structure, comments where they earn their place

### Category 4 — RAPID Controls Execution

- [ ] `docs/rapid-peer-review.md` produced via the GitHub Copilot RAPID peer-review prompt
- [ ] All six RAPID Code Work Product criteria addressed in the artifact
- [ ] Summary recommendation present (approved / approved with conditions / not approved)
- [ ] `docs/go-no-go-checklist.md` completed with all six sections filled
- [ ] Rationale is evidence-backed (references specific test results and ITC.009 findings)
- [ ] (Brownfield only) Agent's go/no-go output compared to team's checklist; alignment and divergence articulated

### Category 5 — AI-Assisted Development Practice

- [ ] `.github/copilot-instructions.md` present, coherent, reflects the project (not the starter template)
- [ ] Commit history preserved and inspectable — no flattened branches, no force-pushes
- [ ] `docs/ai-practice-log.md` (or equivalent) contains prompts, logs, or design notes
- [ ] OpenSpec proposal iteration visible in commit history — proposal evolved, not backfilled after build
- [ ] Team can articulate at least one instance of rejected/redirected Copilot output (documented in log)
- [ ] Team can articulate where Copilot helped and where it required correction (prepared for debrief)

### Category 6 — Demonstration and Communication

- [ ] Demo script timed at 3–5 minutes
- [ ] Demo explains why specific design choices were made (not just what)
- [ ] "What we'd do differently" answer is specific and time-bounded
- [ ] Debrief question answers prepared and rehearsed (not deferred to slides)
- [ ] Opening framed for a stakeholder/sponsor audience (outcome before technology)

---

## Out of Scope (Reminder)

These are deliberately not graded — do not spend capstone time on them:

- Visual polish, slide design, presentation aesthetics
- Lines of code or commit count
- Individual contribution tracking within a team
- RAPID controls beyond ITC.009 and ITC.004
- OpenSpec lifecycle hygiene (archival formatting, index maintenance)
- Production deployment readiness

---

## Key Concepts Quick Reference

| Concept | Source Labs | Capstone Phase |
|---|---|---|
| Supervision level (tight vs. checkpoint) | P1 Lab 1 | Phase 9 — how you supervised Copilot during the build |
| Plan agent before irreversible operations | P1 Lab 1 | Phase 5 — before tool implementation |
| `#codebase` for cross-file review and audit | P1 Labs 2, 3 | Phase 6 — coverage audit, code review |
| Structured 4-section prompts | P1 Lab 4 | Phase 7 — RAPID review and CI diagnostic prompts |
| Five-layer config hierarchy | P1 Lab 5 | Phase 0 — entire configuration foundation |
| Cloud agent via GitHub Actions | P1 Lab 6 | Phase 8 — CI/CD integration |
| MCP tool schema and description design | P1 Lab 7 | Phase 5 — tool docstring design |
| Tool security (modal + preToolUse hook) | P1 Lab 8 | Phase 8 — CI hardening |
| Feature scaffolding with baseline sketch | P1 Lab 9 | Phase 5 — initial project structure |
| Root-cause vs. symptom fix | P1 Lab 10 | Phase 6 — debugging test failures |
| Test classification (genuine/trivial/tautological/mirrored) | P1 Lab 11 | Phase 6 — test quality audit |
| CI/CD with Copilot CLI (`-p` flag) | P1 Lab 12 | Phase 8 — CI workflow design |
| Unix composability + deny list hooks | P1 Lab 13 | Phase 8 — diagnostic scripts |
| OpenSpec propose-apply-archive | P2 Labs 1–3 | Phases 1–4 — all spec work |
| Expanded profile + verify command | P2 Lab 4 | Phase 4 — anchor features |
| Hand-written specs + AI review | P2 Lab 5 | Phase 3 — spec precision |
| Pydantic AI agent instantiation + async | P3 Labs 1–2 | Phase 5 |
| Structured output with `output_type=` | P3 Labs 3–4 | Phase 5 |
| Tool design patterns + ToolResponse | P3 Labs 5–6 | Phase 5 |
| Dependency injection + Protocol interfaces | P3 Labs 7–8 | Phase 5 |
| Conversational memory (`message_history=`) | P3 Lab 9 | Phase 5 (if multi-turn) |
| Streaming output (`run_stream`) | P3 Lab 10 | Phase 10 (optional) |
| Guardrails + PII redaction | P3 Lab 11 | Phase 5 |
| Evaluation + cost tracking | P3 Lab 12 | Phase 10 |
| Multi-step orchestration with circuit breakers | P3 Labs 13–14 | Phase 5 (complex agents) |
| Multi-agent delegation (capability-based routing) | P3 Labs 15–16 | Advanced — if scope permits |
| Testing with TestModel + golden dataset | P3 Lab 17 | Phase 6 |
| FastAPI deployment + middleware + lifespan | P3 Lab 18 | Phase 10 |