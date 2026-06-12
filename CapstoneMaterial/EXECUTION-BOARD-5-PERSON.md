# FDE Capstone 5-Person Execution Board

This is the team-based execution plan for a 5-person squad attacking the capstone in 2 working days.

## Team roles and ownership

### Role 1: Project Lead (PL)
- Overall coordinator and human gate owner
- Scope lock and out-of-scope approval
- Proposal and archive approval gates
- Final go/no-go decision
- Demo narrative and presentation owner
- Daily standup facilitator

### Role 2: Spec and Architecture Lead (ARCH)
- OpenSpec initialization and lifecycle
- Proposal and design artifact review
- Spec coherence and dependency validation
- Architecture and design decision documentation
- RAPID peer review ownership
- Reference to other roles on spec questions

### Role 3: Engineering Lead (ENG)
- Core implementation of agent, endpoints, models
- Code review and refactoring
- Test architecture and coverage planning
- Tool and guardrail implementation
- Mentors DEV on design patterns
- Responsible for working code end-to-end

### Role 4: Quality and Compliance Lead (QA)
- Guardrail pipeline design and validation
- Security and input/output validation
- Test case design and mutation testing
- RAPID security findings assessment
- Evidence artifact assembly for go/no-go
- Pydantic model and validation testing

### Role 5: DevOps and Evidence Lead (OPS)
- CI/CD workflow setup and hardening
- Test execution and result artifact collection
- AI practice log management and evidence gathering
- Commit history and repository hygiene
- Performance and cost tracking setup
- Final artifact verification and checklist

## Task ownership matrix

| Phase | PL | ARCH | ENG | QA | OPS |
|-------|----|----|----|----|-----|
| Scope lock | own | consult | input | - | - |
| Phase 0 config | - | own | input | own | own |
| OpenSpec init | approve | own | - | - | - |
| Propose cycle | approve | own | - | - | track |
| Implementation | - | - | own | support | track |
| Test design | - | - | lead | own | support |
| RAPID review | - | own | input | own | assemble |
| Go/no-go | own | input | input | own | assemble |
| CI/CD | - | input | - | - | own |
| Demo prep | own | - | - | - | support |

Key: own = primary responsibility, approve = gate/decision, input = provides info, support = assists, track = monitors/logs

## 2-day sprint breakdown

### Day 1: Foundation and First Cycle (8 hours)

**Hour 0-1 (8:00-9:00) — Kick-off and scope lock**

- PL: Lead scope lock session with ARCH and ENG
- ARCH: Document scope and out-of-scope boundaries
- QA: Prepare acceptance criteria checklist
- OPS: Set up repo structure and monitoring
- ENG: Review project requirements

Checkpoint: Scope agreed, documented, no scope creep flags

**Hour 1-2 (9:00-10:00) — Phase 0 setup (parallel work)**

- ARCH + QA: Review and finalize .github/copilot-instructions.md, AGENTS.md, skills
- ENG: Set up local dev environment and verify imports
- OPS: Configure CI workflow and test harness
- PL: Validate that config reflects project specifics

Checkpoint: Config validated by PL, ENG can run tests, OPS CI is ready

**Hour 2-3 (10:00-11:00) — OpenSpec initialization**

- ARCH: Run openspec init and configure context
  - Command: `openspec --version`, `openspec init`, `openspec config profile expanded`
  - Why now: OpenSpec must be initialized before propose/apply lifecycle commands can run.
  - Expected result files: `openspec/config.yaml`, `openspec/specs/`, `openspec/changes/`
  - Validate now: open `openspec/config.yaml` and confirm context block reflects project scope.
  - If wrong: rerun `openspec init` from repo root and reload VS Code.
- ENG: Review config.yaml and understand constraints
  - Expected result file: `openspec/config.yaml` reviewed and acknowledged in standup notes.
- OPS: Commit initial state and start evidence log
  - Expected result file: `docs/ai-practice-log.md` has initialization entry.
- QA: Prepare spec review checklist
  - Expected result file: QA checklist notes added to `docs/rapid-peer-review.md` draft section.
- PL: Approve context block
  - Approval output: explicit go-ahead recorded in team notes before `/opsx-propose`.

Checkpoint: openspec/config.yaml approved, artifacts logged

**Hour 3-5 (11:00-1:00 lunch) — Propose and review**

- ARCH: Run `/opsx-explore` then `/opsx-propose` for first change
  - Why now: explore captures current behavior, propose turns it into executable spec artifacts.
  - Expected result files: `openspec/changes/<change-id>/proposal.md`, `openspec/changes/<change-id>/design.md`, `openspec/changes/<change-id>/tasks.md`
  - Validate now: confirm each task in `tasks.md` has a done condition and target file.
  - If wrong: rerun `/opsx-propose` with scope correction before PL review.
- ENG + QA: Review proposal, specs, design, tasks in parallel
  - ENG checks design approach matches architecture and implementation feasibility.
  - QA checks completeness, ambiguity, and testability of acceptance criteria.
  - Expected output: review comments logged and mapped to specific lines in proposal/design/tasks.
- ARCH: Reconcile feedback and prepare for apply
  - Expected result file: revised `tasks.md` with clarified acceptance criteria.
- PL: Approve proposal and specs
  - Approval output: gate approval recorded before `/opsx-apply`.
- OPS: Log proposal version and review comments
  - Expected result file: `docs/ai-practice-log.md` proposal review entry.

Checkpoint: Proposal approved with no invented values, QA sign-off

**Hour 5-7 (1:00-3:00) — Apply and verify**

- ENG: Implement tasks from approved task list
  - Command: `/opsx-apply` (use `/opsx-continue` if apply was interrupted or partial)
  - Expected result files: source and test files listed in `openspec/changes/<change-id>/tasks.md`
  - Validate now: run `pytest -q` after each significant task group.
  - If wrong: pause new tasks, fix failing contract/tests, then continue.
- QA: Parallel: design test skeletons matching spec
  - Expected result files: `tests/test_decision_model.py`, `tests/test_guardrails.py`, `tests/test_tools.py`, `tests/test_health.py` (as applicable)
- ARCH: Prepare verify command
  - Command queued: `/opsx-verify`
  - Expected output docs: `docs/rubric-evidence-map.md`, `docs/rapid-peer-review.md`
- OPS: Track implementation progress
  - Expected result file: progress entries in `docs/ai-practice-log.md`
- PL: Check-in at midpoint (hour 6)
  - Decision output: continue, correct, or narrow scope based on evidence.

Checkpoint: Code is working, tests are passing

**Hour 7-8 (3:00-4:00) — Archive and Day 1 wrap**

- ARCH: Run `/opsx-verify` and resolve gaps
  - Why now: verify confirms implementation matches proposal before lifecycle closure.
  - Expected result files: `docs/rubric-evidence-map.md`, `docs/rapid-peer-review.md`
  - Validate now: each requirement has code and test evidence.
- ENG: Final code polish and test run
  - Command: `pytest -q`
  - Expected result: clean pass before archive.
- OPS: Commit all work and update practice log
  - Expected result file: `docs/ai-practice-log.md` updated with Day 1 summary.
- ARCH: Run `/opsx-archive`
  - Why now: archive merges deltas into source-of-truth specs.
  - Expected result files: `openspec/specs/*` updated, change moved to `openspec/changes/archive/`
  - Validate now: archived change no longer in active changes root.
- PL: Daily standup and Day 2 planning
  - Decision output: confirm Day 2 quality gate priorities and ownership.

Checkpoint: First cycle complete, specs archived, all tests passing

### Day 2: Quality Controls and Release (8 hours)

**Hour 8-9 (8:00-9:00) — RAPID peer review**

- QA: Draft RAPID review against code from Day 1
- ARCH: Provide spec reference evidence
- ENG: Provide code walkthrough context
- OPS: Assemble file inventory and change summary
- PL: Review and approve RAPID draft

Checkpoint: RAPID peer review complete with six criteria addressed

**Hour 9-10 (9:00-10:00) — Go/no-go preparation**

- QA: Draft go/no-go checklist with test results
- ARCH: Provide spec coverage evidence
- ENG: Provide test output and code quality notes
- OPS: Assemble all artifacts and links
- PL: Final decision and sign-off

Checkpoint: Go/no-go checklist complete with evidence

**Hour 10-11 (10:00-11:00) — CI/CD and final validation**

- OPS: Run full CI pipeline, validate pass/fail logic
- ENG: Spot-check any CI issues
- QA: Verify guardrails are exercised in CI
- ARCH: Validate artifact collection
- PL: Confirm CI green

Checkpoint: CI pipeline running, artifacts uploading, build fails correctly on test failure

**Hour 11-12 (11:00-12:00 lunch) — Edge cases and stress test**

- QA: Run partial-data scenarios and stress tests
- ENG: Support QA with edge case fixes if needed
- OPS: Log results and any gaps
- ARCH: Review for spec drift
- PL: Accept risk or request fixes

Checkpoint: Edge cases covered or documented as known limitations

**Hour 12-14 (12:00-2:00) — Evidence and documentation finalization**

- OPS: Finalize ai-practice-log.md with entries from both days
- ARCH: Complete rubric-evidence-map.md with verified locations
- QA: Ensure all security findings are resolved
- ENG: Code review pass for readability
- PL: Review all docs for stakeholder readiness

Checkpoint: All docs complete and coherent

**Hour 14-15 (2:00-3:00) — Demo preparation**

- PL: Lead demo script refinement with ARCH and ENG
- ARCH: Provide design choice talking points
- ENG: Live demo walkthrough
- QA: Prepare rejection/correction story for debrief
- OPS: Time and validate demo is 3-5 minutes

Checkpoint: Demo timed, rehearsed, stakeholder-framed

**Hour 15-16 (3:00-4:00) — Final gate and handoff**

- PL: Run final conjunctive checklist
- ARCH: Confirm spec-to-code alignment
- ENG: Confirm code is working and committed
- QA: Confirm all security and policy checks cleared
- OPS: Confirm artifacts are in place and CI is green

Checkpoint: All rubric categories verified complete, team ready for certification

## Daily standup format (15 min, 8:00 and 3:00)

**Morning standup (8:00):**

1. PL: Today's priorities and critical path
2. Each role reports:
   - Yesterday completed
   - Today blockers or dependencies
   - Confidence on time
3. PL: Adjusts priorities if needed

**Afternoon standup (3:00):**

1. PL: Progress against plan
2. Each role: end-of-day status
3. PL: Tomorrow readiness or Day 2 pivot if needed

## Handoff protocol

Critical handoffs (require explicit approval):

1. ARCH → PL: Proposal and specs (hour 3-4)
2. ENG → QA: Code and test suite (hour 5-6)
3. QA → ARCH: Test evidence (hour 6)
4. ARCH → PL: Archive confirmation (hour 8)
5. QA → PL: RAPID review (hour 9)
6. All → PL: Go/no-go (hour 10)
7. All → PL: Demo readiness (hour 15)

For each handoff:

1. Sender completes their work
2. Sender notifies receiver with evidence links
3. Receiver reviews and provides feedback within 15 min
4. Sender reconciles or escalates to PL
5. PL approves and unblocks next phase

## Parallel work streams

To minimize elapsed time, work in these streams simultaneously:

**Stream A: Spec and Design (ARCH lead)**
- OpenSpec initialization
- Propose cycle
- Spec review and refinement

**Stream B: Implementation (ENG lead)**
- Code skeleton and core logic
- Tool and guardrail implementation
- Test structure design

**Stream C: Quality (QA lead)**
- Security and compliance review
- Test case design
- Guardrail validation

**Stream D: Evidence and CI (OPS lead)**
- Config and CI pipeline
- Artifact collection setup
- Practice log and traceability

**Stream E: Gate and Release (PL lead)**
- Scope approval
- Proposal approval
- Final go/no-go

Synchronization points (all streams wait):

1. After hour 2: Phase 0 config complete
2. After hour 3: OpenSpec initialized
3. After hour 4: Proposal approved
4. After hour 6: Tests passing
5. After hour 8: Day 1 complete, archive confirmed
6. After hour 10: Go/no-go approved
7. After hour 15: Demo ready

## Success criteria by role

### PL success
- Scope locked and adhered to
- All gates executed on time
- Final go/no-go decision made with evidence
- Demo delivered and rehearsed
- Team stayed coordinated with no surprises

### ARCH success
- OpenSpec lifecycle completed cleanly
- Proposal is coherent and spec-driven
- No spec drift between proposal and archive
- RAPID review is thorough and evidence-backed
- Design decisions are documented

### ENG success
- One complete end-to-end scenario working
- Code is clean, readable, and tested
- All acceptance criteria from spec are met
- No blockers on QA or OPS
- Hands off working code that passes all tests

### QA success
- Guardrails are tested and working
- Tool failures are handled gracefully
- Edge cases and partial-data scenarios are covered
- RAPID review identifies and clears all findings
- Go/no-go evidence is airtight

### OPS success
- CI/CD pipeline is functional and truthful
- All artifacts are collected and linked
- Practice log is complete with evidence
- Commit history is clean and inspectable
- Rubric evidence map is accurate

## Risk management

**Risk: Scope creep**

- Mitigation: PL enforces out-of-scope boundary every standup
- Escalation: If new work is discovered, defer to Day 2 hour 15 or future iterations

**Risk: ARCH and ENG diverge on design**

- Mitigation: ARCH and ENG sync after hour 2 on architecture patterns
- Escalation: PL mediates if disagreement blocks code

**Risk: Tests don't pass by hour 6**

- Mitigation: QA joins ENG at hour 5 to help debug
- Escalation: PL decides whether to defer some tests to Day 2 or add hours

**Risk: RAPID review finds blocking security issues**

- Mitigation: QA reviews code in parallel during hour 5-6
- Escalation: PL decides go/no-go or requires fixes before Day 2 close

**Risk: CI fails unexpectedly**

- Mitigation: OPS tests CI pipeline at end of hour 2
- Escalation: OPS and ENG debug during hour 11 slack time

## Tools and communication

**Synchronous (real-time):**
- Slack or Teams for blockers
- Daily standups (15 min, 8:00 and 3:00)
- Code review PRs with 15-min turnaround

**Asynchronous:**
- Shared docs (proposal, specs, RAPID, go/no-go)
- GitHub commits and logs
- Practice log (shared Google Doc or wiki)

**Decision log:**
- Decisions recorded in standup notes
- Scope changes logged immediately
- Risk escalations noted with timestamps

## Contingency moves (use if behind)

If behind by hour X:

**1 hour behind (hour 5):**
- Defer one test type to Day 2
- Run only happy-path tests overnight, error paths Day 2

**2 hours behind (hour 6):**
- Defer RAPID review to first 2 hours of Day 2
- Run Day 2 until 5:00 PM

**3+ hours behind (hour 7):**
- Defer demo to hour 15-16 of Day 2 only
- Escalate to stakeholder: capstone ready but demo is pre-recorded

## Post-capstone review checklist

After all work is complete, confirm:

- [ ] PL: Scope was locked and never reopened
- [ ] ARCH: Every spec point has code evidence
- [ ] ENG: Every test passed and committed
- [ ] QA: Every finding in RAPID was resolved
- [ ] OPS: Every artifact is linked and traceable
- [ ] Team: Commit history is linear and inspectable
- [ ] Team: Practice log documents at least one Copilot correction
- [ ] Team: Demo was delivered on time and stakeholder-framed
