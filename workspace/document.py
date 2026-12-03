"""Represent a document registered in a project"""

from dataclasses import dataclass


@dataclass(frozen=True)
class SavedDocument:
    """Identify an original PDF registered under project."""

    id: int
    name: str
    relative_path: str
