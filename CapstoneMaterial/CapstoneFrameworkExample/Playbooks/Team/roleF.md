# Role F Runbook - Presentation and PPT Creator

## Objective
Convert technical delivery into a clear, timed, evidence-backed 5-minute capstone story.

Role F welcome note:
Hello Role F. You are the final translator between engineering depth and evaluator understanding. Your structure, pacing, and clarity can elevate the entire team’s score.

## Rubric ownership
- Primary: Category 6 Demonstration and Communication
- Supporting: Category 5 AI-Assisted Development Practice
- Supporting: Category 4 RAPID Controls Execution

## Inputs you need
1. Architecture and design story from Role A.
2. Implementation and resilience highlights from Roles B and C.
3. Test and quality evidence from Role D.
4. API and CI readiness proof from Role E.

## Outputs you must deliver
1. Slide deck with clear narrative.
2. Timed speaker flow and transitions.
3. Evidence-linked demo script.
4. Fallback demo plan.

## Phase-by-phase execution

How to use this runbook:
1. Read the phase coach note first.
2. Build claims from evidence, not assumptions.
3. Time every section and refine transitions.
4. Rehearse fallback flow until it feels natural.

### Phase 0 - Story framing (Day 4)

Coach note:
This setup phase should take around 20-30 minutes. You are building the narrative skeleton that everything else hangs on.

- [ ] Define objective, storyline, and rubric order for presentation.
  Status: Not Started | Owner: PL | ETA: 20m | Notes: use problem -> solution -> proof -> outcome.
  Why now: story skeleton must exist before slide content generation.
  Command purpose: Run this command to complete the required step for this phase and generate verifiable evidence before moving forward.
  Run this command now:
  ```text
  /opsx-explore
  ```
  Expected result files:
  1. docs/demo-script.md
  2. docs/rubric-evidence-map.md
  Validate immediately: each rubric category appears at least once in story outline.
  Pass if: outline includes named sections covering at least 4 of 6 rubric categories.
  Fail if: outline is missing major categories or lacks evidence anchors.
  If result is wrong: rebalance outline to include missing category evidence.

  Prompt purpose: This prompt turns the current phase objective into concrete output with file-aware guidance. We use it here to reduce ambiguity, keep work aligned to specs and rubric expectations, and produce evidence-ready artifacts before handoff.

  Copilot prompt for this phase:
  ```
  You are an expert Technical Product Storytelling Lead. Your task is to define a compelling 5-minute
  capstone narrative that is evidence-backed and rubric-aligned. Here is your context:

  INPUT EVIDENCE:
  [Paste key proof points from docs/rubric-evidence-map.md and docs/demo-script.md]

  AUDIENCE AND TIMEBOX:
  [Describe evaluators and strict 5-minute timing constraints]

  Your task:
  1. Build the story arc in this order: problem -> approach -> proof -> outcome
  2. Map each major claim to concrete evidence source(s)
  3. Prioritize clarity for non-engineer evaluators while preserving technical credibility

  Generate:
  - Story outline with section timing
  - Claim-to-evidence mapping table
  - Top 3 narrative risks and mitigations

  Format: concise presentation blueprint with verifiable anchors.
  ```

### Phase 1 - Build presentation package (Day 5)

Coach note:
Expect 40-60 minutes for slide and script assembly. Keep one core message per slide and attach proof for each claim.

- [ ] Create 5-7 slide sequence and map each claim to evidence.
  Status: Not Started | Owner: PL | ETA: 40m | Notes: keep slide text concise and proof-centered.
  Why now: this converts technical artifacts into reviewer-ready communication.
  Command purpose: Run this command to complete the required step for this phase and generate verifiable evidence before moving forward.
  Run this command now:
  ```text
  /opsx-continue
  ```
  Expected result files:
  1. docs/demo-script.md
  2. docs/rubric-evidence-map.md
  3. docs/ai-practice-log.md
  Validate immediately: every major claim has at least one file reference.
  If result is wrong: remove unsupported claim or request evidence from owning role.

  Prompt purpose: This prompt turns the current phase objective into concrete output with file-aware guidance. We use it here to reduce ambiguity, keep work aligned to specs and rubric expectations, and produce evidence-ready artifacts before handoff.

  Copilot prompt for this phase:
  ```
  You are an expert Demo Presentation Architect. Your task is to convert technical delivery into a
  reviewer-ready slide narrative. Here is your context:

  STORY OUTLINE:
  [Paste Phase 0 narrative output]

  TECHNICAL EVIDENCE SOURCES:
  [Paste key file/test references from Roles A-E]

  TEAM HANDOFF ORDER:
  [Describe presenter sequence and who covers which section]

  Your task:
  1. Design a 5-7 slide deck with one core message per slide
  2. Attach explicit proof references to each major slide claim
  3. Write speaker transitions for smooth role handoffs
  4. Keep language accessible for mixed technical/non-technical audience

  Generate:
  - Slide-by-slide content plan
  - Speaker notes with transitions
  - Evidence callouts per slide

  Format: delivery-ready and aligned to 5-minute time constraint.
  ```

### Phase 2 - Rehearsal and timing (Day 5)

Coach note:
Reserve 30-45 minutes for timed rehearsal and likely Q&A prep. Tight timing and confident transitions are the difference between good and excellent delivery.

- [ ] Run timed rehearsal and finalize transitions plus likely Q&A responses.
  Status: Not Started | Owner: PL | ETA: 30m | Notes: target 3-5 minutes with one backup path.
  Why now: rehearsal identifies weak transitions and unsupported claims.
  Command purpose: Run this command to complete the required step for this phase and generate verifiable evidence before moving forward.
  Run this command now:
  ```powershell
  pytest -q
  uvicorn src.main:app --reload
  ```
  Expected result files:
  1. docs/demo-script.md
  2. docs/ai-practice-log.md
  Validate immediately: live demo path and fallback path both execute.
  If result is wrong: switch to scripted fallback flow and shorten technical depth.

  Prompt purpose: This prompt turns the current phase objective into concrete output with file-aware guidance. We use it here to reduce ambiguity, keep work aligned to specs and rubric expectations, and produce evidence-ready artifacts before handoff.

  Copilot prompt for this phase:
  ```
  You are an expert Demo Coach and Delivery Lead. Your task is to harden delivery timing,
  response confidence, and failure recovery for live presentation. Here is your context:

  CURRENT SCRIPT:
  [Paste docs/demo-script.md draft]

  LIVE DEMO PATH:
  [Paste commands and expected outputs for runtime demo]

  KNOWN WEAK AREAS:
  [Paste sections that run long, lack evidence, or have risky transitions]

  Your task:
  1. Tighten script timing to 3-5 minutes total
  2. Generate likely evaluator Q&A with strong evidence-based answers
  3. Produce fallback transitions for demo interruptions or runtime failure
  4. Preserve confidence and narrative continuity under time pressure

  Generate:
  - Revised timed script
  - Q&A prep sheet (question, answer, evidence anchor)
  - Fallback transition lines for top 3 disruption scenarios

  Format: speaker-friendly, realistic, and rehearsal-ready.
  ```

### Phase 3 - Final package handoff (Day 5)

Coach note:
Plan 20-30 minutes for final lock and handoff. Make sure any presenter can run the sequence even under demo-day pressure.

- [ ] Deliver final script, speaking order, and contingency plan.
  Status: Not Started | Owner: PL | ETA: 20m | Notes: final package must be executable by any designated speaker.
  Why now: this is the final pre-demo handoff gate.
  Command purpose: Run this command to complete the required step for this phase and generate verifiable evidence before moving forward.
  Run this command now:
  ```text
  /opsx-verify
  ```
  Expected result files:
  1. docs/demo-script.md
  2. docs/rubric-evidence-map.md
  3. docs/go-no-go-checklist.md
  Validate immediately: final package contains run order, timing, and fallback section.
  If result is wrong: rerun rehearsal for missing section and update script before sign-off.

  Prompt purpose: This prompt turns the current phase objective into concrete output with file-aware guidance. We use it here to reduce ambiguity, keep work aligned to specs and rubric expectations, and produce evidence-ready artifacts before handoff.

  Copilot prompt for this phase:
  ```
  You are an expert Capstone Delivery Manager. Your task is to finalize a complete run-of-show
  package that any presenter can execute reliably. Here is your context:

  FINAL SCRIPT AND SLIDE PLAN:
  [Paste finalized docs/demo-script.md and slide sequence]

  EVIDENCE AND GATE STATUS:
  [Paste final rubric-evidence-map and go/no-go status]

  SPEAKER AVAILABILITY:
  [Describe which team members are available and backup presenters]

  Your task:
  1. Finalize speaking order and section ownership
  2. Confirm evidence alignment for every key claim
  3. Define contingency actions for speaker or runtime disruptions
  4. Produce a single handoff-ready presentation package

  Generate:
  - Final run-of-show checklist
  - Speaker assignment table with backups
  - Contingency plan summary

  Format: operationally clear, fast to execute, and evaluator-ready.
  ```

---

## SUCCESS TIPS FOR ROLE F

1. Start with evidence, then craft narrative around it.
2. Keep one central message per slide.
3. Avoid architecture depth that does not affect rubric scoring.
4. Time every section; overrun is a scoring risk.
5. Build a fallback path before final rehearsal.
6. Use file-linked proof language: "as shown in docs/...".
7. Ask role owners to validate claims before final lock.
8. End with outcome and decision-readiness, not implementation detail.

## Handoffs

Handoff from Roles A-E:
1. Architecture highlights, implementation summary, quality metrics, and release status.

Handoff to team and gate owner:
1. Final presentation package.
2. Speaker-by-speaker run order.
3. Backup contingency flow.

## Completion checklist

1. Deck and script are coherent and timed.
2. Evidence references are complete.
3. Demo and fallback paths are validated.
4. Team can answer likely evaluator questions.
5. Final sign-off received.


