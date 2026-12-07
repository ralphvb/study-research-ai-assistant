"""Provide a PDF workspace and model connectivity tests in Streamlit."""

import sqlite3

import streamlit as st

from bootstrap.settings import PROJECT_ROOT
from ui.files import render_project_documents
from ui.models import render_testing
from ui.sidebar import render_project_selector
from workspace.store import ProjectStore

PROJECT_DATABASE = PROJECT_ROOT / ".workspace" / "projects.sqlite3"


def render_workspace() -> None:
    """Select a project and display its documents."""

    try:
        store = ProjectStore(PROJECT_DATABASE)
        project = render_project_selector(store)
    except ValueError as error:
        st.error(str(error))
        return
    except (OSError, sqlite3.Error):
        st.error("Could not open or update the local project database.")
        return

    if project is None:
        return

    st.text(project.purpose)
    render_project_documents(store, project)


def main() -> None:
    """Show the document workspace or the model connectivity test."""
    st.title("S&R AI Assistant")
    section = st.radio("Section", ["Workspace", "Test models"])

    if section == "Workspace":
        render_workspace()
    else:
        render_testing()
