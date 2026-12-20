"""Declare capabilities required by academic project operations."""

from typing import Protocol

from sr_assistant.modules.projects.purpose_evaluation import PurposeEvaluation


class PurposeEvaluationError(Exception):
    """Report that purpose evaluation could not produce a valid assessment."""


class PurposeEvaluator(Protocol):
    """Assess a proposed purpose without creating or saving a project."""

    def evaluate(self, purpose: str) -> PurposeEvaluation:
        """Assess a nonblank purpose supplied by the application service.

        Return ACADEMIC for a study or research objective, OUT_OF_SCOPE
        for an objective outside that scope, or UNCLEAR when additional
        context is required. The reason explains the decision; UNCLEAR
        identifies the missing context through a focused question.

        Raise PurposeEvaluationError when configuration, communication,
        or an invalid provider response prevents assessment. A technical
        failure must not be represented as rejection or clarification.
        """
        ...