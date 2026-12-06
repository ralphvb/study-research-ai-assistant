"""Coordinate document records and physical file storage."""

import sqlite3
from hashlib import sha256

from workspace.document import SavedDocument
from workspace.storage.database import DatabaseStore
from workspace.storage.files import FileStore


class DocumentService:
    """Coordinate document operations using database and file storage."""

    def __init__(self, records: DatabaseStore, files: FileStore) -> None:
        """Receive the storage components used by document operations."""
        self.records = records
        self.files = files

    def list_documents(self, project_id: int) -> list[SavedDocument]:
        """Return the project's saved documents, newest first."""
        return self.records.list_documents(project_id)

    def read_document(self, document: SavedDocument) -> bytes:
        """Read the original bytes of a saved document."""
        return self.files.read(document.relative_path)

    def save_documents(self, project_id: int, name: str, content: bytes) -> bool:
        """Save a validated PDF once per project."""
        digest = sha256(content).hexdigest()
        relative_path = f"documents/{project_id}/{digest}.pdf"

        with self.records.register_document(project_id, name, relative_path) as added:
            if not added:
                return False

            self.files.write(relative_path, content)

        return True

    def delete_document(self, project_id: int, document: SavedDocument) -> bool:
        """Remove a document and review, reporting file cleanup success."""
        relative_path = self.records.remove_document(project_id, document)
        try:
            with self.records.file_cleanup(relative_path) as can_delete:
                if can_delete:
                    self.files.delete(relative_path)
        except (OSError, sqlite3.Error):
            return False

        return True
