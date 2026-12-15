# Study and Research AI Assistant

## Components and interfaces

This document describes the responsibilities, operation contracts, and logical information model for the assistant. It follows the [architecture](architecture.md) and [functional specification](../requirements/functional-specification.md). Requirement identifiers refer to that specification. The contracts describe what components exchange and the outcomes they report.

## 1. Component responsibilities

| Component | Responsibility |
| --- | --- |
| Application interface | Receives conversational requests, attachments, and confirmations. Presents saved work and operation outcomes. Provides project import and export. |
| Workflow coordinator | Resolves the user's intent in the active project, checks prerequisites, applies project rules, and decides when a workflow can proceed. |
| Document reader | Extracts the table of contents and reading material. Preserves locations such as chapters, sections, or pages and reports material it could not access. |
| Relevance evaluator | Assesses a proposed document against the project purpose using the available evidence. Returns its finding, supporting information, or the clarification needed. |
| Model integration | Interprets supplied material, explains readings, helps evaluate reasoning, and drafts content. |
| Search integration | Retrieves external information for a relevance evaluation or an authorized research question. |
| Workspace storage | Stores project records, source files, conversations, advances, working documents, saved versions, and the state needed to recover pending operations. |
| Document delivery | Generates the requested output from the selected document state and its presentation settings. |
| Project transfer | Packages a coherent saved project and validates and restores an imported project. |

## 2. Logical information model

| Record | Meaning and relationships |
| --- | --- |
| Project | An academic purpose and its workspace. It owns conversations, `SourceDocument` records, `WorkResult` records, and working documents. Its continuation point identifies the last saved activity. An imported copy has its own working identity and retains its origin. |
| Conversation | A dialogue belonging to a project. Its history and identity remain available when an advance originating there is retrieved in another conversation. |
| `SourceDocument` | The source file admitted to the project. Document locations identify the material used in a reading or comparison. |
| `WorkResult` | A recoverable result with its origin and supporting sources. A reading analysis concerns one incorporated document and records the consulted scope and limitations. A comparison can reference several readings and their sources. |
| Working document | The current content, sections, and presentation settings produced within the project. |
| Saved version | The content and presentation settings captured at a user's explicit request. It stays associated with the working document from which it was created. |
| Pending operation | The request, its current step, any saved effect, and the information required to continue. A project creation request can remain pending before a project exists. |

## 3. Create a project and incorporate a document

**R1 and R2.** The coordinator receives the proposed academic purpose and any optional initial attachment. It verifies the academic purpose before completing creation. When the user elects to create a project without an attachment, a verified purpose is sufficient. For a proposed attachment, the coordinator uses the relevance evaluation and storage contracts below. Later submissions consist of one PDF or Word document at a time within a project conversation.

| Relevance evaluation | Contract |
| --- | --- |
| Input | The project purpose, the proposed document, and any clarification the user has supplied. |
| Evidence | The reader obtains the table of contents when available. If it is absent or too general, search retrieves information about the submitted work. The evaluator relates the evidence to the project purpose. |
| Pertinent | Returns the finding and supporting evidence. The coordinator requests incorporation. |
| Unrelated | Returns the reason for rejection. For an initial attachment, the coordinator offers a replacement or creation without the attachment. |
| Pending | Returns the missing information and asks for context. For an initial attachment, the user can also choose a replacement or creation without the attachment. |

The coordinator registers an incorporation request before saving its file. It provides storage with the target project, the file, and the identity of the request. Storage confirms incorporation only after the file is available and its project association is recorded. During creation, the verified purpose and the attachment selected by the user determine which project state can become available.

A retry checks the recorded effects of the same request. If the file and association are present, storage returns the existing result. If only a valid file is present, it completes the association. If the file is missing or incomplete, it reports what remains pending and whether the user must attach it again. Once the document is saved, the coordinator confirms incorporation and offers to begin reading analysis.

## 4. Work through a reading and recover saved work

**R3.** A reading analysis begins on a subsequent user instruction after admission and successful saving, including when the user originally requested analysis along with the attachment. The coordinator resolves the `SourceDocument` and the requested scope. If the user requests a new understanding of multiple documents in one request, the coordinator rejects the request before extraction and explains that one document can be understood at a time. The user can submit a new request for the chosen document.

The extraction is organized by chapter. A request can cover the whole document, selected chapters, or selected pages. Where the document has no identifiable chapters, the reader uses sections or page ranges. A large chapter can be divided into smaller sections for model processing, with the section results integrated into the chapter result. A page range that crosses chapters retains the locations in each chapter.

The reader returns the material, available source locations, and extraction gaps. The model explains the material and, when the user proposes an interpretation, identifies what the source supports and asks a question that helps substantiate the reasoning. The operation reports the consulted scope and any unresolved parts. Completed chapter results are saved with the `SourceDocument` and the conversation of origin so that a later request to continue can build on them. A whole-document analysis integrates the chapter results and identifies any remaining coverage gaps.

**R4.** Given the active conversation and the current request, the coordinator identifies the project and retrieves relevant `WorkResult` records from it. Storage returns those records with their sources and originating conversations. Retrieval can reopen an unfinished activity, supply a saved interpretation, or support a comparison. A comparison can draw on saved analyses of several documents and verify specific source passages. If a required reading analysis has not been completed, the assistant identifies the gap and offers to work through that document separately. When several saved advances match an ambiguous request, the assistant asks the user which one to continue.

## 5. Investigate a gap or inconsistency

**R5.** The model identifies the issue and relates it to the passages or claims under discussion. The coordinator presents that question to the user and obtains authorization before conducting external research. The search integration returns consulted material and its sources. The model explains what the material contributes and identifies unresolved questions.

If a finding could clarify the work, the coordinator presents the proposed contribution and the bibliographic reference. The user decides whether to incorporate both. An approved contribution is applied to the work the user indicated. Findings remain available in the conversation when the user chooses to continue without incorporating them. If the search is interrupted or inconclusive, the assistant describes what it consulted and what remains pending.

## 6. Draft, edit, version, and deliver a document

| Operation | Input and outcome |
| --- | --- |
| Draft in conversation | The user requests help with text. The model supplies a draft in the conversation. |
| Create a working document | The user requests a new project document. The coordinator creates it with the requested content and applicable presentation settings. |
| Apply an edit | The coordinator resolves the working document and scope, asking for clarification if needed. It saves the requested change and preserves content outside that scope. |
| Save a version | On explicit request, storage preserves the current content and presentation settings as a retrievable copy. When the request includes an edit, the version captures the saved result of that edit. |
| Apply presentation settings | The coordinator applies the latest valid APA edition by default. For a supplied format with open aspects, it asks whether to fill them using APA or leave them open. A later template can be applied to the working document while preserving the content developed. |
| Deliver a copy | The coordinator selects the current or saved version and passes its content, presentation settings, and requested output format to document delivery. DOCX is the default. DOC is used as an available fallback after a DOCX generation failure, with the format disclosed. An explicit PDF request uses PDF. |

**R6 and R7.** An edit and a requested version can have separate outcomes. Before attempting to create the versioned copy, the coordinator retains the document state associated with that specific request. If the copy fails after the edit is saved, the working document retains the edit. A retry of the same version request uses its retained state even after subsequent edits. A new version request captures the state selected at the time of that request.

Delivery generates a file from the selected state. A saved version retains the presentation captured with it when the working document later changes. On delivery failure, the assistant reports the outcome and keeps the selected document state available.

## 7. Export and import a project

**R8.** The user selects a saved project through the interface. The transfer component packages its files and records from a consistent saved point. The package carries the incorporated files, conversation histories, saved advances and their provenance, the working documents and saved versions, and the information needed to continue the saved activity.

At the destination, the component checks compatibility, expected files, and references before making the imported project available. It reconstructs the relationships between records and files in the destination workspace. If the same project already exists, the imported project gets an independent working identity and the next available copy name, such as research_copia or research_copia_2. The existing project keeps its data and identity. An incomplete or incompatible import reports the problem and preserves the destination's existing projects. The imported project uses the destination installation's configuration.

## 8. Verification scenarios

| Scenario | Expected result |
| --- | --- |
| Academic purpose with a rejected initial attachment | The user can replace the attachment or explicitly continue without one. |
| Interruption between saving a file and recording its association | A retry of the same request completes a single incorporation and then makes reading analysis available. |
| A request to understand two documents | The request is rejected before extraction and the one-document rule is explained. |
| Whole-document analysis stops after two completed chapters | The saved results are available and the next unprocessed chapter is identified on resumption. |
| Comparison requested in another project conversation | The relevant advances from the same project are recovered with their origins and source references. |
| External research is authorized and a source is found | The assistant presents the finding and asks before applying it to the work and adding its bibliographic reference. |
| A version requested after edit 5 fails and edit 6 is later saved | A retry of the original request captures the state after edit 5. A new request can capture the current state after edit 6. |
| An older APA version is delivered after a template was applied to the working document | The saved version and the current document use their respective content and presentation. |
| A project is imported where it already exists | Both projects open independently. The copy keeps its own references and updates. |

End-to-end verification remains necessary for storage recovery, transfer between independent compatible installations, DOC fallback, and Word template fidelity.
