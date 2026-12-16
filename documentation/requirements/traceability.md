# Requirements Traceability

This document connects the product scope, functional requirements, use cases,
design, diagrams, and planned verification for the Study and Research AI
Assistant.

The [product purpose and scope](../product/purpose-and-scope.md) defines the
academic use and project boundaries. The
[functional specification](functional-specification.md) defines the requirements
and acceptance criteria. The [use-case catalog](use-cases-guide.md) describes the
user goals and scenarios. The [architecture](../design/architecture.md) and
[components and interfaces](../design/components-and-interfaces.md) describe
how the application supports them. The [diagram guide](../design/diagram-guide.md)
explains the related views.

## Requirement coverage

Each row connects a requirement to the use cases, contracts, and diagrams that
support it. The planned checks describe representative scenarios and their
expected results. The functional specification contains the full acceptance
criteria.

| Requirement | Use cases | Design and related views | Planned check and expected result |
| --- | --- | --- | --- |
| [R1. Create an academic project](functional-specification.md#r1-create-an-academic-project) | [UC-01](use-cases/uc-01-create-an-academic-project.md) | [Project creation contract](../design/components-and-interfaces.md#3-create-a-project-and-incorporate-a-document) · [Project work and sources ER model](../design/diagrams/entity-relationship/project-work-and-sources.md) | Submit a valid academic purpose with an unrelated initial attachment. The assistant explains the rejection and lets the user replace the file or explicitly choose to create the project without it. |
| [R2. Evaluate and incorporate relevant documents](functional-specification.md#r2-evaluate-and-incorporate-relevant-documents) | [UC-01](use-cases/uc-01-create-an-academic-project.md) for the initial attachment · [UC-02](use-cases/uc-02-incorporate-a-source-document.md) | [Relevance and storage contracts](../design/components-and-interfaces.md#3-create-a-project-and-incorporate-a-document) · [Admission sequence](../design/diagrams/sequence/document-admission-and-reading-confirmation.md) · [Project work and sources ER model](../design/diagrams/entity-relationship/project-work-and-sources.md) | Submit a document with insufficient evidence of relevance. The assistant asks for context. For a document found relevant, interrupt incorporation after saving the file and before recording its project association. Retrying the same request completes a single incorporation. |
| [R3. Help the user understand a reading](functional-specification.md#r3-help-the-user-understand-a-reading) | [UC-03](use-cases/uc-03-work-through-a-reading.md) | [Reading analysis contract](../design/components-and-interfaces.md#4-work-through-a-reading-and-recover-saved-work) · [Admission sequence](../design/diagrams/sequence/document-admission-and-reading-confirmation.md) · [Chapter analysis flow](../design/diagrams/flowchart/reading-analysis-by-chapter.md) · [Project work and sources ER model](../design/diagrams/entity-relationship/project-work-and-sources.md) | Request reading analysis in the same message as an attachment. The assistant offers to begin after saving the document and waits for a separate instruction. A request to analyze several documents is stopped before extraction. |
| [R4. Save and resume project work](functional-specification.md#r4-save-and-resume-project-work) | [UC-03](use-cases/uc-03-work-through-a-reading.md) for resuming a reading · [UC-04](use-cases/uc-04-retrieve-and-continue-project-work.md) | [Recovery contract](../design/components-and-interfaces.md#4-work-through-a-reading-and-recover-saved-work) · [Conceptual class model](../design/diagrams/class/project-work-and-sources.md) · [Project work and sources ER model](../design/diagrams/entity-relationship/project-work-and-sources.md) | Reopen a project and ask to resume a comparison from another conversation. The assistant recovers its saved point, input analyses, source references, and any recorded open question. For a reading interrupted after saving two chapters, it resumes at the first pending part and uses the saved results. |
| [R5. Investigate an open question using external sources](functional-specification.md#r5-investigate-an-open-question-using-external-sources) | [UC-05](use-cases/uc-05-investigate-an-open-question.md) | [Research contract](../design/components-and-interfaces.md#5-investigate-a-gap-or-inconsistency) · [Research and adoption flow](../design/diagrams/flowchart/external-research-and-source-adoption.md) | Authorize a search and review a finding and its bibliographic reference. The assistant obtains the decision to search before consulting external sources and the decision to adopt the finding before updating the work and bibliography. |
| [R6. Draft, create, edit, and save document versions](functional-specification.md#r6-draft-create-edit-and-save-document-versions) | [UC-06](use-cases/uc-06-draft-text-in-conversation.md) · [UC-07](use-cases/uc-07-create-a-working-document.md) · [UC-08](use-cases/uc-08-edit-a-working-document.md) · [UC-09](use-cases/uc-09-save-a-document-version.md) | [Drafting, editing, and versioning contracts](../design/components-and-interfaces.md#6-draft-edit-version-and-deliver-a-document) · [Version recovery states](../design/diagrams/state/document-version-recovery.md) · [Working documents and versions ER model](../design/diagrams/entity-relationship/working-documents-and-versions.md) | Cause a version save to fail after edit 5, then save edit 6. Retrying the original request recovers the content and presentation captured after edit 5. The working document retains edit 6. |
| [R7. Format and deliver a document copy](functional-specification.md#r7-format-and-deliver-a-document-copy) | [UC-08](use-cases/uc-08-edit-a-working-document.md) for presentation settings · [UC-10](use-cases/uc-10-format-and-obtain-a-document-copy.md) | [Presentation and delivery contract](../design/components-and-interfaces.md#6-draft-edit-version-and-deliver-a-document) · [Working documents and versions ER model](../design/diagrams/entity-relationship/working-documents-and-versions.md) | Save a version with APA, apply a different template to the working document, and request a PDF of the saved version. The PDF reflects the content and presentation of the selected version. |
| [R8. Transfer a saved project through the interface](functional-specification.md#r8-transfer-a-saved-project-through-the-interface) | [UC-11](use-cases/uc-11-export-a-project.md) · [UC-12](use-cases/uc-12-import-a-project.md) | [Project transfer contract](../design/components-and-interfaces.md#7-export-and-import-a-project) · [Import and duplicate handling](../design/diagrams/flowchart/project-import-and-duplicate-handling.md) · [Project work and sources ER model](../design/diagrams/entity-relationship/project-work-and-sources.md) · [Working documents and versions ER model](../design/diagrams/entity-relationship/working-documents-and-versions.md) | Export a project as one file from a consistent saved point and import it into a compatible installation where the project already exists. Both projects remain available and can be edited independently. The copy restores the saved work and its internal references and lets the user continue from the exported point. |

## Pending evidence

| Check | Evidence to record |
| --- | --- |
| Storage and version recovery | Tests that interrupt an incorporation and a version save. Verify that retry preserves valid work, completes a single incorporation, and recovers the originally requested version. |
| Project transfer | An export and import between two compatible installations with different workspace paths. Verify that files open, source and result references resolve within the imported project, saved versions retain their captured state, and work resumes from the saved point. |
| DOC fallback and Word template fidelity | A prototype that produces an editable DOC when DOCX generation fails, plus a comparison of the generated document against the supplied template and the selected content. |
| Diagram rendering | A documentation check showing that the ten Mermaid blocks in the eight diagram files render in GitHub and in the VS Code Markdown preview. |

For each executed check, record the repository revision, the relevant setup,
the observed result, and any limitation. Add a link to the test or its evidence
when available.

## Reference revision

Record the repository commit that incorporates the accepted scope, requirements,
use cases, design, diagrams, and updated traceability links. When a requirement
changes, use its row to identify the affected use cases, contracts, diagrams,
and checks.
