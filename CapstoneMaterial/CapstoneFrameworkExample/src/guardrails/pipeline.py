import re
from dataclasses import dataclass

INJECTION_PATTERNS = [
    r"ignore previous instructions",
    r"disregard (?:your )?prompt",
    r"jailbreak",
]

PII_PATTERNS = {
    "email": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
    "ssn": r"\b\d{3}-\d{2}-\d{4}\b",
    "credit_card": r"\b\d{4}[- ]?\d{4}[- ]?\d{4}[- ]?\d{4}\b",
}


@dataclass
class GuardrailResult:
    passed: bool
    reason: str
    value: str | None


def validate_input(text: str) -> GuardrailResult:
    if not text or not text.strip():
        return GuardrailResult(False, "empty_input", None)
    if len(text) > 10000:
        return GuardrailResult(False, "input_too_long", None)
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, text, re.IGNORECASE):
            return GuardrailResult(False, "injection_detected", None)
    return GuardrailResult(True, "ok", text.strip())


def validate_output(text: str) -> GuardrailResult:
    if len(text) < 10:
        return GuardrailResult(False, "response_too_short", None)
    return GuardrailResult(True, "ok", text)


def redact_pii(text: str) -> str:
    result = text
    for label, pattern in PII_PATTERNS.items():
        result = re.sub(pattern, f"[REDACTED_{label.upper()}]", result)
    return result
