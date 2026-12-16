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

### 2.1 Project work and sources

The [logical ER model for project work and sources](diagrams/eentity-relationship/project-work-and-sources.md) defines the attributes, relationships, and cardinalities for projects, conversations, sources, activities, and saved results.

| Record | Meaning and relationships |
| --- | --- |
| `Project` | A workspace with a verified academic purpose. It contains conversations, incorporated sources, activities, and working documents. Its last saved activity reference provides a point of entry to the most recent work. Each activity retains its own progress. |
| `Conversation` | A dialogue within one project with its own ordered history. It records the origin of activities and results that can be recovered from other conversations in the same project. |
| `SourceDocument` | A file admitted and saved in the project. Its file reference resolves in that project's workspace. |
| `Activity` | Work that the user can resume. A reading activity preserves the source, original scope, and progress by step. A comparison preserves its selected analyses, saved progress, and any recorded open question. |
| `WorkResult` | A saved result with its originating conversation and any producing activity. A reading result concerns one incorporated document and records the consulted material and limitations. A comparison can draw on several sources and previously saved analyses. |

`ActivityStep` records the order and progress of the parts of a reading. `ActivityInput` identifies the saved analyses selected for a comparison. `WorkResultDependency` identifies the analyses actually used in a saved result. `WorkResultSource` and `SourceLocation` identify the supporting documents and the passage locations available for that result.

A result belongs to the project of its originating conversation. Its producing activity, inputs, and source documents must resolve within that project. A result referenced by a reading step must come from that step's activity.

### 2.2 Working documents and versions

The [logical ER model for working documents and versions](diagrams/entity-relationship/working-documents-and-versions.md) describes the current document, the retained capture, and the saved version. It uses the same `Project` identity as the model for project work and sources.

| Record | Meaning and relationships |
| --- | --- |
| `WorkingDocument` | A document within one project. It holds the current ordered content and presentation settings. |
| `VersionRequest` | An explicit request to save a version of a working document. It identifies the request on retry and links to its snapshot once the requested state has been captured. |
| `DocumentSnapshot` | The captured content and presentation settings for the document at the requested point. Later edits to the working document leave that capture available for the original request. |
| `SavedVersion` | An available version associated with one snapshot. The snapshot identifies its working document and supplies the content and settings for retrieval and delivery. |

A version request can wait for a preceding edit. After the edit is saved, the coordinator retains the resulting state before attempting to save the version. A request and its snapshot must refer to the same working document. A snapshot can support at most one saved version. A saved version restored in another installation can be retrieved through its snapshot independently of the original request record.

### 2.3 Pending operations and recovery

`Activity` holds saved progress in academic work, such as completed reading steps and an open question in a comparison. Recovery of a pending operation concerns a specific request, its saved effects, and the work still needed to complete it. `VersionRequest` is the specific record for recovering a request to save a version.

An operation that supports retry retains its request identity, its target when known, the information needed to continue, and references to any effects that can be verified. A project creation request can be pending before a project exists. The operation contract defines the evidence required before confirming completion.

When the user retries a request, the coordinator checks the recorded effects for that request. It returns an already verified result or uses the saved effects to complete the remaining work. If the outcome remains uncertain, it reports what can be verified and what is still pending. When a request has multiple outcomes, each is preserved and reported separately. The interface shows an outcome as available after the relevant records and files have been verified.

#### Open recovery decisions

| Area | Decision to resolve |
| --- | --- |
| Recovery records | Decide whether operations share a common record or persist recovery information in operation-specific records. Define which records must survive an application restart and when temporary recovery information can be released. |
| Project creation and source incorporation (UC-01, UC-02) | Define how to identify a creation request before a project exists and how to associate staged records or files with that request. Define the evidence used to reuse a saved file or ask for the attachment again. |
| Editing and versioning (UC-08, UC-09) | Define how to verify that a specific edit was saved when its confirmation was lost and later edits have changed the document. For the version request, define how the association to its captured state and any completed version is stored and recovered. |
| Copy delivery and project export (UC-10, UC-11) | Define whether retry retrieves an already generated file or regenerates it from the original selected state. Specify how to retain access to that state if the working document or project changes before retry. |
| Project import (UC-12) | Define how an import request is associated with the destination copy, including when availability could not be confirmed. Specify the checks that distinguish a partial restoration from a completed import. |
| Transfer of unfinished operations (R8) | Define whether any pending operation can resume in another installation and what recovery information would have to travel with it. Project transfer already carries saved academic progress and its relationships. |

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

A retry checks the recorded effects of the same request. If the file and association are present, storage returns the existing result. If only a valid file is present, it completes the association. If the file is missing or incomplete, it reports what remains pending and whether the user must attach it again. Once the document is saved, the coordinator confirms incorporation and offers to begin reading analysis. Creation and incorporation follow the [common recovery contract](#23-pending-operations-and-recovery). The creation outcome is verified against the requested project state, including an initial file and its association when the user proceeds with that file.

## 4. Work through a reading and recover saved work

**R3.** A reading analysis begins on a subsequent user instruction after admission and successful saving, including when the user originally requested analysis along with the attachment. The coordinator resolves the `SourceDocument` and the requested scope. If the user requests a new understanding of multiple documents in one request, the coordinator rejects the request before extraction and explains that one document can be understood at a time. The user can submit a new request for the chosen document.

The extraction is organized by chapter. A request can cover the whole document, selected chapters, or selected pages. Where the document has no identifiable chapters, the reader uses sections or page ranges. A large chapter can be divided into smaller sections for model processing, with the section results integrated into the chapter result. A page range that crosses chapters retains the locations in each chapter.

The reader returns the material, available source locations, and extraction gaps. The model explains the material and, when the user proposes an interpretation, identifies what the source supports and asks a question that helps substantiate the reasoning. The operation reports the consulted scope and any unresolved parts. Completed chapter results are saved as `WorkResult` records with their source and originating conversation. `ActivityStep` records the requested order and progress of each part. A retry or continuation starts from the first pending part and uses the results already saved. A whole-document analysis integrates the chapter results and identifies any remaining coverage gaps.

**R4.** Given the active conversation and the current request, the coordinator identifies the project and retrieves relevant `WorkResult` records from it. Storage returns those records with their sources and originating conversations. For a continuation, it also recovers the selected activity and its saved progress. A comparison can resume with its selected analyses and any recorded open question. When the assistant saves a comparison result, it records the analyses actually used and can verify specific source passages. If a required reading analysis has not been completed, the assistant identifies the gap and offers to work through that document separately. When several saved advances match an ambiguous request, the assistant asks the user which one to continue.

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

**R6 and R7.** An edit and a requested version can have separate outcomes. Before attempting to save the version, the coordinator links its `VersionRequest` to the retained `DocumentSnapshot`. When the user asks to edit and save a version together, the snapshot captures the state after the edit is saved. If version saving fails, the edit remains available in the working document. A retry of the same request verifies whether the version already exists and completes any pending save from its original snapshot. A new request captures the state selected at the time of that request.

Delivery generates a file from the current `WorkingDocument` or the snapshot of a selected `SavedVersion`. Presentation instructions supplied only for that copy apply to the file being generated. On delivery failure, the assistant reports the outcome and keeps the selected document state available.

## 7. Export and import a project

**R8.** The user selects a saved project through the interface. The transfer component packages its files and records from a consistent saved point. The package carries the incorporated files, conversation histories, saved advances and their provenance, the working documents, and saved versions with their snapshots. It also carries saved activity progress, including reading steps and comparison inputs as applicable, and the project's reference to its last saved activity.

At the destination, the component checks compatibility, expected files, and references before making the imported project available. It reconstructs the relationships between records and files within the restored project. These include the links from activity progress to saved results and from saved versions to their snapshots. If the same project already exists, the imported project gets an independent working identity and the next available copy name, such as research_copia or research_copia_2. The existing project keeps its data and identity. An incomplete or incompatible import reports the problem and preserves the destination's existing projects. The imported project uses the destination installation's configuration. A retry of the same import request first checks for an already verified restored project. A new request to import the same project follows the independent copy rule.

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
| An earlier comparison is resumed from another conversation after importing an independent project copy | The comparison retains its open question and can retrieve the selected analyses and their sources inside the imported project. |
| Import restoration succeeds, but the operation stops before confirmation | Retrying the same request retrieves and confirms the restored project. A new import request can create another independent copy. |

End-to-end verification remains necessary for storage recovery, transfer between independent compatible installations, DOC fallback, and Word template fidelity.
