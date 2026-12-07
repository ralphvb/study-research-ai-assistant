"""Provide a PDF workspace and model connectivity tests in Streamlit."""

import sqlite3

import streamlit as st

from bootstrap.settings import PROJECT_ROOT
from ui.document.files import render_project_documents
from ui.models.testing import render_testing
from ui.sidebar import render_project_selector
from workspace.store import ProjectStore

PROJECT_DATABASE = PROJECT_ROOT / ".workspace" / "projects.sqlite3"


def render_workspace() -> None:
    """Select a project in the sidebar and display its documents."""

    try:
        store = ProjectStore(PROJECT_DATABASE)
        with st.sidebar:
            st.subheader("Projects")
            project = render_project_selector(store)
    except ValueError as error:
        st.error(str(error))
        return
    except (OSError, sqlite3.Error):
        st.error("Could not open or update the local project database.")
        return

    if project is None:
        st.info("Create a project in the sidebar to begin.")
        return

    st.subheader(project.name)
    st.text(project.purpose)
    render_project_documents(store, project)


def main() -> None:
    """Display sidebar navigation and the selected application section."""
    st.set_page_config(
        page_title="S&R AI Assistant",
        layout="wide"
    )
    st.title("S&R AI Assistant")

    section = st.sidebar.radio("Section", ["Workspace", "Test models"])

    if section == "Workspace":
        render_workspace()
    else:
        render_testing()
