"""COnstruct and connect the workspace's storage and application services."""

from dataclasses import dataclass
from pathlib import Path

from app.document import DocumentService
from app.project import ProjectService
from workspace.storage.database import DatabaseStore
from workspace.storage.files import FileStore


@dataclass(frozen=True)
class WorkspaceDependencies:
    """Group the storage components and services from one workspace."""
    records: DatabaseStore
    files: FileStore
    documents: DocumentService
    projects: ProjectService


def build_workspace(database: Path) -> WorkspaceDependencies:
    """Build workspace dependencies using the supplied database path."""
    records = DatabaseStore(database)
    files = FileStore(database.parent)
    documents = DocumentService(records, files)
    projects = ProjectService(records)

    return WorkspaceDependencies(
        records=records,
        files=files,
        documents=documents,
        projects=projects
    )
