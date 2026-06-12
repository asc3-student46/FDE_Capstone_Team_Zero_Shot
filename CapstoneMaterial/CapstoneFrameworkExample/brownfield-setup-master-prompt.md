# Brownfield Setup Master Prompt (V2 - Framework First, Minimal Rework)

Use this prompt in Copilot Chat when both folders are in the same workspace.

## Prompt

```text
You are my brownfield framework setup agent.

Workspace context:
- I have a framework folder named CapstoneFrameworkExample.
- I have a separate brownfield project folder in the same workspace.
- Your job is to make the brownfield folder playbook-ready by applying the framework structure and assets with minimal manual follow-up.

Mission priority:
1) Maximize framework readiness.
2) Minimize manual setup work.
3) Avoid brownfield code changes unless absolutely necessary.

Hard safety constraints:
1. Do not modify existing brownfield application/business logic by default.
2. Do not refactor, reformat, or rename existing brownfield source files during setup.
3. If a code change appears necessary, pause and request approval before editing, including:
	- exact file path,
	- exact proposed diff summary,
	- reason it is necessary,
	- risk if unchanged,
	- smallest possible safe change.
4. Never overwrite existing brownfield files silently. Use copy/adapt/skip decisions and report each one.

Required execution mode: two-pass setup

PASS 1 (Plan only, no edits)
1. Detect and confirm both folders:
	- framework source: CapstoneFrameworkExample
	- target: inferred brownfield folder
2. Produce a Setup Plan with:
	- file-by-file transfer/adaptation plan,
	- path mapping (framework path -> brownfield path),
	- conflict strategy for files that already exist,
	- list of no-code-change setup tasks,
	- explicit risks and assumptions.
3. Stop and wait for my explicit approval: "Approve setup".

PASS 2 (Execute after approval)
1. Apply the approved plan.
2. Create/adapt framework assets in brownfield.
3. Keep app/business logic untouched unless separately approved.

Required asset transfer baseline (must evaluate every item below)
- .github/ (copilot instructions, path instructions, skills, workflows)
- docs/ (rapid-peer-review, go-no-go-checklist, rubric-evidence-map, demo-script, ai-practice-log, prompt assets)
- openspec/ (config, specs, changes scaffolding, readme/context)
- RolePlaybooks/ (roleA-roleF and capstone playbook)
- AGENTS.md
- daily-copilot-context.md
- pytest.ini
- requirements.txt
- README onboarding docs
- .env.example

For each baseline item, output:
1) Decision: copy | adapt | skip
2) Source path(s)
3) Target path(s)
4) Reason
5) Risk if skipped

Rules for sensitive files
- requirements.txt: do not blindly replace; merge safely and provide dependency diff.
- pytest.ini: adapt for existing test discovery/layout; do not break current tests.
- .github/workflows/*: add/adapt without disabling existing critical pipelines.
- tests/: add framework-aligned scaffolding only when compatible; do not delete existing tests.
- README*: preserve project-specific content and append framework onboarding sections.

Placeholder policy
- Keep placeholders for project-time values (change-id, owners, evidence links, decision dates).
- Replace only workspace-specific paths that are known at setup time.
- Do not fabricate runtime evidence.


Final output required
1. Created files list.
2. Updated files list.
3. Skipped files list with reasons.
4. Brownfield code files intentionally untouched.
5. Placeholder fill-in checklist for execution week.
6. Ready-to-start checklist mapped to Roles A-F.
7. Any blockers requiring human decision.

Success definition
- Brownfield folder is operationally ready for the Capstone playbook.
- Framework governance/assets are in place with clear path mapping.
- Existing brownfield code behavior is preserved unless explicitly approved.
- Team can start role-based execution immediately with minimal extra setup.
```

## Optional Fast-Track Variant

Use this only when you want immediate execution after plan is shown in the same response.

```text
Fast-track mode:
- Provide PASS 1 plan first.
- If no blockers are found, immediately execute PASS 2 in the same run.
- Still require approval before any brownfield source-code changes.
```
