# Requirements Traceability

This document connects the product scope, functional requirements, design,
diagrams, and planned verification for the Study and Research AI Assistant.

The [product purpose and scope](../product/purpose-and-scope.md) defines the
academic use and project boundaries. The
[functional specification](functional-specification.md) defines the requirements
and acceptance criteria. The [architecture](../design/architecture.md) and
[components and interfaces](../design/components-and-interfaces.md) describe
how the application supports them. The [diagram guide](../design/diagram-guide.md)
explains the related views.

## Requirement coverage

The requirement-to-design links have been reviewed. The checks below are
planned and describe expected results. Each check covers a representative
scenario. The functional specification holds the full acceptance criteria.

| Requirement | Design and related view | Planned check and expected result |
| --- | --- | --- |
| [R1. Create an academic project](functional-specification.md#r1-create-an-academic-project) | [Project creation contract](../design/components-and-interfaces.md#3-create-a-project-and-incorporate-a-document) | Submit a valid academic purpose with an unrelated initial attachment. The assistant explains the rejection and waits for the user to replace the file or choose to create the project without it. |
| [R2. Evaluate and incorporate relevant documents](functional-specification.md#r2-evaluate-and-incorporate-relevant-documents) | [Relevance and storage contracts](../design/components-and-interfaces.md#3-create-a-project-and-incorporate-a-document) · [Admission sequence](../design/diagrams/document-admission-and-reading-confirmation-sequence-diagram.md) | Submit a document with insufficient information for a relevance decision. The assistant asks for context. For a document found relevant, a retry after a failure between file saving and project association completes a single incorporation. |
| [R3. Help the user understand a reading](functional-specification.md#r3-help-the-user-understand-a-reading) | [Reading analysis contract](../design/components-and-interfaces.md#4-work-through-a-reading-and-recover-saved-work) · [Chapter analysis flow](../design/diagrams/reading-analysis-by-chapter-flowchart.md) | Request analysis of two documents. The assistant rejects the request before extraction. For a valid single-document request, interrupt analysis after two chapters are saved. Resuming starts at the first pending part and uses the saved results in the synthesis. |
| [R4. Save and resume project work](functional-specification.md#r4-save-and-resume-project-work) | [Recovery contract](../design/components-and-interfaces.md#4-work-through-a-reading-and-recover-saved-work) · [Project Work and Sources](../design/diagrams/project-work-and-sources-class-diagram.md) | Reopen a project and ask for a comparison from a different conversation. The assistant recovers the relevant result, its originating conversation and sources, and the saved point from which the user can continue. |
| [R5. Investigate an open question using external sources](functional-specification.md#r5-investigate-an-open-question-using-external-sources) | [Research contract](../design/components-and-interfaces.md#5-investigate-a-gap-or-inconsistency) · [Research and adoption flow](../design/diagrams/external-research-and-source-adoption-flowchart.md) | Authorize a search and review a useful finding. The assistant presents the finding and its reference. The work and bibliography are updated after the user approves the addition. |
| [R6. Draft, create, edit, and save document versions](functional-specification.md#r6-draft-create-edit-and-save-document-versions) | [Editing and versioning contract](../design/components-and-interfaces.md#6-draft-edit-version-and-deliver-a-document) · [Version recovery states](../design/diagrams/document-version-recovery-state-diagram.md) | Cause a version save to fail after edit 5, then save edit 6. Retrying the original version request produces a copy of the content and presentation captured after edit 5. The working document retains edit 6. |
| [R7. Format and deliver a document copy](functional-specification.md#r7-format-and-deliver-a-document-copy) | [Presentation and delivery contract](../design/components-and-interfaces.md#6-draft-edit-version-and-deliver-a-document) | Save a version with APA, apply a different template to the working document, and request a PDF of the saved version. The output reflects the content and presentation of the selected version. |
| [R8. Transfer a saved project through the interface](functional-specification.md#r8-transfer-a-saved-project-through-the-interface) | [Project transfer contract](../design/components-and-interfaces.md#7-export-and-import-a-project) · [Import and duplicate handling](../design/diagrams/project-import-and-duplicate-handling-flowchart.md) | Import a project that already exists in another compatible installation. Both projects remain accessible. The imported copy retains its source files, histories, work results, and saved versions. Later edits affect the project being edited. |

## Pending evidence

| Check | Evidence to record |
| --- | --- |
| Storage and version recovery | A test that interrupts a save and verifies that retrying preserves valid work, avoids duplicate incorporation, and recovers the originally requested version. |
| Project transfer | An export and import between two compatible installations with different workspace paths. Verify that files open, references resolve within the imported project, and work can resume from the saved point. |
| DOC fallback and Word template fidelity | A prototype that produces an editable DOC when DOCX generation fails, plus a comparison of the generated document against the supplied template and the selected content. |
| Diagram rendering | A documentation check showing that the six diagram files render in GitHub and in the VS Code Markdown preview. |

For each executed check, record the repository revision, the relevant setup,
the observed result, and any limitation. Add a link to the test or its evidence
when available.

## Reference revision

Record the repository commit that contains the accepted scope, requirements,
architecture, design, and diagrams once the documentation is incorporated.
When a requirement changes, use its row to identify the affected contracts,
diagrams, and checks.