# Capstone Team Plan - Team Lychee

**Capstone Week:** Jun 15-19, 2026  
**Format:** 6 parallel tracks, 5 people, 5-minute demo

## Capstone Project - Role-Based Work Plan

## Role A - Architect / Designer

**Skills:** System thinking, documentation, Pydantic models

1. Define the domain and scenario  
   What problem does the agent solve?
2. Architecture diagram  
   Which agents exist, how they communicate, and data flow
3. Design all Pydantic schemas  
   Input/output models, ToolResponse envelopes, structured outputs
4. Define the dependency contract  
   What goes in `deps_type` (DB, cache, config, etc.)
5. Define guardrail rules  
   What is blocked on input? What gets redacted on output?
6. Write all system prompts  
   One per specialist agent - persona, rules, constraints
7. Demo script  
   Write the 5-minute presentation flow and talking points

## Role B - Agent Developer

**Skills:** Python, Pydantic AI, async programming

1. Build the main agent  
   `Agent(model, system_prompt, deps_type, output_type)`
2. Build specialist agents  
   Research, writing, analysis agents if multi-agent
3. Implement all tools  
   `@agent.tool` functions - lookup, search, write operations
4. Dynamic system prompts  
   `@agent.system_prompt` + `RunContext` for context-aware behavior
5. Conversational memory  
   Message history, sliding window or summary strategy
6. Streaming support  
   `agent.run_stream()` for token-by-token output
7. Wire up dependency injection  
   Connect factory -> deps -> agent -> tools

## Role C - Orchestration and Resilience

**Skills:** Python, async, error handling patterns

1. Task router  
   Route incoming queries to the right specialist agent
2. Multi-step workflow  
   Sequential steps with state passing between agents
3. Manager-worker pattern  
   Manager decomposes -> workers execute -> manager aggregates
4. Retry logic and fallbacks  
   Primary fails -> retry -> fallback agent
5. Circuit breaker  
   Stop hitting a failing service after N failures
6. Timeout management  
   Do not hang forever on a slow LLM call
7. Idempotency  
   Same request twice -> same result, no duplicate side effects
8. Graceful shutdown  
   Finish in-flight requests before stopping

## Role D - Tester / Evaluator

**Skills:** pytest, metrics, analytical thinking

1. Mock backends  
   Fake DB, fake API, fake LLM responses for testing
2. Unit tests  
   Each tool works correctly (happy path + error cases)
3. Integration tests  
   Full workflow end-to-end with mocked LLM
4. Golden dataset  
   10-20 test questions with expected answers
5. Quality metrics  
   Accuracy, relevance, consistency scoring
6. Cost tracking  
   Tokens per request, cost per model tier
7. Performance report  
   Latency, token counts, pass rates - formatted for demo
8. Guardrail tests  
   Verify blocked inputs stay blocked, PII gets redacted

## Role E - API and Deployment Engineer

**Skills:** FastAPI, HTTP, monitoring, infrastructure

1. FastAPI service  
   `/query` endpoint, request/response models
2. Auth and rate limiting  
   API key verification, per-key rate limits
3. Streaming endpoint  
   SSE or chunked response for token-by-token
4. Health check endpoint  
   `/health` - reports agent + dependency status
5. Monitoring middleware  
   Log every request with correlation IDs, latency, tokens
6. Error responses  
   Standardized error format (4xx, 5xx)
7. CORS and security headers  
   Production-ready HTTP config
8. Demo environment  
   Get it running for the live presentation

## Role F - Presentation and PPT Creator

**Skills:** Visual design, storytelling, PowerPoint/Slides

1. Slide deck creation  
   5-7 slides max: problem, architecture, demo highlights, metrics, learnings
2. Architecture diagram (visual)  
   Clean, polished version of Architect's diagram for slides
3. Screen recording (backup)  
   Record the full demo flow in case live demo fails
4. Demo script and transitions  
   Who says what, when to switch speakers, cue points
5. Metrics visualization  
   Charts/tables for test results, cost, latency - from Tester's data
6. Dry run coordination  
   Schedule and run a timed rehearsal with the full team
7. Final polish  
   Consistent formatting, team branding, speaker notes

## How the 6 Roles Connect

```mermaid
flowchart TD
    A["A: Architect<br/>schemas, prompts, architecture"]
    B["B: Agent Developer"]
    C["C: Orchestration and Resilience"]
    E["E: API and Deployment"]
    D["D: Tester<br/>validates everything works"]
    F["F: PPT Creator<br/>packages it all for the demo"]

    A -->|hands off designs| B
    A -->|hands off designs| C
    A -->|hands off designs| E

    B -->|integrates with| C
    B -->|feeds integrated system| D
    C -->|feeds integrated system| D
    E -->|feeds integrated system| D

    D -->|results feed into| F
```

1. **A -> B, C, E:** Architect delivers schemas, prompts, and diagrams. Developers use them as contracts.
2. **B -> C:** Agent Developer delivers working agents. Orchestration wires them together.
3. **B + C -> E:** Working agent system gets wrapped in FastAPI by the Deploy engineer.
4. **B + C + E -> D:** Tester validates the integrated system (can start with mocks on day 1).
5. **All -> F:** PPT Creator collects diagrams, metrics, and demo scripts from everyone and packages the final presentation.
