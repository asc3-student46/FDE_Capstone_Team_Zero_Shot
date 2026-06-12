# Pydantic Reference Map

## Core model files

- src/models/decision.py
- src/models/tooling.py
- src/deps.py

## Why these matter

- `AgentDecision` enforces required output schema for rubric Category 1.
- `ToolResponse` and `ToolError` enforce structured tool result handling.
- `Settings` centralizes environment-based configuration and avoids hardcoded secrets.
