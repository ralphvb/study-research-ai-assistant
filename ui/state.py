"""Manage session state independently of widget lifecycles."""

import streamlit as st

ACTIVE_PROJECT_TAG = "active_project_id"
WORKSPACE_PROJECT_TAG = "workspace_project_id"


def get_active_project_id() -> int | None:
    """Return the active project, falling back to the existing selector."""
    return st.session_state.get(
        ACTIVE_PROJECT_TAG, st.session_state.get("workspace_project_id")
    )


def set_active_project_id(project_id: int | None) -> None:
    """Store the active project independently of the selector widget."""
    st.session_state[ACTIVE_PROJECT_TAG] = project_id


def remember_project_selection() -> None:
    """Copy the selector's current value into application session state."""
    set_active_project_id(st.session_state[WORKSPACE_PROJECT_TAG])
