from dataclasses import dataclass
from typing import Any
from sayna_mvp_v1.support.errors_translator import ClarificationReason

@dataclass(frozen=True)
class ClarificationResult:
    success: bool
    updated_parameters: dict[str, Any] | None
    question: str | None
    failure_reason: Exception | None


@dataclass(frozen=True)
class ClarificationRequest:
    failure_reason: ClarificationReason
    parameters: dict[str, Any] | None
