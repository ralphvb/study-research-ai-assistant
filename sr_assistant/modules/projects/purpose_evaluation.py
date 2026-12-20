"""Represent the academic assessment of a proposed project purpose."""

from dataclasses import dataclass
from enum import StrEnum


class PurposeStatus(StrEnum):
    """Identify the possible academic assessment outcomes."""

    ACADEMIC = "academic"
    OUT_OF_SCOPE = "out_of_scope"
    UNCLEAR = "unclear"


@dataclass(frozen=True, kw_only=True)
class PurposeEvaluation:
    """Hold an assessment outcome and its explanation or clarification question."""

    status: PurposeStatus
    reason: str

    def __post_init__(self) -> None:
        """Require a known status and normalize a nonblank explanation."""
        if not isinstance(self.status, PurposeStatus):
            raise TypeError("status must be a PurposeStatus.")

        if not isinstance(self.reason, str):
            raise TypeError("reason must be a string.")

        normalized_reason = self.reason.strip()

        if not normalized_reason:
            raise ValueError("reason must not be blank.")

        object.__setattr__(self, "reason", normalized_reason)