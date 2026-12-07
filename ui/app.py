"""Provide a PDF workspace and model connectivity tests in Streamlit."""

import sqlite3

import streamlit as st

from bootstrap.settings import PROJECT_ROOT
from documents.pdf import PdfPage, read_pdf_pages
from llm import errors as llm_errors
from ui.models import render_testing
from ui.providers import build_client
from ui.review import render_academic_analysis
from workspace.project import Project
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


def render_project_documents(store: ProjectStore, project: Project) -> None:
    """Preview a new upload or reopen a PDF registered under this project."""
    project_id = project.id

    selector_key = f"project_document_{project_id}"
    deleted_key = f"pdf_deleted_{project_id}"
    deletion = st.session_state.pop(deleted_key, None)

    if deletion is not None:
        st.session_state[selector_key] = "upload"

        if deletion:
            st.success("PDF deleted from the project.")
        else:
            st.warning(
                "PDF removed from the project, but its local copy could not be deleted."
            )

    if st.session_state.pop(f"pdf_saved_{project_id}", False):
        st.success("PDF saved. Reopen it from Project document.")

    try:
        documents = {
            document.id: document for document in store.list_documents(project_id)
        }
        document_id = st.selectbox(
            "Project document",
            options=["upload", *documents],
            format_func=lambda item: (
                "Upload a PDF"
                if item == "upload"
                else f"{documents[item].name} (#{item})"
            ),
            key=f"project_document_{project_id}",
            filter_mode=None,
            required=True,
        )

        if document_id == "upload":
            upload = st.file_uploader(
                "PDF Document", type=["pdf"], key=f"project_pdf_{project_id}"
            )

            if upload is None:
                return

            content = upload.getvalue()
            pages = read_pdf_pages(content)

            if st.button("Save documents"):
                if store.save_documents(project_id, upload.name, content):
                    st.session_state[f"pdf_saved_{project_id}"] = True
                    st.rerun()
                else:
                    st.info("This PDF is already saved in this project.")
        else:
            document = documents[document_id]

            with st.expander("Delete PDF"):
                st.text(f"{document.name} (#{document.id})")
                confirmed = st.checkbox(
                    "I confirm deletion of this PDF and its saved review.",
                    key=f"confirm_delete_{document.relative_path}",
                )

                if st.button("Delete PDF", disabled=not confirmed):
                    st.session_state[deleted_key] = store.delete_document(
                        project_id, document
                    )
                    st.session_state.pop(
                        f"academic_draft_{project_id}_{document_id}", None
                    )
                    st.rerun()

            pages = read_pdf_pages(store.read_document(documents[document_id]))

    except ValueError as error:
        st.error(str(error))
        return
    except (OSError, sqlite3.Error):
        st.error("Could not open or save the local project document.")
        return

    render_pdf_preview(pages)

    if document_id != "upload":
        render_academic_analysis(
            store, project, documents[document_id].name, document_id, pages
        )


def render_pdf_preview(pages: list[PdfPage]) -> None:
    """Display extracted text by one-based PDF page number."""
    page_number = st.selectbox("PDF page", [page.number for page in pages])
    page = pages[page_number - 1]
    st.text(page.text or "This page has no extractable text.")


def main() -> None:
    """Show the document workspace or the model connectivity test."""
    st.title("S&R AI Assistant")
    section = st.radio("Section", ["Workspace", "Test models"])

    if section == "Workspace":
        render_workspace()
    else:
        render_testing()
