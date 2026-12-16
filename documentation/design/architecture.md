# Study and Research AI Assistant

## Architecture

The assistant is a modular application that runs on the user's computer. Each installation maintains its own workspace. The architecture supports academic study and research across multiple conversations, preserves saved work after a restart, and allows the user to transfer a project to another compatible installation.

The document follows the [product purpose and scope](../product/purpose-and-scope.md) and the [functional specification](../requirements/functional-specification.md). Requirement identifiers below refer to that specification.

## 1. Application organization

The user installs and opens one application. Its interface, workflow coordination, and workspace management are parts of that installation. The application uses configured model and search services when a task needs them. A separate application service was considered. It would let the interface and the service operate independently, with additional setup and a communication boundary to manage. A modular local application fits the personal-use workflow and keeps project operations available through one interface. This decision applies across R1–R8.

| Area | Responsibility |
| --- | --- |
| Interface | Lets the user work with projects and conversations, give confirmations, and import or export a project. Shows the actual outcome of each request. |
| Workflow coordination | Applies project rules, checks prerequisites, handles user decisions, and determines when a requested operation can proceed. |
| Workspace storage | Preserves project records, conversation histories, document files, saved work, and document versions. |
| Model integration | Provides the model configured for the installation with the material needed for the current task and returns its interpretation or drafted content. |
| Search integration | Retrieves external material for relevance evaluation and authorized research. |

### 1.1 Architectural pattern — Ports and Adapters

**Status.** Proposed for adoption. This decision covers internal dependencies
in the local modular application.

The application core owns academic rules and coordinates use cases. Its inbound
ports express the operations initiated through the interface. Its outbound
ports express the capabilities needed by those operations. Technology-specific
adapters translate requests and results at these boundaries. The core depends
on application contracts, and adapters depend on those contracts to use or
implement them. Contracts express project concepts and operation outcomes,
including interruption and pending work where applicable.

| Participant | Responsibility in the assistant |
| --- | --- |
| Inbound adapter | The user interface translates requests, attachments, and confirmations into application operations and displays their outcomes. |
| Application core | The workflow coordinator and academic rules enforce project scope, operation order, user decisions, and conditions for confirming saved effects. |
| Outbound adapters | Workspace storage, document extraction, model access, Internet search, and document generation provide capabilities through application contracts. The workspace storage boundary covers records and their associated files. |
| Project transfer | The application controls selection, import validation, copy identity, and availability. Package handling and storage operations provide the technical capabilities used by those workflows. |

A local modular design with direct calls from the coordinator to concrete
integrations was also considered. Both options can run in one installation and
implement R1–R8. Direct calls have less mapping overhead at first. They also
make provider responses, format-specific errors, and storage details more
likely to influence workflow logic. Ports and Adapters places those translations
at boundaries where the technologies or failure modes vary. It also lets a
verification driver exercise a workflow with controlled integration outcomes.
The cost is defining and maintaining contracts and checking that adapters
preserve their semantics. Internal collaborators can use direct calls. Define
a port when an application operation needs a contract with a capability
outside the core.

LangGraph is a candidate for implementing workflow coordination and execution
recovery. The application remains responsible for the rules and confirmations
that govern transitions and persistent actions. The workspace remains the
authoritative record of saved academic work. An execution checkpoint can help
resume an operation in one installation. Project transfer carries saved work
and its relationships as specified in R8. The portability of pending executions
remains an open recovery decision.

| Design scenario | Expected result and evidence to obtain |
| --- | --- |
| Change or interrupt the model provider during reading (R3–R4). | The coordinator uses the same application contract, preserves completed chapters, and identifies the first pending part. Review the dependency boundary and exercise the provider contract with controlled outcomes. |
| Model output proposes an action awaiting a user decision (R3, R5). | The coordinator awaits the follow-up instruction for reading, the authorization for R5 search, or the later decision to adopt a finding, as applicable. Walk through those transitions and the separate relevance-search trigger in R2. |
| Network search is unavailable during research (R4–R5). | Saved results remain accessible through the workspace and the research outcome identifies what is pending. Exercise the workflow with an unavailable search adapter. |
| An edit is saved, its version save fails, and another edit follows (R6–R7). | Retrying the original version request uses its captured state. Delivery uses the version selected by the user. Review the storage and delivery contracts and verify across a restart. |
| Transfer a saved project between compatible installations (R8). | The imported copy restores saved activity, provenance, and document versions through workspace records and files. Verify the round trip independently of local execution checkpoints. |

The scenarios describe expected behavior. Runtime verification is pending.
Revisit the affected boundaries during detailed design if a required workflow
forces a provider, format, or orchestration detail into project rules, or if
recovery evidence exposes a gap in the storage and coordination contracts.
See [components and interfaces](components-and-interfaces.md) for responsibilities
and open recovery decisions and [requirements traceability](../requirements/traceability.md)
for planned checks.

The pattern is described in [Alistair Cockburn's Hexagonal Architecture (2005)](https://alistair.cockburn.us/hexagonal-architecture).

## 2. Project work, conversations, and workflow state

The application's local workspace is the authoritative record of saved work. Project records contain the academic purpose, references to incorporated files, saved reading analyses, other advances, document versions, and the information needed to continue from the saved point. Each conversation retains its own history and links to the work carried out there. When the user asks to recover work from another conversation, the application selects the relevant material from the active project and preserves its provenance. This supports R3, R4, and R8.

Workflow state tracks the progress of an operation and any decision the application is waiting for. Successful effects are recorded in the workspace. A project transfer carries the saved work and its relationships. Resuming the internal execution of a workflow midway through an operation would require a separate portability decision.

SQLite and managed local files are candidates for workspace storage. A workflow checkpointer is a candidate for local execution recovery. The architecture keeps the application's record of saved work independent of the mechanism used to resume a workflow.

## 3. Application control and model judgment

The application controls workflow transitions and actions with lasting effects. The model interprets material, explains readings, helps the user reason about them, and proposes text. An alternative was to allow the model to select workflow actions more freely. Explicit application control was selected to enforce the ordering and confirmations defined in R1–R3, R5, and R6.

- **Project creation and document admission.** The application enforces the academic-purpose check and handles rejected or pending initial attachments according to R1. The model helps assess relevance using the available evidence. The application determines whether the workflow can move to incorporation and confirms the result of saving.
- **Reading analysis.** Successful admission and saving are followed by an offer to work through the document. The application waits for a subsequent user instruction before starting the analysis, even when the original attachment request included it.
- **External research.** The application obtains the user's decision before searching to address an inconsistency or a gap in the work. It obtains a later decision before incorporating the finding and adding its source to the bibliography.
- **Document editing.** The model can draft the requested change. The application applies it to the selected document and records the outcome of the edit and of any requested versioned copy.

## 4. Local operation and external integrations

Model access and Internet search are independent integrations. Each installation supplies its own configuration. The model may run locally or be accessed remotely, depending on that configuration. The application prepares task-specific input for the model and provides Internet search with a query suited to the question. The search used to supplement a relevance evaluation follows R2. Research carried out while developing the work follows the authorization in R5.

The user can open saved projects and consult or export their saved work locally. If an integration is unavailable, the application reports which task remains incomplete and preserves the work already saved. An imported project uses the destination installation's configuration when the user resumes work that requires an integration. This supports R2–R5 and R8.

## 5. Consistency of records and files

The application prepares and verifies the files and records involved in an operation before showing its result as available. On recovery or retry, it checks what was saved and uses that information to complete the outstanding work without duplicating a successful result. For a request with multiple outcomes, such as editing a working document and saving a versioned copy, each successful outcome is preserved and reported separately. This supports R2, R6, R8, and the shared failure criterion.

A project export must capture the records and files from the same saved point. The import verifies them before making the project available. When the destination already contains the project, it keeps the existing project and adds the import as an independent copy. An incomplete or incompatible import preserves the projects already present.

## 6. Working documents and delivery formats

The project keeps the content, sections, and presentation settings of each working document. Edits update that representation. A version saved on request captures the corresponding content and presentation settings. The application produces a copy from the current document or the saved version selected by the user.

Directly editing a DOCX file as the working document was considered. The project representation was selected so that editing, versioning, and delivery can use the same recorded document state while supporting the output formats in R7. A version saved with APA can therefore be delivered with its saved presentation after the current document has adopted a different template. This supports R6 and R7.

## 7. Architecture evaluation

The following scenarios define the evidence needed to evaluate the design.

| Scenario | Expected outcome |
| --- | --- |
| The user submits a PDF and requests reading analysis in the same message. | The application completes admission and saving, then offers the analysis and waits for the user's next instruction. |
| A failure occurs after a document file is saved and before its project association is registered. | The reading remains unavailable as an incorporated document. A retry checks the saved file and completes a single incorporation. |
| Internet search becomes unavailable during authorized research. | The user can still open local documents and consult saved advances. The application identifies the research that remains incomplete. |
| The user imports a project into another compatible installation where it already exists. | Both projects remain accessible. The imported copy opens its source files and lets the user resume the saved activity with its conversation history and provenance intact. |
| A user exports an older version saved with APA after applying a different template to the current document. | Each export uses the content and presentation settings of the selected state. |

The first detailed-design decisions are how the application coordinates writes across records and files, how it reconstructs the saved point after an import, and how it represents document content and presentation. A document generation prototype should verify DOC fallback and fidelity when applying Word templates. The recovery and transfer scenarios require end-to-end evidence from independent compatible installations.
