# Agent Execution Guardrails

## Do not do

- Do not flatten history or suggest force-push.
- Do not delete openspec/specs.
- Do not edit docs artifacts without explicit request.

## Change control

- Update specs before or with behavior changes.
- Produce rollback notes for risky operations.
- Stop and request clarification when ambiguity is unresolved.

## FDE-specific boundaries

- Agent provides recommendation support only.
- Human owns final go/no-go decision.
- Escalate when evidence is incomplete or confidence is low.
