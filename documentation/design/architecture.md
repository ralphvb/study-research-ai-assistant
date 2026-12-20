# Study and Research AI Assistant

## Architecture

The assistant is a modular application that runs on the user's computer.
Each installation maintains its own workspace.

The architecture supports academic study and research across conversations,
preserves saved work after restart, and allows manual transfer of a saved
project to another compatible installation.

Architecture version 1.0 is accepted as the structural reference for the
manual refactor. It consolidates the modular design, technical boundaries,
source-code conventions, and agreed user interface organization.

Concrete recovery representations, transaction mechanisms, deletion policies,
and selected interaction details carry forward into implementation design.

This document follows the [product purpose and scope](../product/purpose-and-scope.md)
and [functional specification](../requirements/functional-specification.md).
Requirement identifiers refer to R1–R10.

The [user interface](user-interface.md) describes the agreed screens,
navigation, document actions, and general provider controls.

## 1. Application organization

The assistant is organized as a local modular application, or modular
monolith. Its interface, application services, and workspace management
operate within one installation.

Functional modules administer related concepts and expose application
operations. SQLite and managed local files provide the shared workspace.

A separate application service was considered. It would allow the interface
and service to operate independently, with additional setup and a communication
boundary to manage.

The local modular organization fits the personal-use workflow and provides
one installation through which the user manages academic work.

### 1.1 Architectural pattern — Ports and Adapters

Ports and Adapters organizes the boundaries between the application core
and technical integrations.

The core owns academic rules and coordinates application operations.
Its inbound ports are the operations exposed through application services.
Its outbound ports express the capabilities those operations require.

Adapters translate requests, results, and errors between application
contracts and concrete technologies.

Contracts use application concepts and describe outcomes, including pending
work and interruption where applicable.

| Participant | Responsibility |
| --- | --- |
| User interface | Translate requests, attachments, selections, and decisions into application operations and present their outcomes. |
| Application services | Apply rules, check prerequisites, coordinate collaborators, and determine when an operation can proceed or be confirmed. |
| Domain models | Represent project concepts and protect their applicable invariants. |
| Outbound contracts | Describe the capabilities required by consumers, including inputs, outcomes, and relevant guarantees. |
| Technical adapters | Implement capabilities using storage, model providers, document readers, search, and generation. |
| Dependency composition | Construct services and connect their selected implementations. |

Direct calls from services to concrete integrations were considered.
Ports and Adapters was selected to make translation boundaries explicit
and support controlled substitution during verification.

The approach requires maintaining contracts and verifying that implementations
preserve their semantics. Internal collaborators can use direct calls where
they respect the established responsibilities and dependencies.

The pattern is described in
[Alistair Cockburn's Hexagonal Architecture](https://alistair.cockburn.us/hexagonal-architecture).

### 1.2 Functional modules

Modules group concepts and operations according to functional responsibility,
cohesion, lifecycle, consistency, and collaboration.

An entity can have its own model file within the module responsible for
its rules and operations.

| Module | Responsibility | Principal concepts | Requirements |
| --- | --- | --- | --- |
| `projects` | Verify the academic purpose, create a project, and recover its creation outcome. | Project and creation request state. | R1, with R2 for an initial attachment. |
| `source_documents` | Evaluate relevance, incorporate sources, provide source access, and perform source deletion under its defined policy. | SourceDocument and recoverable source-operation state. | R2, R9. |
| `conversations` | Preserve conversations and their ordered histories within a project. | Conversation and its history. | R3–R6, R9. |
| `activities` | Coordinate reading and comparisons and preserve their resumable progress. | Activity, ActivityStep, and ActivityInput. | R3–R4. |
| `work_results` | Preserve results with their origins, sources, locations, and dependencies. | WorkResult, WorkResultSource, SourceLocation, and WorkResultDependency. | R3–R4. |
| `working_documents` | Create, edit, version, view, deliver, and delete working documents under the applicable contracts. | WorkingDocument, VersionRequest, DocumentSnapshot, and SavedVersion. | R6–R7, R9. |
| `research` | Coordinate the question, search authorization, findings, and adoption decision. | Research question, consulted findings, and user decisions. | R5. |
| `project_transfer` | Export and restore a coherent saved project, including independent copies and recovery. | Transfer package and recoverable transfer state. | R8. |

Participating modules also provide the capabilities required to transfer
their saved records and relationships under R8.

General provider selection and diagnostics are application-level capabilities
used across modules under R10. Dependency composition supplies the UI with
the operations required to perform them.

The logical information model is defined in
[components and interfaces](components-and-interfaces.md#2-logical-information-model).

### 1.3 Coordination and dependency rules

The service responsible for an operation coordinates its collaborators.

| Operation | Coordinating responsibility |
| --- | --- |
| Create a project with an optional initial source. | `projects`, collaborating with source admission. |
| Incorporate a source into an existing project. | `source_documents`. |
| Work through a reading or resume a comparison. | `activities`, collaborating with sources and saved results. |
| Investigate a gap and apply an approved contribution. | `research`, collaborating with the selected destination. |
| Edit, version, generate, or delete a working document. | `working_documents`. |
| Retrieve or delete an incorporated source. | `source_documents`. |
| Export or import a project. | `project_transfer`. |
| Select or test a model provider. | Application-level provider operations supplied through dependency composition. |

The implementation follows these dependency rules.

- Domain models express their concepts and applicable invariants.
- Application services use models and application-level contracts.
- Contracts express consumer needs through application data and outcomes.
- Adapters implement contracts and translate technical representations.
- Cross-module collaboration uses public operations or explicit capability
  contracts.
- The UI invokes application operations and presents their results.
- Dependency composition constructs and connects concrete collaborators.

Review cross-module dependencies for cycles and conflicting ownership.

An operation involving several modules defines which effects are confirmed
together and how partial outcomes are recovered.

### 1.4 SOLID principles

SOLID provides review criteria for the implementation.

| Principle | Application |
| --- | --- |
| Single Responsibility | Group behavior that changes for related reasons and keep model rules, application coordination, technical translation, and presentation identifiable. |
| Open–Closed | Define extension points for required variations, including model providers and document generation. |
| Liskov Substitution | Require implementations to preserve the behavior promised by their contracts, including errors and confirmation semantics. |
| Interface Segregation | Define contracts around the capabilities their consumers use. |
| Dependency Inversion | Make services depend on application abstractions and connect technical implementations through those abstractions. |

Contract compatibility includes behavior as well as signatures.
An implementation reporting successful saving must satisfy the evidence
required by that operation.

These principles are examined through dependency review, substitution
scenarios, and integration checks.

The principles are discussed in
[Robert C. Martin's SOLID overview](https://blog.cleancoder.com/uncle-bob/2020/10/18/Solid-Relevance.html).

### 1.5 Design patterns and dependency composition

| Pattern or technique | Selected use |
| --- | --- |
| Factory function | Construct the selected model client using its provider-specific configuration. |
| Dependency injection | Supply services with evaluators, repositories, and other collaborators. |
| Adapter | Translate technical interfaces into application contracts. |
| Repository | Expose module-oriented persistence operations and implement them with SQLite. |

The model-client factory handles client selection and construction.
`dependencies.py` assembles the services and adapters needed by the application.

Factory Method and Abstract Factory remain candidates for construction
problems requiring their specific collaborations.

Singleton requires a defined uniqueness requirement and lifecycle scope.
Unit of Work remains a candidate where tracking and coordinating changes
across repositories provides a useful realization.

Atomicity, durability, and recovery depend on concrete mechanisms and
verification evidence.

Relevant references include
[Design Patterns](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780201633610),
[Dependency Injection](https://martinfowler.com/articles/injection.html),
[Repository](https://martinfowler.com/eaaCatalog/repository.html),
and [Unit of Work](https://martinfowler.com/eaaCatalog/unitOfWork.html).

### 1.6 Source-code organization

The target Python package is `sr_assistant`.

| Location | Responsibility |
| --- | --- |
| `modules/` | Functional models, services, contracts, and adapters. |
| `storage/` | Shared database connections, migration mechanisms, and filesystem operations. |
| `providers/` | Technical capabilities for models, reading, search, and generation. |
| `ui/` | Sidebar navigation, provider controls, conversation, and project-document interaction. |
| `dependencies.py` | Construction and connection of services and collaborators. |
| `settings.py` | Installation-level configuration. |
| `tests/` at the repository root | Unit and integration verification. |

Model filenames identify their concepts.
Services reside in `services.py`, and capability contracts in `contracts.py`.

Adapters are grouped under `sqlite/`, `llm/`, `filesystem/`, `search/`,
or `generator/` according to their capability.

Each model provider has its own package with client and settings files.
The common client contract and factory reside under `providers/llm/`.

The complete structure is defined in
[source-code organization](source-code-organization.md).

## 2. Project work, conversations, and operation state

The local workspace is the authoritative record of saved academic work.
It preserves projects, conversations, sources, activities, results,
working documents, and versions.

Each conversation retains its own history. Results preserve their originating
conversation and source references.

Activities retain their own progress. The project's last saved activity
reference provides an entry point, while earlier activities remain available
for explicit continuation.

Operation recovery concerns a particular request, its verified effects,
and pending work. A creation request can exist before a project is created.

SQLite and managed local files are the selected persistence technologies.
Their schema and coordination mechanisms must satisfy the operation contracts.

Presentation state records selections, open controls, and the message being
prepared in its project and conversation context.

Saved academic progress and recoverable operation state are retrieved through
application persistence.

LangGraph remains a candidate for coordination and local execution recovery.
Services retain responsibility for rules, decisions, and persistent actions.

Project transfer carries saved work and its relationships under R8.
Portability of pending executions remains an open decision.

## 3. Application control and model judgment

The application controls transitions and lasting effects.
Models interpret material, explain readings, support reasoning, and propose
content.

The following decisions remain under application control.

- Verify the academic purpose before completing project creation.
- Evaluate relevance and verify saving before confirming incorporation.
- Offer reading after saving and wait for a subsequent user instruction.
- Stop a new multi-document reading request before extraction.
- Obtain authorization before research under R5.
- Obtain the later adoption decision before applying a contribution and
  adding its reference.
- Apply edits within the selected scope.
- Track a requested version separately from the edit.
- Resolve document actions within the selected project.
- Obtain deletion confirmation identifying the target and applicable effects.

The responsible service interprets model output through its contract and
determines whether the operation can proceed.

## 4. Local operation and providers

Model access, search, document reading, and generation are separate capabilities.

Each installation supplies its configuration. Initial model providers are
OpenAI and Ollama.

### 4.1 General provider selection

The sidebar options area provides a general provider selection for subsequent
model-assisted requests.

The selection applies to purpose evaluation, source evaluation, reading,
research analysis, and drafting.

Provider selection is available before project selection.

Changing the provider affects subsequent requests. Treatment of already
running and recoverable academic requests is defined by their contracts.

The request context must identify the provider associated with the attempt
and the information required for continuation.

### 4.2 Provider diagnostics

The model test action resides in the same sidebar section.

The diagnostic operation captures the selected provider, loads its
configuration, constructs its client, and submits a diagnostic request.

The UI presents pending, running, successful, or failed diagnostic states.
Results identify the tested provider and include its response, reported model,
latency, and token counts when available.

A provider change returns the displayed test state to pending for the new
selection. A diagnostic already in progress retains its original provider
identity.

The diagnostic establishes evidence about its observed request and
configuration. Academic operations apply their own validation and report
their own outcomes.

### 4.3 Integration availability

Application adapters prepare task-specific input and translate technical
responses into application outcomes.

Relevance search follows R2. Research search and adoption follow R5.

Saved work remains accessible locally when an external integration is
unavailable. The application identifies the affected operation and preserves
its saved progress.

An imported project uses the destination installation's configuration.

## 5. Consistency of records and files

Operations verify required records, files, and relationships before presenting
their results as available.

Retry checks the effects of the same request. It retrieves a verified outcome
or completes pending work from retained evidence.

Uncertain outcomes are reported with the evidence available.
Requests with several effects report their outcomes separately.

### 5.1 Creation and incorporation

For creation without an attachment, the project and its completed creation
outcome require joint confirmation.

Creation with an initial source also verifies incorporation of the requested
file and its association.

A database transaction coordinates writes within its scope.
Coordination with filesystem effects requires explicit verification
and recovery.

### 5.2 Document deletion

Source deletion is administered by `source_documents`.
Working-document deletion is administered by `working_documents`.

The application resolves the target, determines the applicable effects,
and obtains confirmation before executing the operation.

The policy must define treatment of related results, activities, snapshots,
versions, and provenance.

Deletion reports verified removal and any pending cleanup separately.
The UI updates its list and selection according to the verified outcome.

Concrete policies must remain coherent with R4, R6, and R8.

### 5.3 Project transfer

Export captures records and files from one consistent saved point.
Import verifies compatibility, expected contents, and references.

An existing destination project remains available while an imported copy
receives an independent identity and the next available copy name.

Retry of the same import request first checks for its existing restored result.

## 6. Working documents and delivery formats

A working document preserves ordered content and presentation.
Edits update the requested scope.

A version request retains its captured state. When an edit precedes the
requested version, capture occurs after saving that edit.

Retry uses the original capture after later edits. A new request captures
the state selected for that request.

Document generation receives the current document or selected version's
snapshot, with the resolved presentation and output format.

DOCX is the default. DOC is an available fallback after DOCX generation
failure. An explicit PDF request uses PDF.

Presentation follows R7, including APA defaults and user decisions about
aspects left open by supplied instructions.

Downloading a source retrieves its stored file.
Downloading a working document invokes generation from its selected state.

## 7. User interface organization

The UI has a project sidebar and a main conversation or document area.

| Area | Responsibility |
| --- | --- |
| Projects | List and select projects and provide access to creation. |
| Options navigation | Present Conversation and the context-dependent Documents option. |
| Provider controls | Select and test the general model provider. |
| Conversation | Present history, collect requests and attachments, and obtain decisions. |
| Project files | List sources and working documents and expose their actions and detail. |

Documents is hidden while no project is selected.

Selecting a project determines the records displayed in the main area.
Changing projects refreshes the content and clears the previous document
selection and open document actions.

Switching between conversation and documents preserves the selected
conversation and its message in preparation.

Selecting a document reveals View, Download, and Delete.
View opens its available content in the main area and provides a return action.

The shared menu component presents the controls. Application services resolve
the target and determine the operation's effects.

The [UI specification](user-interface.md) defines the detailed interaction
and remaining decisions.

## 8. Architecture evaluation

Verification combines responsibility and dependency reviews, unit tests,
integration tests, and normal application entry points.

Pytest is the selected test framework.

| Scenario | Expected result and evidence |
| --- | --- |
| Add an alternative model client. | It satisfies the shared contract and is connected through construction and composition. Review impact on academic services. |
| Interrupt the model during reading. | Completed results remain available and continuation identifies the first pending part. |
| Submit a source and request reading together. | Incorporation completes and the application awaits a subsequent instruction before reading. |
| Request new analysis of several documents. | The request is stopped before extraction. |
| Interrupt incorporation after writing the file. | Retry verifies effects and completes one incorporation. |
| Research search becomes unavailable. | Saved work remains accessible and pending investigation is identified. |
| Review a useful research finding. | Search authorization and adoption approval precede their respective actions. |
| Fail version saving and then apply another edit. | Retry uses the original capture and the working document retains the later edit. |
| Deliver an older version after changing the current template. | Generation uses the selected content and presentation. |
| Transfer a project between installations. | Sources, histories, progress, provenance, and versions resolve within the restored project. |
| Import a project already present at the destination. | The independent copy has its own identity and references. |
| Open the application without selecting a project. | Provider controls are available and Documents is hidden. |
| Switch views and projects. | Conversation drafts retain their context and document selections follow the active project. |
| Open and download a source or working document. | The selected item's correct content or generated state is provided. |
| Cancel or confirm deletion. | Cancellation preserves the item and confirmed effects follow the deletion contract. |
| Change the selected provider after testing. | The new selection has a pending test state and subsequent requests use its capability. |
| Change provider while a diagnostic is running. | The returned result remains associated with its original provider. |
| Fail DOCX generation with DOC available. | A DOC copy is delivered and its format is identified. |

Controlled substitutes provide evidence within their tested scope.
Durability, file coordination, concurrent execution, template fidelity,
and restart recovery require corresponding integration evidence.

The [verification strategy](verification-strategy.md) defines the approach.
The [traceability matrix](../requirements/traceability.md) connects checks
to requirements, contracts, and recorded results.

## 9. Detailed design and continuity

Architecture version 1.0 establishes the organization and responsibilities
for implementing the assistant.

The following details carry forward.

| Area | Work to complete |
| --- | --- |
| Application contracts | Define concrete signatures, results, errors, retry semantics, and collaboration boundaries. |
| Models and persistence | Implement documented concepts and define their SQLite representation and operations. |
| Recovery | Specify request identities, retained evidence, clarification handling, staging, and retention. |
| Consistency | Define confirmation boundaries and coordination across repositories and files. |
| Deletion | Resolve effects on related academic work, versions, provenance, and physical files. |
| Provider changes | Define continuation of running and recoverable academic requests. |
| UI detail | Complete conversation selection, transfer-control placement, previews, and version controls. |
| Search and generation | Select implementations and verify required behavior and fidelity. |
| Resource lifecycle | Define scope and release of clients, connections, and shared resources. |
| Orchestration | Evaluate LangGraph against concrete coordination and recovery scenarios. |

Implementation proceeds manually in verifiable increments.
Each increment connects requirements to models, services, contracts,
adapters, and checks.

Executed evidence identifies the revision, setup, procedure, observed result,
and limitations.

Findings affecting responsibilities, boundaries, or guarantees trigger review
of this architecture and its related contracts.
