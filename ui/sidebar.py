"""Display project creation and selection controls."""

import sqlite3

import streamlit as st

from llm import errors as llm_errors
from ui.models.providers import build_client
from ui.session.state import (
    WORKSPACE_PROJECT_TAG,
    get_active_project_id,
    remember_project_selection,
    set_active_project_id,
)
from workspace.project import Project
from workspace.store import ProjectStore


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


def render_project_selector(store: ProjectStore) -> Project | None:
    """Create or select a project and return the active project."""
    provider = st.selectbox(
        "Validation Provider",
        ["Ollama (local)", "OpenAI (cloud)"],
    )
    st.caption("Creation sends the purpose text to the selected provider.")

    with st.form("create_project", clear_on_submit=True):
        name = st.text_input("Project name")
        purpose = st.text_area("Study or research purpose.")
        submitted = st.form_submit_button("Create project")

    new_project_id = None

    if submitted:
        new_project_id = create_academic_project(store, name, purpose, provider)

    projects = store.list_projects()

    if not projects:
        set_active_project_id(None)
        return None

    projects_by_id = {project.id: project for project in projects}

    if new_project_id is not None:
        set_active_project_id(new_project_id)

    active_project_id = get_active_project_id()

    if active_project_id not in projects_by_id:
        active_project_id = next(iter(projects_by_id))

    set_active_project_id(active_project_id)
    st.session_state[WORKSPACE_PROJECT_TAG] = active_project_id

    project_id = st.selectbox(
        "Project",
        options=list(projects_by_id),
        format_func=lambda item: f"{projects_by_id[item].name} (#{item})",
        key=WORKSPACE_PROJECT_TAG,
        on_change=remember_project_selection,
    )

    return projects_by_id[project_id]
