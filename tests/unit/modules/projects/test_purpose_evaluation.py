"""Verify academic-purpose assessment data and its local invariants."""

import pytest

from sr_assistant.modules.projects.purpose_evaluation import (
    PurposeEvaluation,
    PurposeStatus,
)


@pytest.mark.parametrize("status", list(PurposeStatus))
def test_preserves_assessment_status(status: PurposeStatus) -> None:
    """Preserve each supported assessment outcome and its supplied reason."""
    evaluation = PurposeEvaluation(status=status, reason="Assessment details.")

    assert evaluation.status is status
    assert evaluation.reason == "Assessment details."


def test_normalizes_reason() -> None:
    """Remove surrounding whitespace from the assessment explanation."""
    evaluation = PurposeEvaluation(
        status=PurposeStatus.UNCLEAR,
        reason="\n What do you intend to investigate? \t",
    )

    assert evaluation.reason == "What do you intend to investigate?"


@pytest.mark.parametrize("status", [None, 1, "academic", "unknown"])
def test_rejects_invalid_status(status: object) -> None:
    """Require an explicit application status rather than raw provider data."""
    with pytest.raises(TypeError, match="status"):
        PurposeEvaluation(status=status, reason="Assessment details.")


@pytest.mark.parametrize("reason", ["", "   ", "\n\t"])
def test_rejects_blank_reason(reason: str) -> None:
    """Require an explanation for every assessment outcome."""
    with pytest.raises(ValueError, match="reason"):
        PurposeEvaluation(status=PurposeStatus.ACADEMIC, reason=reason)


@pytest.mark.parametrize("reason", [None, 42])
def test_rejects_non_string_reason(reason: object) -> None:
    """Reject explanations whose values are not strings."""
    with pytest.raises(TypeError, match="reason"):
        PurposeEvaluation(status=PurposeStatus.ACADEMIC, reason=reason)