"""Persist study and research projects in a local SQLite database."""

import sqlite3
from contextlib import closing
from hashlib import sha256
from pathlib import Path

from workspace.document import SavedDocument
from workspace.project import Project
from workspace.storage.database import DatabaseStore
from workspace.storage.files import FileStore


class ProjectStore:
    """Create the local directory from a SQLite database on disk."""

    def __init__(self, database: Path) -> None:
        """Initialize database and file storage for the workspace."""
        self.database = database
        self.files = FileStore(database.parent)
        self.records = DatabaseStore(database)

    def create(self, name: str, purpose: str) -> int:
        """Save a project and return its ID."""
        return self.records.create(name, purpose)

    def list_projects(self) -> list[Project]:
        """Return saved projects, newest first."""
        return self.records.list_projects()

    def save_review(self, document_id: int, decision: str, result_json: str) -> None:
        """Save or replace the latest review for a document."""
        self.records.save_review(document_id, decision, result_json)

    def get_review(self, document_id: int) -> tuple[str, str] | None:
        """Return the latest saved decision and serialized result."""
        return self.records.get_review(document_id)

    def save_documents(self, project_id: int, name: str, content: bytes) -> bool:
        """Save a validated PDF once per project and return whether it was added."""
        digest = sha256(content).hexdigest()
        relative_path = f"documents/{project_id}/{digest}.pdf"

        with closing(sqlite3.connect(self.database)) as connection, connection:
            connection.execute("PRAGMA foreign_keys = ON")
            cursor = connection.execute(
                """
                INSERT INTO projects_documents (project_id, name, relative_path)
                VALUES(?, ?, ?)
                ON CONFLICT(relative_path) DO NOTHING
                """,
                (project_id, name, relative_path),
            )

            if cursor.rowcount == 0:
                return False

            self.files.write(relative_path, content)

        return True

    def list_documents(self, project_id: int) -> list[SavedDocument]:
        """Return the selected project's saved PDFs, newest first."""
        with closing(sqlite3.connect(self.database)) as connection:
            rows = connection.execute(
                """
                SELECT id, name, relative_path
                FROM projects_documents
                WHERE project_id = ?
                ORDER BY id DESC
                """,
                (project_id,),
            ).fetchall()

        return [SavedDocument(*row) for row in rows]

    def read_document(self, document: SavedDocument) -> bytes:
        """Read the original bytes a registered PDF."""
        return self.files.read(document.relative_path)

    def delete_document(self, project_id: int, document: SavedDocument) -> bool:
        """Remove a project's PDF and review and report whether file cleanup succeded."""
        with closing(sqlite3.connect(self.database)) as connection, connection:
            connection.execute("PRAGMA foreign_keys = ON")
            connection.execute("BEGIN IMMEDIATE")
            row = connection.execute(
                """
                SELECT relative_path
                FROM projects_documents
                WHERE id = ? AND project_id = ? and relative_path = ?
                """,
                (document.id, project_id, document.relative_path),
            ).fetchone()

            if row is None:
                raise ValueError("This PDF is no longer in the selected project.")

            connection.execute(
                "DELETE FROM document_reviews WHERE document_id = ?",
                (document.id,),
            )

            connection.execute(
                "DELETE FROM projects_documents WHERE id = ?",
                (document.id,),
            )

        relative_path = row[0]
        try:
            with closing(sqlite3.connect(self.database)) as connection, connection:
                # Prevent another upload from replacing the file during cleanup.
                connection.execute("BEGIN IMMEDIATE")
                registered = connection.execute(
                    "SELECT 1 FROM projects_documents WHERE relative_path = ?",
                    (relative_path,),
                ).fetchone()

                if registered is None:
                    self.files.delete(relative_path)
        except (OSError, sqlite3.Error):
            return False

        return True
