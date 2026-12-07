"""Provide a PDF workspace and model connectivity tests in Streamlit."""

import sqlite3

import streamlit as st

from bootstrap.settings import PROJECT_ROOT
from llm import errors as llm_errors
from ui.files import render_project_documents
from ui.models import render_testing
from ui.providers import build_client
from workspace.store import ProjectStore

PROJECT_DATABASE = PROJECT_ROOT / ".workspace" / "projects.sqlite3"


def create_academic_project(
    store: ProjectStore, name: str, purpose: str, provider: str
) -> int | None:
    """Present the result of validated project creation."""
    if not name.strip() or not purpose.strip():
        st.error("Enter a project name and a study or research purpose.")
        return None

    try:
        with st.spinner("Checking academic scope..."):
            project_id, decision = store.projects.create_validated(
                name, purpose, build_client(provider)
            )
    except llm_errors.LLMError as error:
        st.error(str(error))
        return
    except sqlite3.Error:
        st.error("Could not save the project in the local database.")
        return None
    except (
        OSError,
        ValueError,
        KeyError,
        TypeError,
    ):
        st.error("Could not create the project with the selected provider.")
        return None

    if decision.status != "academic":
        st.warning(decision.reason)
        return None

    return project_id


def render_workspace() -> None:
    """Create or select a saved project and preview a PDF for that project."""

    provider = st.selectbox("Validation Provider", ["Ollama (local)", "OpenAI (cloud)"])
    st.caption("Creation sends the purpose text to the selected provider.")

    with st.form("create_project", clear_on_submit=True):
        name = st.text_input("Project name")
        purpose = st.text_area("Study or research purpose")
        submitted = st.form_submit_button("Create project")

    try:
        store = ProjectStore(PROJECT_DATABASE)
        new_project_id = None

        if submitted:
            new_project_id = create_academic_project(store, name, purpose, provider)

        projects = store.list_projects()
    except ValueError as error:
        st.error(str(error))
        return
    except (OSError, sqlite3.Error):
        st.error("Could not open or update the local project database.")
        return

    if not projects:
        return

    projects_by_id = {project.id: project for project in projects}

    if new_project_id is not None:
        st.session_state["workspace_project_id"] = new_project_id

    project_id = st.selectbox(
        "Project",
        options=list(projects_by_id),
        format_func=lambda item: f"{projects_by_id[item].name} (#{item})",
        key="workspace_project_id",
    )

    st.text(projects_by_id[project_id].purpose)

    render_project_documents(store, projects_by_id[project_id])


def main() -> None:
    """Show the document workspace or the model connectivity test."""
    st.title("S&R AI Assistant")
    section = st.radio("Section", ["Workspace", "Test models"])

    if section == "Workspace":
        render_workspace()
    else:
        render_testing()
