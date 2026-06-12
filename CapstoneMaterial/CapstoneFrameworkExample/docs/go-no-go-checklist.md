# Go/No-Go Checklist (ITC.004)

Purpose: make a release recommendation using verifiable evidence, not assumptions.

How to use:
1. Complete each section with current project evidence.
2. Link every major claim to a file path, test output, or review artifact.
3. If information is missing, mark decision as No-Go or Go with explicit conditions.

## 1. Requirements documented
Required evidence:
- Approved requirements artifact exists and reflects delivered scope.
- Scope boundaries (in-scope and out-of-scope) are explicit.

Fill this section:
- Proposal path: openspec/changes/<change-id>/proposal.md
- Tasks path: openspec/changes/<change-id>/tasks.md
- Requirements complete: Yes/No
- Scope boundaries confirmed: Yes/No
- Notes:

Acceptance check:
- No Go decision allowed if requirements are incomplete or ambiguous.

## 2. Code review complete
Reference artifact:
- docs/rapid-peer-review.md

Fill this section:
- RAPID review status: Complete/Incomplete
- RAPID recommendation: Approved/Approved with conditions/Not approved
- Open conditions remaining: Yes/No
- Notes:

Acceptance check:
- No Go decision allowed when RAPID review is incomplete or Not approved.

## 3. Test results summary
Required evidence:
- Test command outputs for current scope.
- Known failures, if any, with impact classification.

Fill this section:
| Command | Result summary | Pass/Fail | Evidence location |
|---|---|---|---|
| pytest -q | Example: 24 passed, 0 failed | Pass | terminal output capture or CI log |
| pytest --cov | Example: coverage 86 percent | Pass | terminal output capture or CI log |

Risk evaluation:
- Blocking failures present: Yes/No
- If Yes, list failing tests and business impact:

Acceptance check:
- No Go decision allowed if blocking tests fail or critical scenarios are untested.

## 4. Outstanding issues
Required evidence:
- All unresolved issues are explicitly logged with owner and risk.

Fill this section:
| Issue | Severity (Low/Med/High) | Owner | Mitigation | Blocks Go? |
|---|---|---|---|---|
| Example: timeout fallback not verified in one edge case | Med | QA | add targeted test and rerun suite | No |

Acceptance check:
- Any High severity issue without mitigation blocks Go.

## 5. Backout plan
Required evidence:
- Practical rollback or recovery steps exist.
- Team knows trigger conditions for invoking backout.

Fill this section:
- Backout trigger(s):
- Backout owner:
- Steps:
  1. Revert commit or restore prior known-good state.
  2. Re-run smoke tests to confirm service health.
  3. Notify gate owner and stakeholders.
- Verification after backout:

Acceptance check:
- No Go decision allowed without a clear and testable backout plan.

## 6. Decision with rationale
Decision options:
- Go
- Go with conditions
- No-Go

Fill this section:
- Decision:
- Decision date:
- Decision owner:
- Evidence used (paths and outputs):
- Rationale (must cite requirements, review, tests, and risk):

For Go with conditions, list conditions:
| Condition | Owner | Due date | Verification method |
|---|---|---|---|
| Example: add missing resilience test for timeout retry branch | QA | 2026-06-12 | pytest -q includes new resilience test |

## Completion criteria (must pass)
- All six sections are completed with evidence-backed content.
- Decision rationale references requirements, RAPID review, tests, outstanding issues, and backout readiness.
- Any conditional Go includes owner, due date, and verification method.
- Checklist is ready for human gate owner sign-off.

