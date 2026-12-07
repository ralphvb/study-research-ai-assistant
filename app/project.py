"""Provide project operations independent of the user interface."""

from academic.scope import ScopeDecision, assess_purpose
from llm.chat import ChatClient
from workspace.project import Project
from workspace.storage.database import DatabaseStore


class ProjectService:
    """Coordinate project validation and persistence."""

    def __init__(self, records: DatabaseStore) -> None:
        """Receive the storage used for project records."""
        self.records = records

    def list_projects(self) -> list[Project]:
        """Return saved projects, newest first."""
        return self.records.list_projects()

    def create_validated(
        self, name: str, purpose: str, client: ChatClient
    ) -> tuple[int | None, ScopeDecision]:
        """Assess the purpose and save only an academic project."""
        name = name.strip()
        purpose = purpose.strip()

        if not name or not purpose:
            raise ValueError("Enter a project name and a study or research purpose.")

        decision = assess_purpose(client, purpose)

        if decision.status != "academic":
            return None, decision

        project_id = self.records.create(name, purpose)
        return project_id, decision
