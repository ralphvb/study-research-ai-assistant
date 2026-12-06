"""Persist workspace records in a local SQLite database."""

import sqlite3
from collections.abc import Generator
from contextlib import closing, contextmanager
from pathlib import Path

from workspace.document import SavedDocument
from workspace.project import Project


class DatabaseStore:
    """Manage project, document, and review records in SQLite."""

    def __init__(self, database: Path) -> None:
        """Create the database directory and initialize workspace tables."""
        self.database = database
        database.parent.mkdir(parents=True, exist_ok=True)

        with closing(sqlite3.connect(self.database)) as connection, connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS projects (
                    id INTEGER PRIMARY KEY,
                    name TEXT NOT NULL,
                    purpose TEXT NOT NULL
                )
                """)

            connection.execute("""
                CREATE TABLE IF NOT EXISTS projects_documents (
                    id INTEGER PRIMARY KEY,
                    project_id INTEGER NOT NULL REFERENCES projects(id),
                    name TEXT NOT NULL,
                    relative_path TEXT NOT NULL UNIQUE
                )
                """)

            connection.execute("""
                CREATE TABLE IF NOT EXISTS document_reviews (
                    document_id INTEGER PRIMARY KEY REFERENCES projects_documents(id),
                    decision TEXT NOT NULL CHECK (decision IN ('approved', 'rejected')),
                    result_json TEXT NOT NULL
                )
                """)

    def create(self, name: str, purpose: str) -> int:
        """Save a project with a nonempty name and purpose and return its ID."""
        name = name.strip()
        purpose = purpose.strip()

        if not name or not purpose:
            raise ValueError("Enter a project name and a study o research purpose.")

        with closing(sqlite3.connect(self.database)) as connection, connection:
            cursor = connection.execute(
                """INSERT INTO projects (name, purpose) VALUES (?,?)""", (name, purpose)
            )
            return cursor.lastrowid

    def list_projects(self) -> list[Project]:
        """Return saved projects in order of creation, newest first."""
        with closing(sqlite3.connect(self.database)) as connection:
            rows = connection.execute(
                "SELECT id, name, purpose FROM projects ORDER BY id DESC"
            ).fetchall()

        return [Project(*row) for row in rows]

    def save_review(self, document_id: int, decision: str, result_json: str) -> None:
        """Save or replace the latest explicit review for one saved document."""
        with closing(sqlite3.connect(self.database)) as connection, connection:
            connection.execute("PRAGMA foreign_keys = ON")
            connection.execute(
                """
                    INSERT INTO document_reviews (document_id, decision, result_json)
                    VALUES(?, ?, ?)
                    ON CONFLICT(document_id) DO UPDATE SET
                        decision = excluded.decision,
                        result_json = excluded.result_json
                """,
                (document_id, decision, result_json),
            )

    def get_review(self, document_id: int) -> tuple[str, str] | None:
        """Read the latest decision and serialized result for a document."""
        with closing(sqlite3.connect(self.database)) as connection:
            return connection.execute(
                "SELECT decision, result_json FROM document_reviews WHERE document_id = ?",
                (document_id,),
            ).fetchone()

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

    @contextmanager
    def register_document(
        self, project_id: int, name: str, relative_path: str
    ) -> Generator[bool, None, None]:
        """Keep document registration pending until the caller finishes."""
        with closing(sqlite3.connect(self.database)) as connection, connection:
            connection.execute("PRAGMA foreign_keys = ON")
            cursor = connection.execute(
                """
                INSERT INTO projects_documents (project_id, name, relative_path)
                VALUES (?, ?, ?)
                ON CONFLICT(relative_path) DO NOTHING
                """,
                (project_id, name, relative_path),
            )

            yield cursor.rowcount != 0

    def remove_document(self, project_id: int, document: SavedDocument) -> str:
        """Delete a document and its review, returning the stored relative path."""
        with closing(sqlite3.connect(self.database)) as connection, connection:
            connection.execute("PRAGMA foreign_keys = ON")
            connection.execute("BEGIN IMMEDIATE")

            row = connection.execute(
                """
                SELECT relative_path
                FROM projects_documents
                WHERE id = ? and project_id = ? and relative_path = ?
                """,
                (document.id, project_id, document.relative_path,),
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

        return row[0]

    @contextmanager
    def file_cleanup(self, relative_path: str) -> Generator[bool, None, None]:
        """Prevent registrations while checking and cleaning an unused file."""
        with closing(sqlite3.connect(self.database)) as connection, connection:
            connection.execute("BEGIN IMMEDIATE")
            registered = connection.execute(
                "SELECT 1 FROM projects_documents WHERE relative_path = ?",
                (relative_path,),
            ).fetchone()

            yield registered is None
