# FedEx_Cohort1_Capstone_Presentation_v1.1


---

## Slide 1

FEDEX FDE PROGRAM  .  COHORT 1

AI Agent
Development Capstone

Week 3, onsite in Memphis. Build Monday to Thursday, present Friday.


---

## Slide 2

THE BIG PICTURE

One project, start to finish

For the past two weeks you learned the pieces. This week you assemble them into a single working AI agent against a realistic FedEx scenario, then put it through FedEx quality gates before you present it.

This is a synthesis project, not a set of labs.

There are no isolated exercises. Every task you do feeds one deliverable.

AI Agent Development Capstone  .  FDE Program


---

## Slide 3

WHAT YOU BUILD

A working agent, in a team

1

Team of 4 to 5

You build together and are graded as a team.

2

A multi-tool PydanticAI agent

Takes a real input, returns a structured, validated decision with a rationale.

3

Two FedEx quality gates

A peer review and a Go/No-Go, the checkpoints a FedEx developer hits before shipping.

4

A live team demonstration

You present the working agent on Friday.

AI Agent Development Capstone  .  FDE Program


---

## Slide 4

YOUR TOOLKIT

You already know these

CODING ASSISTANT

GitHub Copilot

Agent Mode in VS Code. Your pair-programmer for the whole build.

SPEC WORKFLOW

OpenSpec

Propose, specify, implement, verify. The spec is your fast path.

AGENT FRAMEWORK

PydanticAI

Agents, tools, structured outputs, dependency injection, testing.

LANGUAGE AND ENVIRONMENT

Python

The sandbox is pre-configured with everything the agent needs to run.

AI Agent Development Capstone  .  FDE Program


---

## Slide 5

TWO TRACKS

Build new, or integrate

A

Greenfield

Procurement and Vendor Intelligence Agent. Designed and built from scratch.

B

Brownfield

Release Readiness and Dependency Risk Agent. Integrated into an existing system.

Both tracks build the same kind of agent and meet the same bar. They differ in what you are asked to do.


---

## Slide 6

TRACK A  .  GREENFIELD

Procurement and Vendor Intelligence

Given a purchase request, the agent runs four checks and returns approve, deny, or escalate with an evidence-backed rationale.

1

Budget

Does the amount exceed the cost center's remaining budget?

2

Vendor duplication

Is this vendor already contracted for the same category?

3

Policy compliance

Does the request break a procurement policy?

4

Risk

Is there a flag that warrants escalation instead of a direct call?

The agent is advisory. A procurement officer still decides. All data is mocked and provided. You scaffold from your OpenSpec spec forward.

AI Agent Development Capstone  .  FDE Program


---

## Slide 7

TRACK B  .  BROWNFIELD

Release Readiness and Dependency Risk

Integrate an agent into an existing CI/CD pipeline. It weighs four signals and returns go, no-go, or conditional-go.

1

Dependency scan

Known CVEs or deprecated packages

2

CI results

Failures or skips in blocking categories

3

Blocker tickets

Open tickets tagged release blocker

4

Changelog coherence

Does the changelog match the actual diff?

The contract:  the pipeline already expects a get_recommendation() that returns a typed ReleaseDecision. You implement it to that contract, without changing the existing pipeline.

AI Agent Development Capstone  .  FDE Program


---

## Slide 8

HOW THE BUILD PROGRESSES

Five stages, a recommended progression

1

Specification

OpenSpec proposal, setup

2

Core implementation

Models, first tools

3

Tools and testing

All tools, test suite

4

RAPID quality gates

Review, Go/No-Go

5

Polish and showcase

Verify, demo

These five stages are a recommended way to progress, not fixed daily gates. You move through them across Monday to Thursday, and you have comfortable time. Resist jumping to code: the spec in stage 1 is what makes everything after it fast.

AI Agent Development Capstone  .  FDE Program


---

## Slide 9

FEDEX QUALITY GATES

RAPID Framework v7.0

Two FedEx RAPID controls are built into your project, the checkpoints a FedEx developer hits before a production deployment. You were not taught the RAPID framework and need no prior knowledge of it: both controls come to you as ready-to-use artifacts that you simply invoke and complete.

ITC.009

Code Review and Approval  .  a provided Copilot peer-review prompt

ITC.004

Go/No-Go Decision  .  a provided decision checklist


---

## Slide 10

ITC.009

Code Review and Approval

Invoke the provided GitHub Copilot peer-review prompt in Copilot Chat:

/rapid-peer-review

1

It reviews your changed code  against the six RAPID Code Work Product criteria.

2

It writes a structured review  to docs/rapid-peer-review.md.

3

You read, fix, and re-run  address what it flags, then confirm it is resolved.

Six criteria: modified-file inventory, author and reviewer identification, InfoSec alignment, Reference Architecture alignment, documentation adequacy, behavioral scope compliance.

AI Agent Development Capstone  .  FDE Program


---

## Slide 11

ITC.004

Go/No-Go Decision

Complete the provided docs/go-no-go-checklist.md for your agent: requirements, code-review status, test results, outstanding issues, a backout plan, and a Go or No-Go decision with rationale.

TRACK B ONLY

Compare the agent's own go/no-go output against the decision you reach by hand. Explain where they agree and where they diverge. This is the richest moment of the week.

AI Agent Development Capstone  .  FDE Program


---

## Slide 12

WHAT YOU HAND IN

Deliverables, committed by Friday

Working agent code that runs end to end on the scenarios

A passing test suite (tools, decision logic, edge cases)

The OpenSpec change folder (proposal, tasks, design, spec deltas)

docs/rapid-peer-review.md with findings addressed

docs/go-no-go-checklist.md completed with rationale

.github/copilot-instructions.md that reflects your project

Preserved, inspectable commit history

Track B only: a short written reflection on the RAPID alignment

AI Agent Development Capstone  .  FDE Program


---

## Slide 13

THE RUBRIC

How you are graded

Pass

All checkboxes in the category are met.

Pass with notes

All met, plus a facilitator flag worth recognizing or surfacing for the Stage 5 conversation.

Needs attention

One or more checkboxes are not met. Triggers facilitator review and a remediation note.

Graded as a team. You need pass or pass with notes on all six categories to certify.  No percentages, no numeric scores.

AI Agent Development Capstone  .  FDE Program


---

## Slide 14

RUBRIC, PART 1 OF 2

Categories 1 to 3

1

Functionality and correctness

Runs end to end. Outputs match the Pydantic models. Decisions carry evidence-backed rationale. Good tool selection and clear docstrings.

2

Spec-driven design

Coherent OpenSpec proposal, tasks, and design. Spec deltas match what you built. Models match the spec.

3

Engineering quality

Tests on tools and decision logic. Error handling with a fallback on every tool call. Guardrails on inputs and outputs. No hardcoded secrets. Readable code.

AI Agent Development Capstone  .  FDE Program


---

## Slide 15

RUBRIC, PART 2 OF 2

Categories 4 to 6

4

RAPID controls

ITC.009 peer-review artifact and ITC.004 Go/No-Go, both complete. Provided to you; graded together; both must pass.

5

AI-assisted practice

copilot-instructions.md reflects the project. Iteration visible in history. You can say where you redirected Copilot and where it sped you up.

6

Demonstration and communication

A 3 to 5 minute team demo on time. Explain your design choices and what you would change. Answer the debrief question live. Treat the room as a sponsor.

AI Agent Development Capstone  .  FDE Program


---

## Slide 16

WHAT IS NOT GRADED

Spend your time where it counts

Slide polish and aesthetics  Graded on substance, not production value.

Lines of code or commit count  AI-assisted work changes what those signal.

Individual contribution  Teams are graded as teams.

RAPID controls beyond ITC.009 and ITC.004  Only those two are in scope.

Production deployment readiness  You practice the patterns, not a real FedEx deploy.

AI Agent Development Capstone  .  FDE Program


---

## Slide 17

WEEK 3, ONSITE IN MEMPHIS

The schedule

Mon

10:00 to 3:00 CT

Build: spec and core

Tue

10:00 to 3:00 CT

Build: tools and tests

Wed

10:00 to 3:00 CT

Build: RAPID gates

Thu

10:00 to 3:00 CT

Build: polish and verify

Fri

Presentations

Showcase and FDE certification

All times Central Time (Memphis). You build in the room with the instructors Monday to Thursday; Friday is presentations.

AI Agent Development Capstone  .  FDE Program


---

## Slide 18

FRIDAY

Certification Day

1

Each team gives a 3 to 5 minute demo and answers one debrief question live.

2

Facilitators grade against the six rubric categories.

3

Pass or pass with notes on all six earns FDE certification.

You present in the room with the instructors, and a camera that hosts the recording meeting captures each team's demo for the program record.

Certification is the gate to Stage 5: the 5-month Special Project Assignment, open only to graduates. Your rubric results travel to FedEx sponsors in the Final Program Summary Report.


---

## Slide 19

BEFORE YOU LEAVE

Export everything you want to keep

The sandbox and everything in it are deleted when the program closes.

Export every capstone deliverable you want to keep before the sandbox is decommissioned, especially if you are continuing into the Stage 5 Special Project Assignment.

AI Agent Development Capstone  .  FDE Program


---

## Slide 20

WHAT TO DO NOW

Today, and tomorrow morning

TODAY

Read the rubric

Read the FDE Capstone Rubric end to end so you know exactly what the bar is on Friday.

TOMORROW MORNING

Team setup

Your team and track will be assigned and shared tomorrow morning. Teams are crafted, not self-selected.

AI Agent Development Capstone  .  FDE Program


---

## Slide 21

FEDEX FDE PROGRAM

Build something
worth shipping.

Questions now. Team setup tomorrow morning.
