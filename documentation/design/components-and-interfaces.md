# Study and Research AI Assistant

## Components and interfaces

This document describes component responsibilities, application contracts,
and the logical information model of the assistant.

It follows the [architecture](architecture.md) and
[functional specification](../requirements/functional-specification.md).
Requirement identifiers refer to that specification.

The third analysis and design iteration assigns responsibilities to functional
modules and defines the boundaries for the manual refactor. Concrete Python
signatures, recovery representations, and transaction mechanisms are developed
during the corresponding implementation increments.

## 1. Component responsibilities

### 1.1 Functional modules

| Module | Responsibility | Collaborations |
| --- | --- | --- |
| `projects` | Verify the academic purpose, coordinate project creation, and recover its outcome. | Purpose evaluation, project persistence, and source admission when an initial attachment is supplied. |
| `source_documents` | Evaluate relevance, incorporate a source, and verify its file and project association. | Document reading, relevance evaluation, search, file storage, and persistence. |
| `conversations` | Preserve each conversation and its ordered history within a project. | Project identification and the application operations carried out through that conversation. |
| `activities` | Coordinate reading and comparison work, preserve progress, and resume the selected activity. | Source documents, document reading, model interpretation, and saved results. |
| `work_results` | Save and retrieve results with their originating conversation, source references, and dependencies. | Conversations, activities, and incorporated source documents. |
| `working_documents` | Coordinate document creation, editing, presentation, versioning, and delivery. | Drafting, document persistence, and file generation. |
| `research` | Coordinate the research question, search authorization, findings, and adoption decision. | Search, model analysis, conversations, and the selected destination for an approved contribution. |
| `project_transfer` | Export a coherent saved project and restore an imported project with valid internal references. | The records and files administered by participating modules and package handling. |

Each module administers its concepts through application operations.
Related records can belong to the same module when their rules and lifecycle
require coordinated treatment.

A module's services coordinate the operations for which it is responsible.
Cross-module collaboration uses public application operations or explicit
capability contracts.

### 1.2 Shared technical components

| Component | Responsibility |
| --- | --- |
| Application interface | Receives requests, attachments, clarifications, and decisions. Presents saved work and verified operation outcomes. Provides project import and export. |
| Dependency composition | Constructs services, repositories, evaluators, and other collaborators and connects their concrete implementations. |
| Database support | Configures SQLite connections and applies schema migrations in the defined sequence. |
| Filesystem support | Provides shared file operations used by module-specific storage adapters. |
| Model clients | Communicate with configured model providers and translate their responses and errors into the common client contract. |
| Document readers | Extract the table of contents and reading material, preserve available locations, and report extraction gaps. |
| Search providers | Retrieve material and source information for the query supplied by an application adapter. |
| Document generators | Produce files from selected content, presentation settings, and output format. |

Shared technical components support the application contracts implemented by
module adapters. Application services determine academic decisions, operation
order, user confirmations, and conditions for availability.

### 1.3 Contract organization

Each module's `contracts.py` declares the capabilities required by its
consumers. Separate contracts represent distinct needs, such as academic
evaluation and persistence.

Contracts specify the following aspects when applicable.

| Aspect | Information to define |
| --- | --- |
| Purpose | The application capability and its responsible participants. |
| Input | Target project, selected records, supplied content, scope, and request identity. |
| Preconditions | Evidence and user decisions needed before proceeding. |
| Result | Verified success, rejection, required clarification, or pending work. |
| Effects | Records, files, and relationships affected by the operation. |
| Failure | What can be confirmed and what remains uncertain or incomplete. |
| Retry | How the same request is recognized and its saved effects recovered. |
| Consistency | Effects that require joint confirmation and their coordination scope. |

Contracts use application concepts. Adapters translate provider responses,
database rows, files, and technical errors into the agreed forms.

Implementations must preserve the meaning of the contract they satisfy.
Shared scenarios check substitutability, while integration checks examine
the guarantees of each technical implementation.

A persistence operation that spans several repositories requires an explicit
coordination contract. Its transaction scope and confirmation evidence are
defined before implementing the affected writes.

## 2. Logical information model

### 2.1 Project work and sources

The [logical ER model for project work and sources](diagrams/entity-relationship/project-work-and-sources.md)
defines the attributes, relationships, and cardinalities for projects,
conversations, sources, activities, and saved results.

| Record | Meaning and relationships | Responsible module |
| --- | --- | --- |
| `Project` | A workspace with a verified academic purpose. It contains conversations, incorporated sources, activities, and working documents. Its last saved activity reference provides an entry point to recent work. | `projects` |
| `Conversation` | A dialogue within one project with its own ordered history. It identifies the origin of activities and results. | `conversations` |
| `SourceDocument` | A file admitted and saved in the project. Its file reference resolves within that project's workspace. | `source_documents` |
| `Activity` | Resumable academic work. A reading preserves its source, original scope, and progress. A comparison preserves selected analyses, saved progress, and any recorded open question. | `activities` |
| `WorkResult` | A saved result with its originating conversation and any producing activity. It records content and applicable limitations. | `work_results` |

The related records refine progress and provenance.

| Record | Meaning | Responsible module |
| --- | --- | --- |
| `ActivityStep` | Ordered reading part and its progress, with a reference to a saved result when applicable. | `activities` |
| `ActivityInput` | Saved analysis selected as an input to a comparison. | `activities` |
| `WorkResultSource` | Association between a result and a supporting source document. | `work_results` |
| `SourceLocation` | Available chapter, section, or page locations within a result–source association. | `work_results` |
| `WorkResultDependency` | Saved analysis actually used to produce another result. | `work_results` |

The following rules preserve project integrity.

- A result belongs to the project of its originating conversation.
- Its producing activity, input results, and source documents resolve within
  that project.
- A reading activity concerns one incorporated source document.
- A reading result concerns one incorporated source document.
- A result referenced by a reading step comes from that step's activity.
- A source location belongs to the result–document association it describes.
- An earlier comparison result retains the dependencies actually used to
  produce it when later activity inputs change.
- The project's last saved activity reference resolves within that project.

### 2.2 Working documents and versions

The [logical ER model for working documents and versions](diagrams/entity-relationship/working-documents-and-versions.md)
uses the same project identity as the project work and sources model.

The `working_documents` module administers the following records.

| Record | Meaning and relationships |
| --- | --- |
| `WorkingDocument` | A document within one project with current ordered content and presentation settings. |
| `VersionRequest` | An explicit request to save a version. It identifies the request on retry and links to its snapshot after capture. |
| `DocumentSnapshot` | The content and presentation settings retained for a selected document state. |
| `SavedVersion` | An available version associated with one snapshot. |

A version request can wait for a preceding edit. After the edit is saved,
the resulting state is retained before attempting to save the version.

A request and its snapshot refer to the same working document. Each snapshot
can support at most one saved version. A saved version refers directly to its
snapshot, allowing retrieval after import independently of the original
request record.

Later edits preserve the capture associated with an earlier request.

### 2.3 Pending operations and recovery

An activity preserves progress in academic work. Operation recovery preserves
the identity, effects, and pending work of a particular request.

An operation that supports retry retains its request identity, target when
known, continuation data, and references to effects that can be verified.
A project creation request can remain pending before a project exists.

On retry, the responsible service checks the effects of the same request.
It returns an already verified result or completes the remaining work using
the retained evidence.

When the outcome is uncertain, the service reports what can be verified and
what remains pending. When a request has several outcomes, each is preserved
and reported separately.

The interface presents an outcome as available after the required records,
files, and relationships have been verified.

`VersionRequest` provides the specific identity and retained capture required
to recover version saving. Other recovery representations are defined with
their operation contracts.

#### Open recovery decisions

| Area | Decision to resolve |
| --- | --- |
| Recovery records | Define whether operations share a common record or use operation-specific representations. Specify persistence across restart and release of temporary information. |
| Project creation and incorporation, UC-01–UC-02 | Identify a request before a project exists, associate staged records and files, and define evidence for file reuse or reattachment. |
| Clarification | Define how additional context updates a pending request and when changed input requires a new evaluation. |
| Editing and versioning, UC-08–UC-09 | Verify an edit after a lost confirmation and later changes. Preserve the association between a version request, its capture, and any completed version. |
| Delivery and export, UC-10–UC-11 | Decide whether retry retrieves a generated file or regenerates it from the original selected state. Retain access to that state. |
| Import, UC-12 | Associate the request with its destination copy and distinguish partial restoration from a verified import. |
| Transfer of unfinished operations, R8 | Decide which pending operations, if any, can resume in another installation and what recovery data must travel with them. |

## 3. Create a project and incorporate a document

### 3.1 Project creation

The `projects` service coordinates UC-01 under R1 and R2.

It receives the proposed academic purpose and any optional initial attachment.
The purpose evaluator returns an academic decision, a rejection, or a request
for clarification, with supporting explanation.

| Purpose outcome | Application response |
| --- | --- |
| Academic | Continue toward the project state requested by the user. |
| Outside scope | Explain the rejection and close the attempt. |
| Requires clarification | Ask for the missing information and retain the pending request. |
| Evaluation interrupted | Preserve recoverable progress and report that verification remains pending. |

When the user submits no attachment or explicitly chooses to continue without
one, a verified academic purpose is sufficient to create the project.

When the user proceeds with an attachment, creation also requires successful
incorporation through the `source_documents` capability.

For creation without an attachment, the persistence contract confirms the
project and the completed creation outcome jointly. The attachment path
requires a defined coordination mechanism for its staged records and files.

The service confirms availability after verifying the requested project state.

### 3.2 Relevance evaluation

The `source_documents` service coordinates UC-02 and the admission portion
of UC-01.

Submissions contain one PDF or Word document at a time. A later submission
takes place within a conversation belonging to an existing project.

| Aspect | Contract |
| --- | --- |
| Input | Project purpose, proposed document, and any supplied clarification. |
| Evidence | Obtain the table of contents when available. If absent or too general, retrieve information about the submitted work through search. |
| Relevant | Return the finding and supporting evidence so incorporation can proceed. |
| Unrelated | Return the reason for rejection and keep the file outside the incorporated sources. |
| Pending | Identify missing evidence or context and preserve the assessment for continuation. |

For an initial attachment that is rejected or remains pending, the user can
provide context, replace the attachment, or explicitly continue without it.

The service coordinates evidence gathering and evaluation. The evaluator
interprets the evidence supplied to it. Relevance search follows R2.

### 3.3 Incorporation and confirmation

The service registers the incorporation request before saving its file.
The storage operations receive the target project, file, and request identity.

Incorporation is confirmed after the file is available and its project
association is recorded.

| Verified state on retry | Required behavior |
| --- | --- |
| File and association are available. | Return the existing incorporation result. |
| Valid file is available and association is pending. | Complete the association for the request. |
| File is missing or incomplete. | Report pending work and request the attachment again when necessary. |
| Outcome remains uncertain. | Report the verified effects and the unresolved work. |

After successful incorporation, the application confirms saving and offers
reading analysis. A subsequent user instruction starts UC-03.

Creation and incorporation follow the
[common recovery contract](#23-pending-operations-and-recovery).

## 4. Work through a reading and recover saved work

### 4.1 Reading analysis

The `activities` service coordinates UC-03 under R3 and R4.

Reading begins on a subsequent user instruction after admission and successful
saving, including when the original attachment request included analysis.

The service resolves the source and requested scope. A request for new analysis
of several documents is rejected before extraction. The user can submit a new
request for the chosen document.

The scope can cover the whole document, selected chapters, or selected pages.
Extraction follows chapters when identifiable and sections or page ranges
otherwise.

A large chapter can be processed in smaller sections whose results are
integrated into the chapter result. Page ranges crossing chapters preserve
the available locations within each chapter.

| Capability | Contract outcome |
| --- | --- |
| Source access | Resolve an incorporated source within the active project. |
| Document reading | Return extracted material, available locations, and extraction gaps. |
| Reading analysis | Explain the supplied material and identify supporting locations and limitations. |
| Reasoning support | When the user proposes an interpretation, identify source support and ask a concrete question that helps substantiate the reasoning. |
| Result persistence | Save completed results with source, coverage, originating conversation, and producing activity. |
| Progress persistence | Record the ordered steps and the work still pending. |

Result and progress persistence must leave a recoverable association between
the saved work and its activity step. Detailed design defines the confirmation
scope and recovery behavior.

Continuation starts with the first pending part and uses already saved results.
Whole-document analysis integrates chapter results and identifies coverage gaps.

### 4.2 Saved work and comparisons

UC-04 retrieves relevant work from the active project and resumes selected
activities under R4.

The responsible services recover results with their originating conversations,
sources, and available passage locations.

A comparison can resume with its selected analyses, saved progress, and
recorded open question. A saved comparison result records the analyses actually
used to produce it.

When verification requires a source passage, the application retrieves that
passage from the corresponding source document.

If a required analysis is incomplete, the service identifies the gap and offers
to work through that document separately. Existing comparison progress remains
available.

When several results or activities match an ambiguous request, the application
asks which one the user wants to continue.

## 5. Investigate a gap or inconsistency

The `research` service coordinates UC-05 under R5.

The model-supported analysis identifies the issue and relates it to the
passages or claims under discussion. The service presents the research question
and obtains authorization before external search.

The search capability returns consulted material and sources. Findings analysis
explains their contribution and identifies unresolved questions.

| Decision point | Required behavior |
| --- | --- |
| Search authorization | Agree on the question and obtain the user's decision before searching. |
| Review of findings | Present consulted sources, contributions, and remaining uncertainty. |
| Adoption | Present the proposed contribution and bibliographic reference and obtain the user's decision to incorporate both. |
| Destination | Clarify which work should receive the approved contribution when necessary. |

An approved contribution is applied through the application operations
responsible for its destination. The contribution and bibliographic reference
have separately reportable outcomes.

When adoption is declined, the findings and references remain available in
the conversation. If search is interrupted or inconclusive, the assistant
reports what it consulted and what remains pending.

The adapter `research/adapters/search/external.py` translates the application
query and provider response. Source-admission search follows R2 through its
own application contract.

## 6. Draft, edit, version, and deliver a document

The `working_documents` service coordinates UC-07–UC-10 and document-related
operations under R6 and R7. UC-06 provides proposed text in the conversation.

| Operation | Input and outcome |
| --- | --- |
| Draft in conversation | Prepare proposed text for the current request and present it in the conversation. |
| Create a working document | Save the requested content, ordered sections, and applicable presentation settings in the project. |
| Apply an edit | Resolve the document and scope, clarify ambiguity, and save the requested change while preserving content outside that scope. |
| Save a version | Capture the selected content and presentation for an explicit request and preserve a retrievable version of that capture. |
| Apply presentation settings | Use the latest valid APA edition by default. Apply supplied instructions and ask how to handle aspects they leave open. |
| Deliver a copy | Generate a file from the current document or selected saved version using the resolved presentation and requested format. |

When a request includes an edit and a version, the edit is saved before
capturing its resulting state.

Before attempting version saving, the service retains the `DocumentSnapshot`
and its association with the `VersionRequest`.

If saving the version fails, the working document retains the saved edit.
Retry verifies whether the version already exists and completes pending work
from the original snapshot.

A new version request captures the state selected for that request.

Generation receives the selected content and presentation settings. DOCX is
the default. DOC is an available fallback after DOCX generation failure, with
the format disclosed. An explicit PDF request uses PDF.

Copy-specific presentation instructions apply to the generated file.
A request to save a presentation change in the working document follows
the editing operation.

On delivery failure, the application reports the outcome and keeps the
selected document state available according to the recovery contract.

## 7. Export and import a project

The `project_transfer` service coordinates UC-11 and UC-12 under R8.

### 7.1 Export

The service selects a consistent saved point and collects the corresponding
records and files through the capabilities of participating modules.

The package includes the following information.

- Academic purpose and incorporated source files.
- Conversations and their histories.
- Saved results, provenance, sources, locations, and dependencies.
- Activities, reading steps, comparison inputs, and saved progress.
- The project's last saved activity reference.
- Working documents and saved versions with their snapshots.

Package generation writes the collected state to one importable file.
Verification checks expected contents and internal references before delivery.

If records and files cannot be verified as belonging to the same saved point,
the export remains incomplete.

### 7.2 Import

The service checks compatibility, expected files, and references before making
a restored project available.

Package handling provides the technical reading and validation capabilities.
The service coordinates restoration, copy identity, reference reconstruction,
and availability.

The restored project preserves links between activities and results, results
and sources, and saved versions and snapshots.

If the project already exists, the imported copy receives an independent
identity and the next available name, such as `research_copia` or
`research_copia_2`.

An incomplete or incompatible import reports its verified state and preserves
existing destination projects.

Retry of the same request checks for a verified restored result before
completing pending work. A new import request follows the independent copy rule.

The imported project uses the destination installation's configuration.

## 8. Verification scenarios

| Scenario | Expected result |
| --- | --- |
| Academic purpose with a rejected initial attachment. | The user can replace the attachment or explicitly continue without one. |
| Purpose requires clarification. | The creation request remains recoverable and continues with the supplied context. |
| Creation completes before confirmation is delivered. | Retry retrieves the existing project for that request. |
| Incorporation stops between saving the file and recording its association. | Retry completes one incorporation and then makes reading available. |
| New reading analysis requests two documents. | The request is rejected before extraction. |
| Whole-document analysis stops after two completed chapters. | Continuation starts at the first pending part and uses the saved results. |
| Comparison is requested from another project conversation. | Relevant work is recovered with its progress, origins, and source references. |
| Research finds a potentially useful source. | The application obtains the adoption decision before updating the work and bibliography. |
| Contribution is saved before its reference fails to save. | The contribution is preserved and the reference is reported as pending. |
| Version saving after edit 5 fails and edit 6 is later saved. | Retry uses the capture retained after edit 5. A new request can capture edit 6. |
| An older APA version is delivered after a template change. | Generation uses the selected version's captured content and presentation. |
| A project is imported where it already exists. | Both projects open independently with references resolved inside each project. |
| An imported comparison is resumed from another conversation. | Its open question, selected analyses, and source references remain available within the imported copy. |
| Restoration completes before confirmation is delivered. | Retry confirms the restored project for the same request. |

Unit checks exercise model invariants and service decisions.
Contract checks examine expected behavior across implementations.
Integration checks examine actual storage, provider translation, and recovery.

End-to-end evidence remains necessary for transfer between compatible
installations, storage recovery, DOC fallback, and Word template fidelity.

The [traceability matrix](../requirements/traceability.md) connects these
contracts and scenarios to requirements, use cases, and recorded evidence.