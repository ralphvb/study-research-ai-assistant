# Study and Research AI Assistant

## Components and interfaces

This document defines component responsibilities, the logical information
model, and application contracts for architecture version 1.0.

It follows the [architecture](architecture.md) and
[functional specification](../requirements/functional-specification.md).
Requirement identifiers refer to R1–R10.

The [user interface](user-interface.md) defines the agreed presentation.
[Source-code organization](source-code-organization.md) assigns responsibilities
to packages and files.

Concrete Python signatures, recovery records, and transaction mechanisms are
developed during their implementation increments.

## 1. Component responsibilities

### 1.1 Functional modules

| Module | Responsibility | Collaborations |
| --- | --- | --- |
| `projects` | Verify the academic purpose, coordinate project creation, and recover its outcome. | Purpose evaluation, project persistence, and source admission for an initial attachment. |
| `source_documents` | Evaluate relevance, incorporate sources, provide access to their stored files, and perform deletion under its defined policy. | Readers, relevance evaluation, search, file storage, and persistence. |
| `conversations` | Preserve conversations and their ordered histories within a project. | Project context and the application operations performed through each conversation. |
| `activities` | Coordinate reading and comparison work, preserve progress, and resume the selected activity. | Sources, readers, model interpretation, and saved results. |
| `work_results` | Save and retrieve results with their originating conversation, sources, locations, and dependencies. | Conversations, activities, and source documents. |
| `working_documents` | Coordinate creation, editing, versioning, viewing, delivery, and deletion of working documents. | Drafting, persistence, and generation. |
| `research` | Coordinate the research question, search authorization, findings, and adoption. | Search, model analysis, conversations, and the contribution's selected destination. |
| `project_transfer` | Export a coherent saved project and restore it with valid internal references. | Participating modules and package handling. |

Related entities belong to the module administering their shared rules and
operations.

Services coordinate the operations for which their module is responsible.
Cross-module collaboration uses public application operations or explicit
capability contracts.

### 1.2 Shared capabilities

| Component | Responsibility |
| --- | --- |
| Application interface | Receive requests, attachments, selections, clarifications, and confirmations and present application outcomes. |
| Dependency composition | Construct services and connect concrete collaborators. |
| Provider selection | Supply the selected model capability for subsequent model-assisted requests. |
| Provider diagnostics | Execute a diagnostic for an identified provider and return its observed outcome. |
| Database support | Configure SQLite connections and apply schema changes in sequence. |
| Filesystem support | Provide shared file operations used by module adapters. |
| Model clients | Communicate with providers and translate responses and errors into the common client contract. |
| Document readers | Extract structure, text, available locations, and access limitations. |
| Search providers | Retrieve material and source information for supplied queries. |
| Document generators | Produce files from selected content, presentation, and output format. |

Application services determine academic decisions, operation order, user
confirmations, and conditions for availability.

Provider selection and diagnostics are application capabilities supplied to
the UI through dependency composition.

### 1.3 Contract organization

Each module's `contracts.py` declares the capabilities required by its
consumers. Separate interfaces describe distinct needs.

Contracts specify the following aspects where applicable.

| Aspect | Information |
| --- | --- |
| Purpose | Capability and participating responsibilities. |
| Input | Project context, selected records, content, scope, and request identity. |
| Preconditions | Evidence and user decisions required before execution. |
| Result | Verified success, rejection, clarification, pending work, or reported failure. |
| Effects | Records, files, and relationships affected. |
| Recovery | Retained evidence and behavior when the same request is retried. |
| Consistency | Effects requiring joint confirmation and their coordination scope. |
| Provider context | Selected capability associated with a model-assisted attempt. |

Contracts use application concepts. Adapters translate technical representations
and failures into the agreed outcomes.

Implementations preserve the meaning of their contracts, including behavior
beyond method signatures.

Persistence spanning several repositories requires an explicit coordination
contract and confirmation boundary.

### 1.4 Presentation responsibilities

| Area | Responsibility |
| --- | --- |
| Projects sidebar | Present project selection and creation. |
| Options navigation | Select the conversation or documents view and apply contextual visibility. |
| Provider controls | Select the general provider and present its diagnostic state. |
| Conversation | Present history, collect requests and attachments, and obtain decisions. |
| Project files | Present source and working-document groups, actions, and document detail. |
| Presentation state | Retain selections, message drafts, and open controls within their context. |

The UI receives application operations prepared by dependency composition.
Persistent histories, academic progress, and recoverable requests are obtained
through application services.

## 2. Logical information model

### 2.1 Project work and sources

The [logical ER model](diagrams/entity-relationship/project-work-and-sources.md)
defines the attributes, relationships, and cardinalities.

| Record | Meaning | Responsible module |
| --- | --- | --- |
| `Project` | Workspace with a verified academic purpose and a reference to its last saved activity. | `projects` |
| `Conversation` | Dialogue within one project with its own ordered history. | `conversations` |
| `SourceDocument` | Admitted source with a stored file reference resolving within its project workspace. | `source_documents` |
| `Activity` | Resumable work retaining reading scope or comparison inputs, progress, and any recorded open question. | `activities` |
| `WorkResult` | Saved content with its originating conversation, any producing activity, and applicable limitations. | `work_results` |
| `ActivityStep` | Ordered reading part and its progress, with an associated result when applicable. | `activities` |
| `ActivityInput` | Saved analysis selected for a comparison. | `activities` |
| `WorkResultSource` | Association between a result and its supporting document. | `work_results` |
| `SourceLocation` | Available passage locations within a result–source association. | `work_results` |
| `WorkResultDependency` | Saved analysis actually used to produce another result. | `work_results` |

The following integrity rules apply.

- A result belongs to the project of its originating conversation.
- Its activity, inputs, and sources resolve within that project.
- A reading activity and reading result concern one incorporated source.
- A result referenced by a reading step comes from that step's activity.
- A source location belongs to its result–document association.
- Earlier comparison results retain the dependencies actually used to produce
  them when later activity inputs change.
- The project's last saved activity reference resolves within that project.

Deletion policies must specify how retained information preserves meaningful
provenance and integrity when a referenced document is removed.

### 2.2 Working documents and versions

The [working-document ER model](diagrams/entity-relationship/working-documents-and-versions.md)
uses the same project identity.

The `working_documents` module administers these records.

| Record | Meaning |
| --- | --- |
| `WorkingDocument` | Current ordered content and presentation settings of a project document. |
| `VersionRequest` | Explicit version request with an identity retained for retry and an association to its capture. |
| `DocumentSnapshot` | Content and presentation retained for the selected document state. |
| `SavedVersion` | Available version associated with one snapshot. |

A request can await a preceding edit. After that edit is saved, the resulting
state is retained before attempting version saving.

A request and its capture refer to the same working document.
A snapshot supports at most one saved version.

A saved version refers directly to its snapshot so that it can be retrieved
after import independently of the original request record.

Later edits preserve the capture associated with an earlier request.
Deletion policies specify the lifecycle of related snapshots and versions.

### 2.3 Pending operations and recovery

Activities preserve progress in academic work.
Operation recovery preserves the identity, verified effects, and pending work
of a particular request.

A retryable operation retains its request identity, target when known,
continuation data, and references to verifiable effects.

A creation request can remain pending before a project exists.

On retry, the responsible service returns a verified result or completes
remaining work using retained evidence.

Uncertain outcomes identify what can be verified and what remains pending.
Requests with several effects report each outcome separately.

The UI presents availability after the required records, files, and
relationships have been verified.

`VersionRequest` provides the specific identity and capture required for
version recovery. Other recovery representations are defined with their
operation contracts.

#### Open recovery decisions

| Area | Decision to resolve |
| --- | --- |
| Recovery records | Common or operation-specific representations, survival across restart, and release of temporary information. |
| Creation and incorporation | Request identity before project creation, staged files and records, and evidence for reuse or reattachment. |
| Clarification | How additional context updates a pending request and when reevaluation is required. |
| Editing and versioning | Verification after lost confirmation, retained captures, and later edits. |
| Delivery and export | Retrieval or regeneration from the originally selected state. |
| Import | Association with the destination copy and verification of restoration completeness. |
| Deletion | Recovery of partial record removal and physical cleanup under the defined policy. |
| Provider changes | Provider identity and continuation behavior for running or recoverable academic requests. |
| Transfer of unfinished operations | Portability and required recovery information across installations. |

## 3. Create a project and incorporate a document

### 3.1 Project creation

The `projects` service coordinates UC-01 under R1 and R2.

It receives the name, proposed academic purpose, and optional initial
attachment.

The purpose evaluator returns an academic decision, rejection, or clarification
request with an explanation.

| Outcome | Application response |
| --- | --- |
| Academic | Continue toward the state requested by the user. |
| Outside scope | Explain the rejection and close the attempt. |
| Requires clarification | Ask for missing information and retain the pending request. |
| Interrupted evaluation | Preserve recoverable progress and identify verification as pending. |

A verified purpose is sufficient when the user submits no attachment or
explicitly chooses to proceed without one.

When the user proceeds with an attachment, creation also requires successful
incorporation through `source_documents`.

For creation without an attachment, the project and completed creation
outcome require joint confirmation.

The attachment path requires a defined coordination mechanism for staged
records and files.

The first implementation increment for creation without an initial attachment
uses `ProjectCreationRequest`, owned by `projects`.

It retains a request UUID, the proposed project name and purpose, an optional
purpose evaluation, and the completed project's UUID when available.

Its status is derived from those values.

| Recorded data | Status |
| --- | --- |
| No purpose evaluation | `pending_evaluation` |
| Unclear purpose | `awaiting_clarification` |
| Out-of-scope purpose | `rejected` |
| Academic purpose without a completed project | `ready_to_save` |
| Academic purpose with a completed project reference | `created` |

An evaluation applies to the complete proposed purpose stored with it.
A revised purpose requires clearing or replacing that evaluation.
Technical evaluation failures leave verification pending; they do not
constitute academic rejection.

The request identity is retained across retries.
The project reference records a completed creation outcome.
The persistence contract must confirm that outcome and the corresponding
project together.

These model invariants describe valid request data.
Durable recovery, allowed transitions, and duplicate prevention are
implemented through the application service and persistence contracts.

Creation with an initial attachment requires additional admission and
coordination behavior before an academic evaluation permits saving.

### 3.2 Relevance evaluation

The `source_documents` service coordinates UC-02 and the admission portion
of UC-01.

Each submission contains one PDF or Word document.

| Aspect | Contract |
| --- | --- |
| Input | Project purpose, proposed document, and supplied clarification. |
| Evidence | Obtain the table of contents. If absent or insufficient, retrieve information about the work through search. |
| Relevant | Return the finding and supporting evidence. |
| Unrelated | Explain rejection and keep the file outside incorporated sources. |
| Pending | Identify missing evidence or context and retain the assessment for continuation. |

For a rejected or pending initial attachment, the user can provide context,
replace the file, or explicitly continue without it.

The service coordinates evidence gathering.
The evaluator interprets the supplied evidence.
Relevance search follows R2.

### 3.3 Incorporation and confirmation

Register the incorporation request before saving the file.
Storage operations receive its identity, target project, and file.

Confirm incorporation after verifying the file and project association.

| State on retry | Required behavior |
| --- | --- |
| File and association available. | Return the existing result. |
| Valid file available and association pending. | Complete the association for the request. |
| File missing or incomplete. | Report pending work and request reattachment when necessary. |
| Outcome uncertain. | Report verified effects and unresolved work. |

After incorporation, confirm saving and offer reading.
A subsequent user instruction starts UC-03.

Creation and incorporation follow the
[common recovery contract](#23-pending-operations-and-recovery).

## 4. Work through a reading and recover saved work

### 4.1 Reading analysis

The `activities` service coordinates UC-03 under R3 and R4.

Reading starts after incorporation and a subsequent user instruction,
including when the attachment message requested analysis.

Resolve one source and the requested scope.
A new multi-document reading request is rejected before extraction.

Extraction follows chapters, or sections and page ranges when needed.
Large chapters can be processed in sections and integrated into a chapter
result. Locations remain associated with the material examined.

| Capability | Outcome |
| --- | --- |
| Source access | Resolve an incorporated source within the active project. |
| Reading | Return material, available locations, and extraction gaps. |
| Analysis | Explain supplied material with support and limitations. |
| Reasoning support | Identify source support and ask a concrete question about the user's interpretation. |
| Result persistence | Save content, coverage, source, originating conversation, and producing activity. |
| Progress persistence | Record ordered steps and pending work. |

Saved results and step progress require a recoverable association.
Detailed design defines their confirmation scope.

Continuation starts at the first pending part and uses earlier results.
Whole-document analysis integrates available chapter results and identifies
remaining coverage gaps.

### 4.2 Saved work and comparisons

UC-04 retrieves relevant work within the active project.

Recover results with their origins, sources, and available locations.
A comparison retains selected analyses, progress, and any recorded open
question.

A saved comparison records the analyses actually used.
Specific passages can be retrieved when a claim requires verification.

If a required reading is incomplete, identify it and offer separate reading.
If several activities match an ambiguous request, ask the user to select one.

## 5. Investigate a gap or inconsistency

The `research` service coordinates UC-05 under R5.

Relate the issue to relevant passages or claims, agree on the question,
and obtain authorization before external search.

Search returns consulted material and sources.
Findings analysis explains their contribution and unresolved questions.

| Decision | Required behavior |
| --- | --- |
| Search authorization | Agree on the question and obtain the user's decision. |
| Findings review | Present sources, contributions, and uncertainty. |
| Adoption | Present the contribution and reference and obtain approval for both. |
| Destination | Clarify the receiving work when ambiguous. |

Apply approved content through the destination's application operations.
Report the contribution and reference outcomes separately.

Declined findings remain in the conversation.
Interrupted research identifies consulted material and pending work.

`research/adapters/search/external.py` translates research queries and results.
Admission search follows R2 through its applicable contract.

## 6. Draft, edit, version, and deliver a document

The `working_documents` service coordinates UC-07–UC-10.
UC-06 presents proposed text in conversation.

| Operation | Outcome |
| --- | --- |
| Draft | Present proposed text in the conversation. |
| Create | Save requested content, sections, and presentation settings. |
| Edit | Save the requested change and preserve work outside its scope. |
| Version | Retain the selected content and presentation and save a retrievable version. |
| Presentation | Apply current APA defaults or supplied instructions and resolve open aspects with the user. |
| Delivery | Generate the selected state in the applicable format. |

For an edit followed by a version, save the edit before capture.

Retain the snapshot and its request association before version saving.
If version saving fails, preserve the edit and recover from the original
snapshot on retry.

A new version request captures its own selected state.

DOCX is the default. DOC is an available fallback after DOCX failure,
with the delivered format identified. An explicit PDF request uses PDF.

Copy-specific settings apply to that generated file.
Saving a presentation change follows the editing operation.

Delivery failure reports the outcome and preserves access to the selected
state according to its recovery contract.

## 7. Export and import a project

### 7.1 Export

The `project_transfer` service coordinates UC-11 under R8.

Select a consistent saved point and collect its records and files.

The package carries the following information.

- Purpose and incorporated sources.
- Conversations and histories.
- Results, provenance, locations, and dependencies.
- Activities, steps, inputs, and saved progress.
- Last saved activity reference.
- Working documents and saved versions with their snapshots.

Verify expected contents and internal references before delivery.
An unverifiable saved point or missing content leaves export incomplete.

### 7.2 Import

The service coordinates UC-12.

Verify compatibility, contents, and references, then coordinate restoration
and availability.

Reconstruct relationships within the restored project.
If the project already exists, assign an independent identity and the next
available copy name.

Retry checks for an existing verified restoration before completing
remaining work.

Incomplete import preserves existing destination projects.
Subsequent work uses the destination installation's configuration.

## 8. Browse and manage project documents

### 8.1 List and context

UC-13 implements R9.

Document listing operations receive the selected project identity.
The interface combines incorporated sources and working documents into
their corresponding groups.

Each operation resolves records within that project.

The UI presents group availability and empty states.
A project change clears the previous document selection and open actions.

Switching views preserves the conversation and its message draft.

### 8.2 View and download

| Target | View | Download |
| --- | --- | --- |
| Incorporated source | Return available content or the file with access limitations. | Return the stored source file and its availability outcome. |
| Working document | Return current content or the selected saved version. | Follow UC-10 using the selected state. |

The result identifies the document and version where applicable.

Unavailable or partial content is reported explicitly.
The UI provides a return action to the project list.

### 8.3 Deletion

The responsible source or working-document service resolves the target
and determines the effects of the applicable policy.

Before execution, the UI obtains confirmation identifying the document
and those effects.

| Outcome | Application and UI behavior |
| --- | --- |
| Cancelled | Preserve the document. |
| Completed | Report verified removal, refresh the list, and clear the removed selection. |
| Partial | Report verified removal and pending record changes or file cleanup. |
| Uncertain | Retain available evidence and recover according to the operation contract. |

The application verifies the target and confirmation scope before applying
persistent changes.

Deletion policies must define treatment of related results, activities,
captures, versions, and provenance. Their effects remain pending detailed
definition and must preserve the agreed meaning of retained work.

## 9. Select and test the general model provider

### 9.1 Provider selection

UC-14 implements R10.

Selection receives the requested provider identity and supplies the capability
used by subsequent model-assisted operations.

Initial choices are OpenAI and Ollama.
Selection and testing are available before project selection.

The contract identifies how the selected capability reaches purpose
evaluation, source evaluation, reading, research analysis, and drafting.

Running and recoverable academic requests require explicit provider-change
and continuation semantics.

### 9.2 Diagnostic operation

The diagnostic receives an identified provider selection, resolves its local
configuration, and constructs its client through the factory.

It sends the diagnostic request and returns the observed result.

| Outcome | Result information |
| --- | --- |
| Successful | Response, tested provider, reported model, latency, and token counts when available. |
| Configuration failure | Identified provider and invalid or missing configuration outcome. |
| Connection failure | Provider availability or timeout outcome. |
| Request failure | Provider rejection translated into the common error contract. |
| Response failure | Invalid, empty, or incomplete response outcome. |

The UI presents pending and running states around execution.

Each attempt retains its tested provider identity.
If selection changes during the diagnostic, its completed result remains
associated with the original provider.

The current selection retains its own test state.

A diagnostic result describes its observed request and configuration.
Subsequent academic requests perform their own validation.

## 10. Verification scenarios

| Scenario | Expected result |
| --- | --- |
| Academic purpose with an unrelated initial attachment. | Replacement or explicit creation without the attachment remains available. |
| Creation completes before confirmation. | Retry retrieves the existing project. |
| Incorporation stops after file saving. | Retry verifies effects and completes one incorporation. |
| Reading is requested with the attachment. | Analysis waits for the subsequent instruction. |
| New reading requests several documents. | The request is stopped before extraction. |
| Reading stops after two chapters. | Continuation selects the first pending part and uses saved results. |
| A comparison resumes from another conversation. | Progress, inputs, origins, and sources are recovered within the project. |
| Research produces a useful finding. | Adoption approval precedes changes to the work and bibliography. |
| Version saving fails before a later edit. | Retry uses the original capture. |
| An older version is delivered after a template change. | Generation uses the selected content and presentation. |
| A project is imported as an independent copy. | Restored references resolve within the copy. |
| Documents is requested without a selected project. | The navigation option remains hidden. |
| The project changes while a document is selected. | The previous selection is cleared and the list follows the new context. |
| A source or working document is downloaded. | The stored file or generated selected state is delivered. |
| Deletion is cancelled. | The document remains available. |
| Deletion completes partially. | Verified effects and pending work are reported. |
| A provider is selected and tested. | The diagnostic uses that selection and reports its actual outcome. |
| Selection changes during a diagnostic. | The result identifies its original provider. |

Unit tests exercise model rules and service decisions.
Shared scenarios examine contract behavior.
Integration checks examine concrete persistence, translation, and recovery.

The [verification strategy](verification-strategy.md) defines evidence scope.
The [traceability matrix](../requirements/traceability.md) connects the
requirements, use cases, contracts, and checks.
