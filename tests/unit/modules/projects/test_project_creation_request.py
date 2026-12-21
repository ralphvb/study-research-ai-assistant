"""Verify project creation request data and its local invariants."""

from dataclasses import FrozenInstanceError
from uuid import uuid4

import pytest

from sr_assistant.modules.projects.project_creation_request import (
    ProjectCreationRequest,
    ProjectCreationStatus,
)
from sr_assistant.modules.projects.purpose_evaluation import (
    PurposeEvaluation,
    PurposeStatus,
)


def test_new_request_is_pending_without_a_project() -> None:
    """Represent a request before purpose evaluation or project creation."""
    request_id = uuid4()

    request = ProjectCreationRequest(
        request_id=request_id,
        name="Organizational cultures",
        proposed_purpose="Compare organizational cultures.",
    )

    assert request.request_id == request_id
    assert request.evaluation is None
    assert request.project_id is None
    assert request.status is ProjectCreationStatus.PENDING_EVALUATION


@pytest.mark.parametrize(
    ("purpose_status", "expected_status"),
    [
        (
            PurposeStatus.ACADEMIC,
            ProjectCreationStatus.READY_TO_SAVE,
        ),
        (
            PurposeStatus.OUT_OF_SCOPE,
            ProjectCreationStatus.REJECTED,
        ),
        (
            PurposeStatus.UNCLEAR,
            ProjectCreationStatus.AWAITING_CLARIFICATION,
        ),
    ],
)
def test_assessment_determines_progress(
    purpose_status: PurposeStatus,
    expected_status: ProjectCreationStatus,
) -> None:
    """Distinguish approval, rejection, and clarification before creation."""
    evaluation = PurposeEvaluation(
        status=purpose_status,
        reason="Assessment details.",
    )

    request = ProjectCreationRequest(
        request_id=uuid4(),
        name="Organizational cultures",
        proposed_purpose="Compare organizational cultures.",
        evaluation=evaluation,
    )

    assert request.evaluation is evaluation
    assert request.project_id is None
    assert request.status is expected_status


def test_created_request_retains_request_and_project_identity() -> None:
    """Represent a completed outcome linked to its original request."""
    request_id = uuid4()
    project_id = uuid4()

    request = ProjectCreationRequest(
        request_id=request_id,
        name="Organizational cultures",
        proposed_purpose="Compare organizational cultures.",
        evaluation=PurposeEvaluation(
            status=PurposeStatus.ACADEMIC,
            reason="The purpose describes academic research.",
        ),
        project_id=project_id,
    )

    assert request.request_id == request_id
    assert request.project_id == project_id
    assert request.status is ProjectCreationStatus.CREATED


def test_normalizes_required_text() -> None:
    """Remove surrounding whitespace from the proposed project data."""
    request = ProjectCreationRequest(
        request_id=uuid4(),
        name="  Organizational cultures \n",
        proposed_purpose="\t Compare organizational cultures. ",
    )

    assert request.name == "Organizational cultures"
    assert request.proposed_purpose == "Compare organizational cultures."


@pytest.mark.parametrize("request_id", [None, "invalid", 42])
def test_rejects_invalid_request_identity(request_id: object) -> None:
    """Require an explicit UUID for recovering the same request."""
    with pytest.raises(TypeError, match="request_id"):
        ProjectCreationRequest(
            request_id=request_id,
            name="Organizational cultures",
            proposed_purpose="Compare organizational cultures.",
        )


@pytest.mark.parametrize("field_name", ["name", "proposed_purpose"])
@pytest.mark.parametrize("value", [None, 42])
def test_rejects_non_string_text(
    field_name: str,
    value: object,
) -> None:
    """Require strings for both pieces of proposed project text."""
    values = {
        "name": "Organizational cultures",
        "proposed_purpose": "Compare organizational cultures.",
    }
    values[field_name] = value

    with pytest.raises(TypeError, match=field_name):
        ProjectCreationRequest(
            request_id=uuid4(),
            **values,
        )


@pytest.mark.parametrize("field_name", ["name", "proposed_purpose"])
@pytest.mark.parametrize("value", ["", "   ", "\n\t"])
def test_rejects_blank_text(
    field_name: str,
    value: str,
) -> None:
    """Require meaningful text after whitespace normalization."""
    values = {
        "name": "Organizational cultures",
        "proposed_purpose": "Compare organizational cultures.",
    }
    values[field_name] = value

    with pytest.raises(ValueError, match=field_name):
        ProjectCreationRequest(
            request_id=uuid4(),
            **values,
        )


@pytest.mark.parametrize("evaluation", ["academic", {}, 42])
def test_rejects_invalid_evaluation(evaluation: object) -> None:
    """Require the application assessment model instead of raw data."""
    with pytest.raises(TypeError, match="evaluation"):
        ProjectCreationRequest(
            request_id=uuid4(),
            name="Organizational cultures",
            proposed_purpose="Compare organizational cultures.",
            evaluation=evaluation,
        )


@pytest.mark.parametrize("project_id", ["invalid", 42])
def test_rejects_invalid_project_identity(project_id: object) -> None:
    """Require a UUID when recording the completed project's identity."""
    with pytest.raises(TypeError, match="project_id"):
        ProjectCreationRequest(
            request_id=uuid4(),
            name="Organizational cultures",
            proposed_purpose="Compare organizational cultures.",
            evaluation=PurposeEvaluation(
                status=PurposeStatus.ACADEMIC,
                reason="The purpose describes academic research.",
            ),
            project_id=project_id,
        )


@pytest.mark.parametrize(
    "purpose_status",
    [None, PurposeStatus.OUT_OF_SCOPE, PurposeStatus.UNCLEAR],
)
def test_requires_academic_assessment_for_created_project(
    purpose_status: PurposeStatus | None,
) -> None:
    """Prevent a creation outcome without an approved academic purpose."""
    evaluation = (
        None
        if purpose_status is None
        else PurposeEvaluation(
            status=purpose_status,
            reason="Assessment details.",
        )
    )

    with pytest.raises(ValueError, match="academic evaluation"):
        ProjectCreationRequest(
            request_id=uuid4(),
            name="Organizational cultures",
            proposed_purpose="Compare organizational cultures.",
            evaluation=evaluation,
            project_id=uuid4(),
        )


def test_request_is_immutable() -> None:
    """Prevent in-place changes to a recorded request snapshot."""
    request = ProjectCreationRequest(
        request_id=uuid4(),
        name="Organizational cultures",
        proposed_purpose="Compare organizational cultures.",
    )

    with pytest.raises(FrozenInstanceError):
        request.proposed_purpose = "A different purpose."
