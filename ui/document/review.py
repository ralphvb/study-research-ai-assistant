"""Display cited document analysis and human review controls."""

import sqlite3
from uuid import uuid4

import streamlit as st
from pydantic import ValidationError

from academic.analysis import AnalysisResult, analyze_pages
from documents.pdf import PdfPage
from llm import errors as llm_errors
from ui.models.providers import build_client
from workspace.project import Project
from workspace.store import ProjectStore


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
        except llm_errors.LLMError as error:
            st.error(str(error))
            return
        except ValidationError:
            st.error("Check the provider configuration or retry the analysis.")
            return
        except ValueError as error:
            st.error(str(error))
            return
        except (OSError, KeyError, TypeError):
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
