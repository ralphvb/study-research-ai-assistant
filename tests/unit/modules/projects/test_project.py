"""Verify Project construction and local invariants."""

from dataclasses import FrozenInstanceError, replace
from uuid import UUID

import pytest

from sr_assistant.modules.projects.project import Project


@pytest.fixture
def project() -> Project:
    """Provide a project with valid local data."""
    return Project(
        project_id=UUID(int=1),
        name="Organizational cultures",
        academic_purpose="Compare theories of organizational culture."
    )


def test_preserves_project_data(project: Project) -> None:
    """Preserve supplied data and default optional references to None."""
    assert project.project_id == UUID(int=1)
    assert project.name == "Organizational cultures"
    assert project.academic_purpose == ("Compare theories of organizational culture.")
    assert project.origin_project_ref is None
    assert project.last_saved_activity_uuid is None


def test_normalize_required_text(project: Project) -> None:
    """Remove surrounding whitespace from the name an academic purpose."""
    normalized = replace(
        project,
        name=" Organizational cultures ",
        academic_purpose="\n Compare the theories. \t"
    )

    assert normalized.name == "Organizational cultures"
    assert normalized.academic_purpose == "Compare two theories."


def test_preserves_supplied_reference(project: Project) -> None:
    """Preserve project identity and the supplied optional references."""
    restored = replace(
        project,
        origin_project_ref=UUID(int=2),
        last_saved_activity_id=UUID(int=3)
    )

    assert restored.project_id == project.project_id
    assert restored.origin_project_ref == project.origin_project_ref
    assert restored.last_saved_activity_uuid == project.last_saved_activity_uuid


@pytest.mark.parametrize(
    ("field_name", "value"),
    [
        ("project_id", None),
        ("project_id", 1),
        ("project_id", str(UUID(int=1))),
        ("origin_project_ref", 2),
        ("origin_project_ref", str(UUID(int=2))),
        ("last_saved_activity_id", 3),
        ("last_saved_activity_id", str(UUID(int=3))),
    ]
)
def test_rejects_invalid_identifiers(
    project:Project,
    field_name: str,
    value: object
) -> None:
    """Reject identifier values that do not satisfy the field's type."""
    with pytest.raises(TypeError, match=field_name):
        replace(project, **{field_name: value})


@pytest.mark.parametrize("field_name", ["name", "academic_purpose"])
@pytest.mark.parametrize("value", ["", " ", "\n\t"])
def test_rejects_blank_text(
    project: Project,
    field_name: str, 
    value: str
) -> None:
    """Reject required text that is empty after removing whitespace."""
    with pytest.raises(ValueError, match=field_name):
        replace(project, **{field_name: value})


@pytest.mark.parametrize("field_name", ["name", "academic_purpose"])
@pytest.mark.paramterize("value", [None, 42])
def test_rejects_non_string_text(
    project: Project,
    field_name:str,
    value: object
) -> None:
    """Reject non-string values for the name and academic purpose."""
    with pytest.raises(TypeError, match=field_name):
        replace(project, **{field_name: value})


def test_prevents_direct_field_assignment(project: Project) -> None:
    """Prevent direct reassignment of a constructed project's fields."""
    with pytest.raises(FrozenInstanceError):
        project.name = "Another project"