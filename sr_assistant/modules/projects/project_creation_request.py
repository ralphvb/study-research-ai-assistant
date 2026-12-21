"""Represent project creation requests without an initial document."""

from dataclasses import dataclass
from enum import StrEnum
from uuid import UUID

from sr_assistant.modules.projects.purpose_evaluation import (
    PurposeEvaluation,
    PurposeStatus,
)


class ProjectCreationStatus(StrEnum):
    """Identify the recorded progress of a project creation request."""

    PENDING_EVALUATION = "pending_evaluation"
    AWAITING_CLARIFICATION = "awaiting_clarification"
    REJECTED = "rejected"
    READY_TO_SAVE = "ready_to_save"
    CREATED = "created"


@dataclass(frozen=True, kw_only=True)
class ProjectCreationRequest:
    """Hold request identity, proposed data, assessment, and creation outcome.

    The request identity must be retained across retries.

    An assessment applies to the complete proposed purpose in this record.
    Revising that purpose requires clearing or replacing its assessment.

    project_id identifies the completed creation outcome. Persistence must
    confirm the project and this outcome together before reporting success.
    """

    request_id: UUID
    name: str
    proposed_purpose: str
    evaluation: PurposeEvaluation | None = None
    project_id: UUID | None = None

    def __post_init__(self) -> None:
        """Validate identifiers, required text, and creation prerequisites."""
        if not isinstance(self.request_id, UUID):
            raise TypeError("request_id must be a UUID.")

        for field_name in ("name", "proposed_purpose"):
            value = getattr(self, field_name)

            if not isinstance(value, str):
                raise TypeError(f"{field_name} must be a string.")

            normalized_value = value.strip()

            if not normalized_value:
                raise ValueError(f"{field_name} must not be blank.")

            object.__setattr__(self, field_name, normalized_value)

        if self.evaluation is not None and not isinstance(
            self.evaluation,
            PurposeEvaluation,
        ):
            raise TypeError("evaluation must be a PurposeEvaluation or None.")

        if self.project_id is not None:
            if not isinstance(self.project_id, UUID):
                raise TypeError("project_id must be a UUID or None.")

            if (
                self.evaluation is None
                or self.evaluation.status is not PurposeStatus.ACADEMIC
            ):
                raise ValueError("A created project requires an academic evaluation.")

    @property
    def status(self) -> ProjectCreationStatus:
        """Derive progress from the assessment and recorded project outcome."""
        if self.project_id is not None:
            return ProjectCreationStatus.CREATED

        if self.evaluation is None:
            return ProjectCreationStatus.PENDING_EVALUATION

        statuses = {
            PurposeStatus.ACADEMIC: ProjectCreationStatus.READY_TO_SAVE,
            PurposeStatus.OUT_OF_SCOPE: ProjectCreationStatus.REJECTED,
            PurposeStatus.UNCLEAR: (ProjectCreationStatus.AWAITING_CLARIFICATION),
        }

        return statuses[self.evaluation.status]
