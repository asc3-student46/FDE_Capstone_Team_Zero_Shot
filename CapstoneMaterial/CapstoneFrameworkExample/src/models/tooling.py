from dataclasses import dataclass, field
from typing import Any


@dataclass
class ToolError:
    code: str
    message: str
    details: dict[str, Any] = field(default_factory=dict)


@dataclass
class ToolResponse:
    success: bool
    data: Any = None
    error: ToolError | None = None

    @classmethod
    def ok(cls, data: Any) -> "ToolResponse":
        return cls(success=True, data=data)

    @classmethod
    def err(cls, code: str, message: str, details: dict[str, Any] | None = None) -> "ToolResponse":
        return cls(success=False, error=ToolError(code=code, message=message, details=details or {}))

    def to_dict(self) -> dict[str, Any]:
        if self.success:
            return {"success": True, "data": self.data, "error": None}
        assert self.error is not None
        return {
            "success": False,
            "data": None,
            "error": {
                "code": self.error.code,
                "message": self.error.message,
                "details": self.error.details,
            },
        }
