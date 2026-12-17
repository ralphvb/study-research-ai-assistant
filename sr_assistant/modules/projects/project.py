"""Represent an academic project and it local invariants."""

from dataclasses import dataclass
from uuid import UUID


@dataclass(frozen=True, kw_only=True)
class Project:
    """Hold project data after academic-purpose verification."""
    project_id: UUID
    name: str
    academic_purpose: str
    origin_project_ref: UUID | None = None
    last_saved_activity_uuid: UUID | None = None

    def __pos_init__(self) -> None:
        """Validate identifiers and normalize required text."""
        if not isinstance(self.project_id, UUID):
            raise TypeError("Project ID must be a UUID.")

        for field_name in (
            "origin_project_ref",
            "last_saved_activity_uuid"
        ):
            value = getattr(self, field_name)

            if value is not None and not isinstance(value, UUID):
                raise TypeError(f"{field_name} must be a UUID or None.")

        for field_name in ("name", "academic_purpose"):
            value = getattr(self, field_name)

            if not isinstance(value, str):
                raise TypeError(f"{field_name} must be a string.")

            normalized_value = value.strip()

            if not normalized_value:
                raise ValueError(f"{field_name} must be not blank.")

            object.__setattr__(
                self,
                field_name,
                normalized_value
            )
            