"""Provide a PDF workspace and model connectivity tests in Streamlit."""

import sqlite3
from pathlib import Path
from uuid import uuid4

import streamlit as st
from openai import APIConnectionError, APIStatusError
from pydantic import ValidationError

from documents.pdf import PdfPage, read_pdf_pages
from llm.chat import ChatClient, ChatMessage
from llm import errors as llm_errors
from llm.factory import Provider, create_client
from workspace.academic import AnalysisResult, analyze_pages, assess_purpose
from workspace.projects import Project, ProjectStore

PROJECT_DATABASE = Path(__file__).resolve().parent / ".workspace" / "projects.sqlite3"

QUESTION = (
    "¿Qué significa que una organización sea un sistema abierto? "
    "Responde en dos frases y en español."
)

# QUESTION = "Responde únicamente listo."


def build_client(provider: str) -> ChatClient:
    """Translate a UI provider label and build the corresponding client."""
    providers: dict[str, Provider] = {
        "Ollama (local)": "ollama",
        "OpenAI (cloud)": "openai",
    }
    return create_client(providers[provider])


def create_academic_project(
    store: ProjectStore, name: str, purpose: str, provider: str
) -> int | None:
    """Save the project only after an explicit academic decision."""
    if not name.strip() or not purpose.strip():
        st.error("Enter a project name and a study or research purpose.")
        return None

    try:
        with st.spinner("Checking academic scope..."):
            decision = assess_purpose(build_client(provider), purpose.strip())
    except llm_errors.ConfigurationError as error:
        st.error(str(error))
        return
    except (
        APIConnectionError,
        APIStatusError,
        OSError,
        ValueError,
        KeyError,
        TypeError,
    ):
        st.error("Could not validate the project wit the selected provider.")
        return None

    if decision.status != "academic":
        st.warning(decision.reason)
        return None

    return store.create(name, purpose)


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


def render_academic_analysis(
    store: ProjectStore,
    project: Project,
    document_name: str,
    document_id: int,
    pages: list[PdfPage],
) -> None:
    """Generate and review a draft for a saved PDF."""
    draft_key = f"academic_draft_{project.id}_{document_id}"

    with st.form(f"academic_analysis_{project.id}_{document_id}"):
        selected = st.multiselect(
            "Pages to analyze", [page.number for page in pages if page.text.strip()]
        )
        provider = st.selectbox(
            "Analysis provider", ["Ollama (local)", "OpenAI (cloud)"]
        )
        st.caption(
            "Analysis send the project purpose and selected page text to this provider."
        )
        submitted = st.form_submit_button("Analyze selected page")

    if submitted:
        st.session_state.pop(draft_key, None)
        try:
            with st.spinner("Analyzing selected pages..."):
                result = analyze_pages(
                    build_client(provider),
                    project.purpose,
                    [page for page in pages if page.number in selected],
                )
        except llm_errors.ConfigurationError as error:
            st.error(str(error))
            return
        except ValidationError:
            st.error("Check the provider configuration or retry the analysis.")
            return
        except ValueError as error:
            st.error(str(error))
            return
        except (APIConnectionError, APIStatusError, OSError, KeyError, TypeError):
            st.error("Could not analyze the pages with the selected provider.")
        else:
            if result.status == "supported":
                st.session_state[draft_key] = (uuid4().hex, result)
            else:
                st.warning(f"{result.status}: {result.reason}")

    draft_entry = st.session_state.get(draft_key)
    if draft_entry is not None:
        draft_id, draft = draft_entry

        with st.form(f"review_{draft_id}"):
            st.subheader("Analysis draft")
            st.text(draft.reason)
            edits = []

            for index, finding in enumerate(draft.findings, start=1):
                st.caption(f"{document_name}, PDF page {finding.page}")
                st.text(finding.quote)
                edits.append(
                    st.text_area(
                        f"Interpretation {index}", value=finding.interpretation
                    )
                )

            approve = st.form_submit_button("Approve review")
            reject = st.form_submit_button("Reject draft")

        if approve or reject:
            if approve and any(not edit.strip() for edit in edits):
                st.error("Enter an interpretation for each finding before approving.")
            else:
                decision = "approved" if approve else "rejected"
                if approve:
                    draft = draft.model_copy(
                        update={
                            "findings": [
                                finding.model_copy(
                                    update={"interpretation": edit.strip()}
                                )
                                for finding, edit in zip(
                                    draft.findings, edits, strict=True
                                )
                            ]
                        }
                    )

                try:
                    store.save_review(document_id, decision, draft.model_dump_json())
                except sqlite3.Error:
                    st.error("Could not save the review. Try again.")
                else:
                    del st.session_state[draft_key]
                    st.rerun()

    try:
        saved = store.get_review(document_id)
        if saved is None:
            return

        decision, result_json = saved
        result = AnalysisResult.model_validate_json(result_json)
    except (sqlite3.Error, ValidationError):
        st.error("Could not open the saved review.")
        return

    st.subheader(f"Saved review ({decision})")
    if decision == "approved":
        for finding in result.findings:
            st.caption(f"{document_name}, PDF Page {finding.page}")
            st.text(finding.interpretation)
            st.text(finding.quote)


def render_model_test() -> None:
    """Send the fixed test propmt to the seected provider on demand."""
    provider = st.radio("Proveedor", ["Ollama (local)", "OpenAI (cloud)"])

    st.write(QUESTION)

    if not st.button("Probar modelo"):
        return

    # Load only the selected provider's settings.
    client: ChatClient
    try:
        client = build_client(provider)

        with st.spinner(f"Esperando respuesta de {provider}"):
            reply = client.chat([ChatMessage(role="user", content=QUESTION)])
    except llm_errors.ConfigurationError as error:
        st.error(str(error))
        return
    except ValidationError:
        st.error(f"Revisa las credenciales para {provider}.")
        return
    except APIStatusError as error:
        st.error(f"{provider} rechazó la solicitud HTTP: {error.status_code}")
        return
    except APIConnectionError:
        st.error(f"La conexión con {provider} falló o agotó el tiempo de espera.")
        return
    except (OSError, ValueError, KeyError, TypeError) as error:
        st.error(f"La prueba con {provider} falló: {error}")
        return

    st.success(f"{reply.provider} respondió con {reply.model}.")
    st.write(reply.content)
    st.caption(f"Latencia: {reply.latency_seconds:.2f} s")

    if reply.input_tokens is not None:
        st.caption(f"Tokens de entrada: {reply.input_tokens}")

    if reply.output_tokens is not None:
        st.caption(f"Token de salida: {reply.output_tokens}")


def main() -> None:
    """Show the document workspace or the model connectivity test."""
    st.title("S&R AI Assistant")
    section = st.radio("Section", ["Workspace", "Test models"])

    if section == "Workspace":
        render_workspace()
    else:
        render_model_test()


if __name__ == "__main__":
    main()
