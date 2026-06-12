# FDE Capstone Project — Complete Implementation Guide

> **How to use this guide:** This document synthesizes every concept from Parts 1, 2, and 3 into a single, ordered implementation path. Follow the phases in sequence — each one builds on the last. Use the "Key Concepts" callouts as quick reminders; follow the linked notes for full detail.

---

## The Big Picture

```
PART 1 — Copilot Mastery         PART 2 — Spec-Driven Dev         PART 3 — AI Agent Engineering
────────────────────────         ──────────────────────────        ──────────────────────────────
How to USE AI tools well    →    How to PLAN & SPEC features   →   How to BUILD AI agent systems
(supervisor mindset)             (OpenSpec workflow)               (Pydantic AI + FastAPI)
```

A capstone project combines all three: you build an AI agent application, you use OpenSpec to plan each feature, and you use Copilot effectively at every step — with proper supervision, configuration, testing, and CI/CD.

---

## Phase 0 — Project Foundations

> Before writing a single line of code, set up your environment, Copilot configuration, and spec-driven tooling.

Foundations are about eliminating decision-making debt before work begins. Every configuration file you create here shapes Copilot's behavior for the entire project. Getting this right upfront means you spend the rest of the capstone giving Copilot useful constraints rather than fighting its defaults or cleaning up scope drift it introduced because it had no guardrails.

### 0.1 Repository & Copilot Configuration

**Concept: Layered Configuration Engineering.** Copilot's behavior is not fixed — it is shaped by a stack of configuration files you author. Repo-wide conventions live in `copilot-instructions.md`, path-specific rules live in `.instructions.md` files with `applyTo:` globs, and autonomous-agent guardrails live in `AGENTS.md`. These are not the same thing: style rules belong in instructions files, harm-prevention rules belong in `AGENTS.md`. A rule in the wrong file either fires when it shouldn't or doesn't fire when it should. Content Exclusion eliminates noise from Copilot's context window so every token it reads is signal, not generated output or lock files.

Set up your layered Copilot configuration stack first. Every file you create here shapes Copilot's behavior for the rest of the project.

| File | Purpose |
|------|---------|
| `.github/copilot-instructions.md` | Repo-wide conventions: language, framework, naming, test runner, response shapes |
| `.github/instructions/*.instructions.md` | Path-scoped rules with `applyTo:` globs (e.g., backend rules only for `backend/**`) |
| `AGENTS.md` | Autonomous-execution guardrails: which directories are off-limits, which actions need confirmation, mandatory pre-action checks |
| Content Exclusion (GitHub Settings) | Exclude `build/`, `dist/`, `__pycache__/`, lock files, vendor directories from Copilot's context window |
| `.github/skills/` | Agent Skills for recurring workflows (e.g., "add a new endpoint", "credential scan before write") |

**Key rules for `copilot-instructions.md`:**
- Name the tech stack explicitly (e.g., FastAPI, Python 3.11, pytest, Pydantic AI)
- Name testing conventions (pytest, not unittest)
- State scope discipline: "do not add dependencies the brief did not request"

**Key rules for `AGENTS.md`:**
- `Never edit committed migrations — add new ones`
- `Pause and confirm if the change spans more than two top-level directories`
- `Before any schema change, state whether a new migration is required`

> **P1 Reference:** Lab 5 (Custom Configuration), Lab 13 (Composability Capstone)

---

### 0.2 OpenSpec Initialization

**Concept: Spec-Driven Development Setup.** OpenSpec introduces structure around AI-assisted feature work by separating exploration, specification, and implementation into distinct phases with explicit handoffs between them. The `openspec/config.yaml` context block is the most important thing you write during initialization — it is prepended to every future command and tells the agent what stack you're using, what constraints apply, and what's out of scope. Without it, the agent guesses; with it, the agent operates within your architecture.

```bash
npm install -g @openspec/cli
openspec init
# Reload VS Code after init so slash commands are registered
```

Edit `openspec/config.yaml` immediately:

```yaml
schema: spec-driven
context: |
  Stack: Python 3.11, FastAPI, Pydantic AI, uv
  Architecture: single-service agent application
  Constraints: no new dependencies without explicit approval
  Test framework: pytest
  Out of scope: GraphQL, gRPC, synchronous database patterns
```

> The `context:` block is prepended to every OpenSpec command. Writing it well is the highest-leverage configuration task in Part 2.

> **P2 Reference:** Lab 1 (Foundations & First Cycle)

---

## Phase 1 — Core Agent Architecture

> Build the foundational agent structure before adding features. Use OpenSpec to spec each piece, Copilot with structured prompts to implement.

This phase is where all three course parts intersect for the first time. You use Part 2's OpenSpec workflow to specify the agent's structure before a line is written, Part 1's supervised agent execution habits to implement it safely, and Part 3's Pydantic AI patterns to write the actual code. The order matters — spec first, implement second, archive third — because structure is expensive to undo once thirty files are arranged around it.

### 1.1 Spec the Basic Agent Shell (OpenSpec Propose)

**Concept: Explore → Clear → Propose (Context Hygiene).** The draft-and-clear pattern is the foundational habit of Spec-Driven Development. Exploration answers "what is here?" while specification answers "what should change?" — they must happen in separate context windows or the agent blends existing code observations with desired changes, producing specs that describe the current system rather than the intended one. Here we use the `explore` command to document the starting state, then deliberately clear context before proposing so the spec reflects intent, not observations.

**Practice: Draft-and-Clear Pattern**
1. Run `/opsx-explore` with a scope hint to understand your starting codebase
2. Review the exploration document at `openspec/context/`
3. **Clear context** before proposing — do not pollute the spec phase with exploration context
4. Run `/opsx-propose` with a clear intent and explicit out-of-scope statements

**Intent text template for the agent shell:**
```
Create a Pydantic AI agent shell with:
- Agent class with model configuration via AI_MODEL env var
- AgentDependencies dataclass grouping database, cache, and config
- Protocol-based service interfaces for DatabaseClient and CacheClient
- Dependency factory function (create_dependencies())
- Basic /health and /v1/query endpoints in FastAPI

Out of scope: authentication middleware, rate limiting, streaming, multi-agent patterns
```

**Review all four proposal artifacts before applying:**
- `proposal.md` — verify in-scope / out-of-scope are correct
- `specs/` — check ADDED markers; reject any REMOVED that shouldn't be there
- `design.md` — confirm the technical approach matches your architecture
- `tasks.md` — read it as an ordered plan; push back on steps that touch unauthorized files

> **P1 Reference:** Lab 4 (Structured Reasoning), Lab 9 (Feature Scaffolding)
> **P2 Reference:** Lab 2 (Exploring, Proposing & Specifying)

---

### 1.2 Implement with Supervised Agent Mode (Copilot)

**Concept: Plan Before Execute — Supervision as a Deliberate Choice.** Agent Mode can implement large changes autonomously, but autonomy without supervision is where scope drift, unauthorized file changes, and silent assumption introduction happen. The core Part 1 habit is: always use Plan Agent to produce a reviewable plan before execution begins, interrogate each destructive step, and review every proposed diff against the plan before accepting. A plan you can read is a plan you can redirect cheaply — an execution you have to stop midway is expensive to unwind. Supervision level is not a property of Copilot; it is a property of your attention.

When you run Apply (or use Copilot Agent Mode to implement from tasks.md):

**Use Plan Agent first:**
> "Before writing any code, produce a structured implementation plan with: (1) assumptions and how to verify them, (2) file inventory with every file's role and every file that references it, (3) ordered sequence of changes with co-updated call sites, (4) verification steps after each move."

**Interrogate destructive steps** with:
> "What calls this file? How did you verify (grep, semantic search, reading the file)? If the answer is empty, what is your confidence and how would you escalate if wrong?"

**Diff review checklist for every proposed change:**
- [ ] Code matches the plan step
- [ ] No unauthorized files touched
- [ ] No unauthorized dependencies added
- [ ] No unauthorized assumptions introduced

> **P1 Reference:** Lab 1 (Guided Multi-Step Coding), Lab 4 (Structured Reasoning)

---

### 1.3 Core Agent Code Patterns (Pydantic AI)

**Concept: Immutable Agent + Runtime Dependency Injection.** The Pydantic AI `Agent` is configured once at construction and varied entirely through injected dependencies at call time. This is the same inversion-of-control principle as constructor injection in OOP: the agent declares what it needs (`deps_type`), and the caller provides the instance (`deps=`). This design makes the same agent object reusable across contexts and testable with mocks. The three-tier model pattern (`AI_MODEL_FAST` / `AI_MODEL` / `AI_MODEL_CAPABLE`) is a deployment convention — not a Pydantic AI feature — that lets you tune cost and capability per task type by changing only environment variables.

**Agent construction:**
```python
from pydantic_ai import Agent
from pydantic_ai.models import ModelSettings
import os

agent = Agent(
    os.getenv("AI_MODEL", "openai:gpt-4o-mini"),
    system_prompt="You are a helpful assistant.",
    deps_type=AgentDependencies,
    model_settings=ModelSettings(temperature=0.2, max_tokens=2048),
)
```

**Three-tier model pattern** (set in environment):
- `AI_MODEL_FAST` — cheap, fast (simple lookups)
- `AI_MODEL` — balanced default (most tasks)
- `AI_MODEL_CAPABLE` — most capable (planning, complex reasoning)

**Dependency injection:**
```python
@dataclass
class AgentDependencies:
    database: DatabaseClient
    cache: CacheClient
    config: AgentConfig

# At call time:
result = agent.run_sync(prompt, deps=create_dependencies())
```

**Dynamic system prompts:**
```python
@agent.system_prompt
def add_context(ctx: RunContext[AgentDependencies]) -> str:
    return f"User tier: {ctx.deps.config.user_tier}"
```

> **P3 Reference:** Lab 1 (Basic Agent), Lab 2 (Prompts & Configurations), Lab 7 (Managing Dependencies)

---

### 1.4 Archive and Continue

**Concept: Archive as the Unit of Delivery.** A feature is not done in OpenSpec until it is archived. Archiving merges the change's delta specs into the source-of-truth `openspec/specs/` directory so every future proposal starts from an accurate baseline. Skipping this step causes spec drift — future proposals won't know what the system already does and will either re-specify existing behavior or produce contradictions you won't catch until they're already in the diff. The archive is the commit to the spec record; without it, you're writing code against an incomplete map.

After the core shell is implemented and tests pass:

```bash
openspec archive agent-shell
```

Archiving is mandatory. Future proposals that don't archive will produce spec drift — they won't know what the system already does and will re-specify existing behavior.

> **P2 Reference:** Lab 1 (Foundations & First Cycle — archive definition)

---

## Phase 2 — Tools & Structured Output

Tools and structured output are how an agent goes from generating prose to taking actions and returning data your code can actually use. This phase covers three interconnected concepts: how to design tool schemas so the agent calls them reliably, how to constrain agent output to validated Pydantic models instead of strings, and how to keep the OpenSpec workflow running as new features are added on top of each other. All three must happen together — a well-designed tool with no spec is a feature that may drift; a well-specced feature with a poorly described tool is a feature the agent can't invoke correctly.

### 2.1 Tool Design (MCP / Agent Tools)

**Concept: The Docstring Is the Routing Decision.** In both MCP tool design (Part 1) and Pydantic AI tool registration (Part 3), the tool's description is what the agent reads to decide whether and how to call the tool. A vague docstring produces a tool that never gets called or gets called for the wrong prompts. This section also covers the critical security split between read tools (stateless, `@agent.tool_plain`, no side effects) and write tools (`@agent.tool`, require permission checks, idempotency keys, and structural path enforcement). Describing a write tool as safe doesn't make it safe — code-level enforcement does.

**Tool docstring is the routing decision:**
```python
@agent.tool_plain
def get_order_status(order_id: str) -> dict:
    """
    Look up the current status and details of an order by its ID.
    Returns order data including status, items, and timestamps.
    Use when the user asks about a specific order.
    Do NOT use for listing all orders or searching by customer.
    """
```

**Write tool markers (P1 MCP principles applied to P3 tools):**
```python
@agent.tool
def update_order(ctx: RunContext[AgentDependencies], order_id: str, status: str) -> dict:
    """
    WRITE: Updates the status of an order. Modifies persistent state.
    Do NOT use as part of a read or display flow.
    Requires admin permission in ctx.deps.
    """
    if not ctx.deps.has_admin:
        return ToolResponse.err("PERMISSION_DENIED", "Admin required").model_dump()
    ...
```

**`ToolResponse` envelope pattern:**
```python
class ToolResponse(BaseModel):
    success: bool
    data: Optional[Any] = None
    error: Optional[ToolError] = None

    @classmethod
    def ok(cls, data): return cls(success=True, data=data)

    @classmethod
    def err(cls, code, message): return cls(success=False, error=ToolError(code=code, message=message))
```

**Security rules for every tool:**
- Read tools: `@agent.tool_plain` (no RunContext needed, no side effects)
- Write tools: `@agent.tool` (need RunContext for permission check and idempotency key)
- Path arguments: validate against an allowlist — reject `../` patterns in code, not just description
- Least-privilege: the tool (and its backing service client) has exactly the access it needs

> **P1 Reference:** Lab 7 (MCP Tool Design), Lab 8 (MCP Tool Security)
> **P3 Reference:** Lab 5 (Custom Tool Integration), Lab 6 (Tool Design Patterns)

---

### 2.2 Structured Output

**Concept: Typed, Validated Agent Output.** By default an agent returns a string. Setting `output_type=` changes that to a validated Pydantic model instance — the agent generates JSON, Pydantic validates it against the schema, and `result.data` is a typed object your code can use immediately without parsing. `Field` constraints declare bounds declaratively; `@field_validator` adds arbitrary Python logic for constraints that can't be expressed as ranges. When validation fails, Pydantic AI sends the error back to the model for self-correction (up to `retries=N` times). For data extraction scenarios where input quality varies, the three-tier pattern (strict → confidence-scored → partial) routes to the appropriate schema based on expected input quality.

When the agent needs to return typed data (not just prose):

```python
class AnalysisResult(BaseModel):
    sentiment: str
    score: float = Field(ge=0, le=10)
    summary: str = Field(min_length=10)
    needs_review: bool

    @field_validator("score")
    def score_in_range(cls, v):
        if v < 0 or v > 10:
            raise ValueError("Score must be 0–10")
        return v

agent = Agent(
    "openai:gpt-4o",
    output_type=AnalysisResult,
    retries=2,  # auto-retry on validation failure
)
```

**Three-tier extraction pattern** (for document/data extraction):
- `StrictSchema` — all required fields, use when input quality is high
- `ConfidenceSchema` — each field wrapped with a confidence score, use when input quality is uncertain
- `PartialSchema` — all-optional fields + quality metadata, use as fallback for noisy input

```python
try:
    result = strict_agent.run_sync(text, retries=2)
except UnexpectedModelBehavior:
    result = partial_agent.run_sync(text)
```

> **P3 Reference:** Lab 3 (Structured Outputs), Lab 4 (Data Extraction)

---

### 2.3 Propose Each Feature Through OpenSpec

**Concept: Expanded Profile for Anchor Features.** Not every feature warrants the same level of spec scrutiny. The core profile generates all four artifacts at once; the expanded profile adds deliberate review gates between each one. Use the expanded profile for any feature that other features will reference — because errors in anchor specs propagate to every dependent feature. The `ff` (fast-forward) command is not a shortcut born of laziness; it is the deliberate choice to trust a proposal you've reviewed and skip per-artifact gates. The key financial-field rule: any calculation, rate, or formula left unspecified in the intent will be invented by the agent, and invented numbers are always wrong in production.

For every new feature (tools, endpoints, data models), run a propose-apply-archive cycle:

1. **Clear context** from any prior session
2. **Write intent** — be explicit about financial fields, rate formulas, calculation rules (ambiguity here causes invented values)
3. **Propose** with the expanded profile for features other features will depend on:
   ```
   openspec config profile expanded
   /opsx-new  →  review proposal.md  →  /opsx-continue  →  review specs/  →  /opsx-continue  →  ...
   ```
4. **Use `ff`** (fast-forward) only when you've reviewed the proposal and trust the intent fully
5. **Apply**, then **verify**, then **archive**

**Spec marker rules:**
- `ADDED` — new behavior not in the system before
- `MODIFIED` — existing spec point that changed; reference the prior spec ID: `[MODIFIES SPEC-XXX-001]`
- `REMOVED` — rare; if you see this on an add-feature cycle, **stop and investigate**

> **P2 Reference:** Lab 3 (Implementation Patterns), Lab 4 (Expanded Workflow)

---

## Phase 3 — Memory, Streaming, and Guardrails

By this point the agent handles single-turn interactions with typed output and tools. Phase 3 adds the three capabilities that make it feel like a real application: memory so the agent can hold a conversation, streaming so users see output as it generates rather than waiting for a complete response, and guardrails so dangerous or low-quality responses are caught before reaching users. These three work independently of each other but are typically deployed together in a production agent endpoint.

### 3.1 Conversational Memory

**Concept: Memory as a Pattern You Implement.** Pydantic AI agents are stateless by default — every call is independent. Memory is not built into the framework because different applications need different memory strategies, and the framework stays out of the way. You implement it using the `message_history=` parameter at call time. The three strategies (full history, sliding window, summary-based) represent different tradeoffs between simplicity and scalability. The critical implementation detail is always using `result.new_messages()` to accumulate only the current turn — not `all_messages()`, which would double-count history on every call.

```python
# Sliding window (bounded, simple)
class SlidingWindowMemory:
    def __init__(self, max_turns=10): ...
    def add_turn(self, messages): ...
    def apply(self) -> list[ModelMessage]: ...

# Pass history at call time:
result = await agent.run(prompt, message_history=memory.apply())
memory.add_turn(result.new_messages())  # accumulate with new_messages(), not all_messages()
```

**Memory strategy decision:**
| Strategy | Use when |
|----------|---------|
| Full history | Short sessions where context must be preserved perfectly |
| Sliding window | Standard chatbot; early context is expendable |
| Summary-based | Long sessions; semantic essence matters more than verbatim recall |

> **P3 Reference:** Lab 9 (Conversational Memory)

---

### 3.2 Streaming

**Concept: Perceived Latency vs. Actual Compute.** Streaming doesn't change what the agent computes — it changes when the user sees it. The model does the same amount of work either way; streaming delivers the first token in milliseconds instead of making the user wait for the full response. For agent applications, this difference between 300ms to first word and 3 seconds to full response is the difference between feeling responsive and feeling broken. `delta=True` yields only new text (right for printing incrementally to a terminal or appending to a chat UI), while `delta=False` yields the full accumulated text so far (right for a text field that displays the growing response).

```python
async with agent.run_stream(prompt, deps=deps) as response:
    async for chunk in response.stream_text(delta=True):
        print(chunk, end="", flush=True)
```

- `delta=True` — yields only new text (incremental print, terminal)
- `delta=False` — yields full accumulated text so far (UI text box update)

For FastAPI SSE endpoints:
```python
async def generate():
    async with agent.run_stream(prompt) as response:
        async for chunk in response.stream_text(delta=True):
            yield f"data: {json.dumps({'chunk': chunk})}\n\n"
    yield "data: [DONE]\n\n"

return StreamingResponse(generate(), media_type="text/event-stream")
```

> **P3 Reference:** Lab 2 (Streaming), Lab 10 (Interactive Agent with Streaming), Lab 18 (FastAPI Deployment)

---

### 3.3 Output Guardrails

**Concept: Defense-in-Depth Around Every Agent Call.** Guardrails are not trust substitutes — they are a defense layer that catches common failures before they reach users. The four-stage pipeline wraps every agent call with structured checkpoints: input validation fails fast before spending any model tokens, output validation retries low-quality responses with a correction prompt, and PII redaction (always last, never earlier) strips sensitive patterns the model may have generated even from non-sensitive input. The order is deliberate and must not be changed — PII redaction before the agent call would miss model-generated PII; output validation before the agent call makes no sense.

Build a 4-stage pipeline around every agent call:

```
Input Validation → Agent Call → Output Validation (retry) → PII Redaction
```

**Stage 1 — Input validation (fail fast, before spending tokens):**
- Length check (max chars)
- Prompt injection pattern match (regex: "ignore previous instructions", "jailbreak", etc.)
- Empty input check

**Stage 2 — Agent call**

**Stage 3 — Output validation with correction retry:**
```python
for attempt in range(max_retries):
    result = agent.run_sync(prompt)
    validation = output_guardrails.validate(result.data)
    if validation.passed:
        break
    prompt += f"\n[Previous response failed: {validation.reason}. Please correct.]"
```

**Stage 4 — PII redaction (always last):**
```python
redacted, pii_found = pii_detector.redact_pii(response_text)
# Apply BEFORE returning to caller
```

> **P3 Reference:** Lab 11 (Output Guardrails)

---

## Phase 4 — Multi-Agent Patterns (If Applicable)

Multi-agent architecture should only be added when a single agent genuinely cannot handle the task complexity. The two patterns covered here — sequential workflow orchestration for dependent steps and parallel delegation for independent tasks — solve different problems and must not be confused. Using parallel delegation for dependent tasks produces incorrect results because each task starts without the prior task's output. Using sequential for independent tasks wastes latency by waiting for results that could have been computed concurrently.

Only add multi-agent architecture when a single agent genuinely can't handle the task complexity.

### 4.1 Workflow Orchestration (Sequential)

**Concept: Explicit State Machine for Dependent Agent Steps.** A multi-step workflow is a sequence of focused agent calls where each step's output feeds the next step's prompt. The `WorkflowContext` + `WorkflowStep` pattern makes that data flow explicit and auditable: every step stores its result under a named key (`step_<name>_result`), subsequent steps reference it in a prompt template, and the orchestrator tracks `StepStatus` so failed steps automatically cascade into SKIPPED downstream — failures never propagate silently. Condition functions let you make steps optional based on prior results, turning a linear pipeline into a branching one.

Use `WorkflowContext` + `WorkflowStep` for dependent multi-step agent pipelines:

```
Step 1: draft → stores step_draft_result
Step 2: edit  → reads {step_draft_result} in prompt template → stores step_edit_result
Step 3: review → condition: only if len(step_edit_result) > 50
```

**`StepStatus` flow:** PENDING → RUNNING → COMPLETED | FAILED | SKIPPED

- FAILED = attempted, exhausted retries
- SKIPPED = condition=False or dependency not COMPLETED

**Key rule:** if a `depends_on` step is not COMPLETED, the dependent step is SKIPPED automatically.

> **P3 Reference:** Lab 13 (Workflow Orchestration), Lab 14 (Robust Orchestration)

---

### 4.2 Multi-Agent Delegation

**Concept: Capability-Based Routing with Parallel Execution.** When specialized agents handle different task types, routing determines which one handles each task. The `AgentCapability` enum makes capabilities type-safe and refactorable — a string `'code_review'` scattered across ten files is fragile; an enum value is caught by the type checker. `TaskRouter` selects the highest-priority capable agent for single tasks, and `asyncio.gather()` runs independent tasks concurrently across capable agents using hash-based round-robin distribution. The prerequisite for parallelization is always validated independence: if Task B needs Task A's output, they are dependent and must run sequentially.

```python
class AgentCapability(Enum):
    TEXT_ANALYSIS = auto()
    CODE_REVIEW = auto()
    SUMMARIZATION = auto()
    ...

# Route to highest-priority capable agent:
agent = router.find_agent(AgentCapability.TEXT_ANALYSIS)

# Independent tasks: parallel with asyncio.gather()
results = await asyncio.gather(*[delegate(task) for task in independent_tasks])

# Dependent tasks: sequential with context passing
for task in dependent_tasks:
    context["prior_result"] = prior_result
    result = sequential_delegation(task, context)
```

**Critical distinction:**
- Independent tasks → parallel delegation
- Dependent tasks → sequential delegation with context dict

> **P3 Reference:** Lab 15 (Multi-Agent Delegation), Lab 16 (Manager-Worker System)

---

## Phase 5 — Testing

> Testing is where P1, P2, and P3 concepts converge. Build this in parallel with every feature, not at the end.

Testing an AI agent requires a different strategy than testing conventional code. The model's output is non-deterministic, so you can't assert exact strings — but you can assert structure (did it return the right type?), tool behavior (does the tool return the right data?), and regression coverage (does the test suite catch deliberate bugs?). These three questions map to three different testing tools, all of which belong in your project.

### 5.1 Agent Structure Tests (P3 Pattern)

**Concept: Test Structure Separately from Quality.** `TestModel` replaces the real LLM backend with a deterministic test double that returns minimal valid responses — no API calls, no cost, fully offline. It tests that the agent is wired correctly: tools are registered, `output_type` is accepted without error, system prompts execute. It cannot tell you whether responses are helpful or accurate. That requires a real model and belongs in periodic quality evaluations, not in the CI unit test suite that runs on every commit.

```python
from pydantic_ai.models.test import TestModel

def create_test_agent():
    return Agent(TestModel(), output_type=MyOutputType, ...)

# Tests structure (tool registration, output types, system prompts)
# Does NOT test response quality — that requires a real model
```

### 5.2 Tool Unit Tests (Fastest, Most Precise)

**Concept: Tool Functions Are Plain Python — Test Them That Way.** The most common testing mistake in agent development is only testing tools through the agent. Tool functions are ordinary Python functions with inputs and outputs — extract the logic and test it directly with `assert` statements. This approach is faster (no model invocation overhead), more targeted (a failure points to the exact line), and fully deterministic. `MagicMock` satisfies Protocol-based interfaces automatically, so you don't need to write stub database or cache classes.

Test tool functions directly — bypass the agent entirely:

```python
def test_get_order_status_found():
    mock_deps = MagicMock()
    mock_deps.database.query.return_value = {"id": "123", "status": "pending"}
    result = get_order_status_logic("123", mock_deps)
    assert result["success"] is True
    assert result["data"]["status"] == "pending"
```

### 5.3 Mutation Testing (P1 Pattern Applied to P3)

**Concept: Proving Tests Actually Catch Bugs.** A test that always passes proves nothing. Tautological tests re-compute the expected value using the same formula as the implementation — they assert the code equals itself, so they pass even when the formula is wrong. Trivial tests assert so little they provide no regression signal. One-round mutation testing is the fastest way to expose both: introduce a deliberate bug (flip a condition, change a constant) and verify that at least one test fails. If nothing fails, that test is not protecting you. This is the same discipline from Part 1's test suite generation lab, applied directly to the tests you've written for your agent.

After generating tests with `/tests`, do a one-round mutation test:
1. Introduce a deliberate bug in one function (flip a condition, change a constant)
2. Run the test suite
3. If no test fails → that test is tautological or trivial — it cannot catch regressions

> **P1 Reference:** Lab 11 (Automated Test Suite Generation)
> **P3 Reference:** Lab 17 (Testing with Simulated Backends)

### 5.4 Golden Dataset

**Concept: A Curated Benchmark You Own.** Auto-generated tests are convenient but not authoritative. The golden dataset is a hand-curated collection of inputs with known expected behaviors — the bar the agent must always clear. Unlike test generation, the golden dataset only changes when you make a deliberate decision to change expected behavior. It's the difference between a test suite that tracks your current code and a test suite that enforces your requirements. If pass rate drops after a change, either a regression was introduced or the expected outputs need a deliberate, documented update.

Build a `fixtures.py` with a curated `GOLDEN_DATASET` of known-good cases:

```python
GOLDEN_DATASET = [
    TestCase(input="...", expected_output_type=SomeModel, description="..."),
    ...
]
```

Run the golden dataset after every agent change. If pass rate drops, either a bug was introduced or expected outputs need a deliberate update.

### 5.5 Code Review with `#codebase` (P1 Pattern)

**Concept: Repository-Wide Review Catches What File-Level Review Misses.** Single-file review is blind to cross-file inconsistencies — naming that's inconsistent across modules, constants duplicated in two files with different values, a shared helper called differently by different callers. Using `#codebase` widens the review lens to the entire repository at once. The discipline here is making an explicit Accept / Modify / Reject decision on every finding — not passively scrolling suggestions. A finding without an explicit decision is not a review; it's just reading.

Before merging any feature:
```
#codebase  Review for cross-file inconsistencies, duplicated constants, naming violations,
           and any test that appears tautological or trivial.
```

Accept, Modify, or Reject every finding explicitly — do not passively scroll.

> **P1 Reference:** Lab 2 (Code Review and Refinement)

---

## Phase 6 — CI/CD Integration

CI/CD is where Part 1's Copilot CLI knowledge meets the shared pipeline. The central principle from Part 1 applies directly here: Copilot in CI must be an analysis tool, never an action tool. Analysis reads code and reports findings; action modifies code, approves PRs, or merges branches. That constraint must be structural — the pipeline must be built so Copilot cannot take action regardless of how it is prompted, not just told not to.

### 6.1 Copilot CLI in Pipeline

**Concept: LLM as Analyzer with Consistent, Parseable Output.** The Copilot CLI's `-p` flag enables non-interactive use: it reads the prompt from stdin and writes output to stdout. A structured prompt (explicit output format, numbered categories) produces a parseable artifact that downstream pipeline steps can act on programmatically — an unstructured prompt produces conversational prose that can't be reliably parsed. The `continue-on-error: true` + final `exit 1` pattern is the correct way to keep the build truthful: the first allows the analysis to complete and upload its artifact before any failure is signaled, and the second ensures the build actually fails when real findings exist rather than silently passing.

```yaml
- name: Copilot analysis
  continue-on-error: true    # don't abort before artifact upload
  run: |
    git diff origin/main...HEAD | head -c 4096 \
      | gh copilot suggest -p \
          "Analyze this diff. Output format: numbered list. Categories:
           1. Security findings  2. Logic errors  3. Missing tests
           4. Convention violations. If none, output: No findings."
    echo "$?" > /tmp/copilot_exit

- name: Upload analysis
  uses: actions/upload-artifact@v3
  with:
    name: copilot-analysis
    path: /tmp/copilot_output.txt

- name: Fail if findings
  run: |
    if grep -q "1\." /tmp/copilot_output.txt; then exit 1; fi
```

**Pipeline rules:**
- `continue-on-error: true` + explicit `exit 1` keeps the build truthful
- Cap diff size (4096 chars) to reduce prompt injection surface
- Copilot CLI in CI is **analysis only** — never action — structural constraint, not instruction
- Minimum permissions: read-only token for analysis jobs

> **P1 Reference:** Lab 12 (CI/CD Integration with Copilot CLI)

---

### 6.2 Cloud Agent for Complex Features (GitHub Issues)

**Concept: Issue Quality Bounds Cloud Agent Output.** When you assign a GitHub issue to the cloud agent, the issue is the prompt. A well-scoped issue with numbered acceptance criteria, explicit out-of-scope statements, and linked specs gives the agent the constraints it needs to produce an implementation that requires minimal correction. The PR review discipline is equally important: read the agent's self-review first to know what it flagged, then review the diff independently against acceptance criteria — the self-review can anchor your attention toward things the agent already noticed and away from things it didn't. The valuable findings are usually the ones the agent didn't flag.

For features complex enough for the cloud agent:

**Good issue anatomy:**
```markdown
## Objective
[One sentence: what this feature does]

## Acceptance Criteria
1. [Specific, verifiable criterion]
2. [Specific, verifiable criterion]

## Out of Scope
- Do not modify [file/directory]
- Do not add [dependency]

## References
- Linked spec: openspec/specs/[feature].md
```

**PR review discipline:**
- Read the cloud agent's self-review first (to know what it flagged)
- Review the diff independently against acceptance criteria (not against the self-review)
- One PR comment per finding, one specific change per comment
- Approval only when every acceptance criterion is met

> **P1 Reference:** Lab 6 (GitHub Native Workflows)

---

## Phase 7 — Deployment

Deployment is where all prior components come together into a running service. The lifecycle manager handles startup and shutdown symmetrically. The agent handles queries. The guardrails protect the endpoint. The middleware enforces authentication and rate limiting. The health and metrics endpoints give the infrastructure visibility. Security is not an afterthought — every item in the checklist below corresponds to a specific failure mode introduced earlier in the course.

### 7.1 FastAPI Application Structure

**Concept: Symmetric Lifecycle and Counterintuitive Middleware Order.** FastAPI's `lifespan` context manager guarantees symmetric startup/shutdown — code before `yield` runs on startup, code after runs on shutdown, with no way to reach one without the other. Middleware order is the most common deployment mistake: FastAPI reverses the `add_middleware` call order at runtime, so the last middleware added is the outermost (runs first). Authentication must run before rate limiting so unauthenticated requests are rejected before consuming a rate limit slot, and the `/health` endpoint must always be excluded from authentication so Kubernetes probes and load balancers can reach it.

```python
@asynccontextmanager
async def lifespan(app: FastAPI):
    await lifecycle.initialize()    # startup
    yield
    await lifecycle.shutdown()      # shutdown

app = FastAPI(lifespan=lifespan)
app.add_middleware(APIKeyMiddleware)      # added first = runs inner (auth first)
app.add_middleware(RateLimitMiddleware)  # added second = runs outer

@app.get("/health")           # No auth — required by K8s probes
@app.post("/v1/query")        # API key required
@app.get("/metrics")          # Performance telemetry
```

**Middleware order (FastAPI reverses add order):**
> Add APIKey first, RateLimit second → auth runs first at request time. Unauthenticated requests never consume rate limit slots.

### 7.2 Security Checklist for Deployment

**Concept: Connecting Every Security Rule Back to Its Failure Mode.** Each item in this checklist corresponds to a known failure mode covered in earlier labs: hardcoded API keys violate least-privilege (P1 MCP security), missing PII redaction exposes user data at the API boundary (P3 guardrails), absent `preToolUse` hooks mean prompt injection can redirect agent tool calls (P1 MCP security), and auth on `/health` blocks Kubernetes probes causing infinite pod restart loops (P3 deployment). Running through this list before deployment is the habit that keeps all the earlier security work from being undone by a single missing checkbox.

- [ ] `APIKeyMiddleware` on all non-health endpoints
- [ ] Rate limiting per client IP (sliding window)
- [ ] API key from environment variable, never hardcoded
- [ ] `/health`, `/docs`, `/openapi.json` excluded from auth (load balancer + K8s access)
- [ ] `preToolUse` hooks enforcing tool boundaries if agent has tool access in API
- [ ] PII redacted before responses leave the application
- [ ] Minimum permissions on all service accounts

> **P3 Reference:** Lab 18 (Deploying with FastAPI and Monitoring)

---

## The Conjunctive Merge Gate

**Concept: All Conditions Must Hold — Not Most.** The merge gate is conjunctive: every condition must be simultaneously true. This is different from a checklist you work through and declare "good enough." Each condition guards a different failure mode — archived specs catch spec drift, verified acceptance criteria catch implementation gaps, resolved security findings catch vulnerabilities, active configuration catches config drift, and passing CI catches regressions. Satisfying four out of five means exactly one failure mode is unguarded. "Not most. Not almost. Every condition."

Before merging any feature branch, **all** of the following must be simultaneously true:

| Gate | Check |
|------|-------|
| **Spec archived** | `openspec/changes/archive/` contains the feature with timestamp |
| **Acceptance criteria** | Every criterion from the issue/spec verified (use Reviewer skill if applicable) |
| **Security findings** | Zero unresolved security findings from Copilot CLI pipeline |
| **Configuration active** | All config layers (copilot-instructions, AGENTS.md, skills) verified live |
| **CI passing** | All tests green, Copilot CLI analysis clean |

> "Not most. Not almost. Every condition." — P1 Lab 13

---

## Quick Reference: Concept-to-Implementation Map

| Concept | Where it lives | Lab reference |
|---------|---------------|---------------|
| Supervision levels (tight vs checkpoint) | Your attention discipline | P1-L1 |
| Plan before execute | Copilot Plan Agent → propose intent | P1-L1, P1-L4 |
| Repo-wide code review | `#codebase` prompt in chat | P1-L2 |
| Context engineering | `copilot-instructions.md` + `.instructions.md` | P1-L5 |
| Autonomous guardrails | `AGENTS.md` | P1-L5 |
| Spec-driven workflow | OpenSpec propose → apply → archive | P2-L1 thru L5 |
| Core agent + DI | Pydantic AI `Agent` + `deps_type` | P3-L1, P3-L7 |
| Model settings | `ModelSettings(temperature, max_tokens)` | P3-L2 |
| Streaming | `agent.run_stream()` | P3-L2, P3-L10 |
| Structured output | `output_type=PydanticModel` | P3-L3 |
| Tool registration | `@agent.tool` / `@agent.tool_plain` | P3-L5, P3-L6 |
| Tool security | `preToolUse` hooks + path allowlists | P1-L8, P3-L6 |
| Conversational memory | `message_history=` + memory strategy | P3-L9 |
| Output guardrails | 4-stage pipeline + PII redaction | P3-L11 |
| Multi-step workflow | `WorkflowOrchestrator` + `WorkflowStep` | P3-L13 |
| Multi-agent delegation | `TaskRouter` + `AgentCapability` | P3-L15 |
| Testing agent structure | `TestModel` + direct tool tests | P3-L17 |
| Testing quality | Golden dataset + mutation test | P1-L11, P3-L17 |
| CI/CD integration | Copilot CLI `-p` flag + structured prompt | P1-L12 |
| Deployment | FastAPI + middleware + health/metrics | P3-L18 |

---

## Common Pitfalls to Avoid

| Anti-Pattern | Correct Practice |
|-------------|-----------------|
| Exploring in the same context as proposing | Clear context between explore and propose |
| Skipping archive | Archive every feature; spec drift is silent |
| Accepting Copilot's "done" claim | Verify with test runs and dual search (`#codebase` + `Ctrl+Shift+F`) |
| Writing a confirming docstring | Interrogate with `/explain`; look for code-path evidence |
| Tautological tests | Run mutation tests; a test that doesn't catch a deliberate bug is not protecting you |
| Descriptive safety only | Enforce structurally (code-level path checks, `preToolUse` hooks) |
| Single `exit 1` at CI end | `continue-on-error: true` + final `exit 1` = truthful build |
| Write tool without permission check | `@agent.tool` with `ctx.deps.has_admin` check in code |
| Auth on `/health` endpoint | Load balancers and K8s probes can't add API keys — always exclude |
| Same session implements and reviews | Role separation: Developer session vs. Reviewer session |

---

*This guide covers all 13 labs from Part 1, all 5 labs from Part 2, and all 18 labs from Part 3.*
