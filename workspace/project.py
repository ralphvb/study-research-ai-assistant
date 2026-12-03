"""Represent a saved study or research project."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Project:
    """Identify a project and describe its learning or research purpose."""

    id: int
    name: str
    purpose: str
