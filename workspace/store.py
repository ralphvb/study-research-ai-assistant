"""Persist study and research projects in a local SQLite database."""

from pathlib import Path

from bootstrap.dependencies import build_workspace
from workspace.document import SavedDocument
from workspace.project import Project


class ProjectStore:
    """Create the local directory from a SQLite database on disk."""

    def __init__(self, database: Path) -> None:
        """Initialize the compatibility facade using workspace dependencies."""
        dependencies = build_workspace(database)

        self.database = database
        self.files = dependencies.files
        self.records = dependencies.records
        self.documents = dependencies.documents
        self.projects = dependencies.projects

    def create(self, name: str, purpose: str) -> int:
        """Save a project and return its ID."""
        return self.records.create(name, purpose)

    def list_projects(self) -> list[Project]:
        """Return saved projects, newest first."""
        return self.projects.list_projects()

    def save_review(self, document_id: int, decision: str, result_json: str) -> None:
        """Save or replace the latest review for a document."""
        self.records.save_review(document_id, decision, result_json)

    def get_review(self, document_id: int) -> tuple[str, str] | None:
        """Return the latest saved decision and serialized result."""
        return self.records.get_review(document_id)

    def list_documents(self, project_id: int) -> list[SavedDocument]:
        """Return the project's saved documents, newest first."""
        return self.documents.list_documents(project_id)

    def read_document(self, document: SavedDocument) -> bytes:
        """Read the original bytes a registered PDF."""
        return self.documents.read_document(document)

    def save_documents(self, project_id: int, name: str, content: bytes) -> bool:
        """Save a validated PDF once per project."""
        return self.documents.save_documents(project_id, name, content)

    def delete_document(self, project_id: int, document: SavedDocument) -> bool:
        """Remove a document and review, reporting file cleanup success."""
        return self.documents.delete_document(project_id, document)
