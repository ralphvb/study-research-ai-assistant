# Study and Research AI Assistant

## Architecture

The assistant is a modular application that runs on the user's computer.
Each installation maintains its own workspace. The architecture supports
academic study and research across multiple conversations, preserves saved
work after a restart, and allows the user to transfer a saved project to
another compatible installation.

The third analysis and design iteration is complete. The organization
described here is the accepted architectural draft for the manual refactor.
User interface refinement, detailed contracts, recovery mechanisms, and
runtime verification remain part of the subsequent work.

This document follows the [product purpose and scope](../product/purpose-and-scope.md)
and the [functional specification](../requirements/functional-specification.md).
Requirement identifiers refer to that specification.

## 1. Application organization

The user installs and opens one local application. Its interface, application
services, and workspace management operate within that installation.

The application is organized as a modular monolith. Functional modules
administer related concepts and expose application operations. SQLite and
managed local files provide the shared workspace.

A separate application service was considered. It would allow the interface
and service to operate independently, with additional setup and a communication
boundary to manage. A local modular application fits the personal-use workflow
and provides a single installation through which the user manages saved work.

This decision applies across R1–R8.

### 1.1 Architectural pattern — Ports and Adapters

Ports and Adapters is the selected organization for the boundaries between
the application core and its technical integrations.

The core owns academic rules and coordinates application operations. Its
inbound ports are the operations exposed through application services.
Its outbound ports express the capabilities those operations require.

Adapters translate requests, results, and errors between application contracts
and concrete technologies. Contracts use application concepts and describe
outcomes, including pending work and interruption where applicable.

| Participant | Responsibility |
| --- | --- |
| User interface | Translates requests, attachments, and decisions into application operations and presents their outcomes. |
| Application services | Apply project rules, check prerequisites, coordinate collaborators, and determine when an operation can proceed or be confirmed. |
| Domain models | Represent project concepts and protect their applicable invariants. |
| Outbound contracts | Describe the capabilities required by application services, including their inputs, outcomes, and relevant guarantees. |
| Technical adapters | Implement those capabilities using storage, model providers, readers, search, and document generation. |
| Dependency composition | Constructs services and connects them to the selected implementations. |

A local modular design with services calling concrete integrations directly
was also considered. Ports and Adapters was selected to make the translation
boundaries explicit and support controlled substitution during verification.

The approach requires maintaining contracts and checking that each adapter
preserves their meaning. Direct calls remain appropriate between internal
collaborators when they respect the established responsibilities and
dependency boundaries.

The pattern is described in [Alistair Cockburn's Hexagonal Architecture](https://alistair.cockburn.us/hexagonal-architecture).

### 1.2 Functional modules

Modules group concepts and operations according to their functional
responsibility. Their boundaries consider cohesion, lifecycle, consistency,
and collaboration.

An entity can have its own model file within a module. Related entities
belong together when their rules and operations require coordinated treatment.

| Module | Responsibility | Principal concepts | Requirements |
| --- | --- | --- | --- |
| `projects` | Verify the academic purpose, create a project, and recover a creation request. | Project and creation request state. | R1, with R2 for an initial attachment. |
| `source_documents` | Evaluate relevance, incorporate a source, and verify its file and project association. | SourceDocument and incorporation request state. | R2. |
| `conversations` | Preserve and retrieve conversations and their ordered histories. | Conversation and its history. | R3–R6, R8. |
| `activities` | Start and resume academic work using its requested scope, inputs, and saved progress. | Activity, ActivityStep, and ActivityInput. | R3–R4. |
| `work_results` | Preserve results with their originating conversation, sources, locations, and dependencies. | WorkResult, WorkResultSource, SourceLocation, and WorkResultDependency. | R3–R4, R8. |
| `working_documents` | Create, edit, version, and deliver project documents. | WorkingDocument, VersionRequest, DocumentSnapshot, and SavedVersion. | R6–R7. |
| `research` | Coordinate an investigation, its authorization, findings, and adoption decision. | Research question, consulted findings, and user decisions. | R5. |
| `project_transfer` | Export and restore a coherent saved project, including independent copies and operation recovery. | Transfer package and recoverable transfer state. | R8. |

The logical information model remains defined in
[components and interfaces](components-and-interfaces.md#2-logical-information-model).

### 1.3 Coordination and dependency rules

The service responsible for an application operation coordinates its
collaborators.

| Operation | Coordinating module |
| --- | --- |
| Create a project, including an optional initial source. | `projects`, collaborating with source admission. |
| Incorporate a source into an existing project. | `source_documents`. |
| Work through a reading or resume a comparison. | `activities`, collaborating with source documents and saved results. |
| Investigate a gap and apply an approved contribution. | `research`, collaborating with the selected destination. |
| Edit a document, capture a version, or deliver a copy. | `working_documents`. |
| Export or import a saved project. | `project_transfer`. |

The following rules govern source-code dependencies.

- Domain models depend on the concepts and rules needed to represent their
  responsibility.
- Application services use domain models and application-level contracts.
- Contracts express consumer needs using application data and outcomes.
- Adapters implement contracts and translate technical details at their
  boundaries.
- Cross-module collaboration uses public application operations or explicit
  capability contracts.
- The user interface invokes application operations and presents their results.
- Dependency composition knows the concrete implementations needed to assemble
  the application.

Cross-module dependencies must be reviewed for cycles and shared ownership.
A service can require a capability whose implementation delegates to another
module. Detailed design determines that collaboration and its consistency
requirements.

An operation involving several modules must define which effects are confirmed
together and how partial outcomes are recovered.

### 1.4 SOLID principles

SOLID provides review criteria for the implementation of the selected
architecture.

| Principle | Application in the assistant |
| --- | --- |
| Single Responsibility | Group behavior that changes for related reasons. Keep model invariants, application coordination, technical translation, and presentation responsibilities identifiable. |
| Open–Closed | Define extension points for the variations required by the application, such as model providers and document generation. |
| Liskov Substitution | Require implementations to preserve the behavior promised by their contracts, including results, errors, and confirmation semantics. |
| Interface Segregation | Define contracts around the capabilities their consumers actually need. |
| Dependency Inversion | Make application services depend on application abstractions and connect technical implementations through those abstractions. |

Contract compatibility includes behavior as well as method signatures.
An implementation that reports successful saving must satisfy the evidence
defined for that operation.

These principles guide decisions about responsibilities and dependencies.
Their realization is reviewed through code inspection, substitution scenarios,
and integration checks.

The principles are discussed in
[Robert C. Martin's SOLID overview](https://blog.cleancoder.com/uncle-bob/2020/10/18/Solid-Relevance.html).

### 1.5 Design patterns and dependency composition

The following patterns and techniques support the draft architecture.

| Pattern or technique | Selected use |
| --- | --- |
| Factory function | Construct the selected language-model client using its provider-specific configuration. |
| Dependency injection | Supply services with evaluators, repositories, and other required collaborators from the composition entry point. |
| Adapter | Translate provider APIs, storage operations, and document capabilities into application contracts. |
| Repository | Expose persistence operations relevant to each module and implement them using SQLite. |

The client factory is a function responsible for construction and selection.
The dependency composition entry point assembles the larger set of services
and adapters.

Factory Method and Abstract Factory remain options for a future construction
problem that requires their specific collaborations. Singleton requires a
defined uniqueness requirement and lifecycle scope before adoption.

Transaction coordination will be designed from the effects and recovery
requirements of each operation. Unit of Work remains a candidate when tracking
and coordinating changes across repositories provides a useful realization.

Pattern names do not establish atomicity, durability, or recovery guarantees.
Those properties require concrete mechanisms and evidence.

Relevant references include
[Design Patterns by Gamma, Helm, Johnson, and Vlissides](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780201633610),
[Dependency Injection](https://martinfowler.com/articles/injection.html),
[Repository](https://martinfowler.com/eaaCatalog/repository.html),
and [Unit of Work](https://martinfowler.com/eaaCatalog/unitOfWork.html).

### 1.6 Source-code organization

The target Python package is `sr_assistant`.

| Location | Responsibility |
| --- | --- |
| `modules/` | Functional modules, their models, application services, contracts, and adapters. |
| `storage/` | Shared database connections, schema migration mechanisms, and filesystem operations. |
| `providers/` | Technical clients and components for language models, document reading, search, and document generation. |
| `ui/` | Streamlit interaction, navigation, and presentation state. Its detailed structure remains subject to refinement. |
| `dependencies.py` | Construction and connection of services and concrete collaborators. |
| `settings.py` | Installation-level configuration. |
| `tests/` at the repository root | Unit and integration verification organized around the implemented responsibilities. |

Within a module, model filenames identify their concepts. Application
operations reside in `services.py`, and capability contracts reside in
`contracts.py`.

Adapters are grouped by technology or capability, including `sqlite/`,
`llm/`, `filesystem/`, `search/`, and `generator/`.

Each language-model provider has its own package with its client and settings.
The shared client contract and factory reside under `providers/llm/`.

The detailed directory tree and naming conventions are developed as the
source-code organization view of this architecture.

## 2. Project work, conversations, and operation state

The local workspace is the authoritative record of saved academic work.
It preserves projects, conversations, source files, activities, results,
working documents, and saved versions.

Each conversation retains its own history. Results preserve their originating
conversation and source references. The application retrieves relevant work
from the active project according to the current request.

Activities retain their own progress. The project's last saved activity
reference provides an entry point, while earlier activities remain available
for explicit continuation. This supports R3, R4, and R8.

Operation recovery concerns a particular request, its verified effects, and
its pending work. A creation request can exist before a project has been
created. The representation and retention of recovery records are detailed
design decisions.

SQLite and managed local files are the selected storage technologies for the
refactor. Their concrete schema and coordination mechanisms must satisfy the
operation contracts.

LangGraph remains a candidate for workflow coordination and local execution
recovery. Application services remain responsible for academic rules, user
decisions, and persistent actions.

An execution checkpoint may help resume an operation within one installation.
Project transfer carries saved academic work and its relationships according
to R8. Portability of pending executions remains an open recovery decision.

## 3. Application control and model judgment

The application controls transitions and actions with lasting effects.
Language models interpret material, explain readings, help examine reasoning,
and propose content.

Explicit application control was selected to enforce the ordering and
decisions required by R1–R3, R5, and R6.

- Project creation verifies the academic purpose and handles rejected or
  pending initial attachments according to R1.
- Source admission evaluates relevance using the available evidence and
  confirms incorporation after verifying the file and its association.
- Reading begins on a subsequent user instruction after successful admission
  and saving, including when analysis was requested with the attachment.
- A request for new reading analysis of several documents is stopped before
  extraction. Comparisons can use previously saved analyses.
- Research under R5 requires authorization to search and a later decision
  before adopting a contribution and adding its bibliographic reference.
- Document edits apply to the selected scope. Saving an explicitly requested
  version is tracked separately from saving the edit.

Model output is interpreted through the applicable contract. The responsible
service determines whether the operation can proceed.

## 4. Local operation and providers

Language-model access, search, document reading, and document generation are
distinct capabilities. Each installation supplies its own configuration.

The model may run locally through Ollama or be accessed remotely through
OpenAI. Provider-specific settings are loaded when constructing the selected
client.

Application adapters prepare task-specific input and translate responses into
the outcomes required by their contracts.

Search used to supplement source relevance follows R2. Research conducted
while developing the work follows the authorization and adoption decisions
in R5.

Saved projects, documents, and results remain available locally when an
external integration is unavailable. The application identifies the affected
operation and preserves its saved progress.

An imported project uses the destination installation's configuration when
work requiring an integration resumes. This supports R2–R5 and R8.

## 5. Consistency of records and files

The application verifies the records and files required by an operation
before presenting its result as available.

A retry checks the effects recorded for the same request. It retrieves a
verified result or completes the remaining work. Outcomes that remain
uncertain are reported with the evidence available.

For project creation without an initial attachment, saving the project and
recording the completed creation result require joint confirmation.

When creation includes an initial source, availability depends on the requested
project state, including successful source incorporation. Detailed design must
specify staging, record and file coordination, and recovery.

A database transaction coordinates the writes within its defined scope.
Coordinating database state with filesystem effects requires additional
verification and recovery behavior.

For requests with several outcomes, each successful outcome is preserved and
reported separately. For example, a saved edit remains available if its
requested version is still pending.

Project export captures records and files from one consistent saved point.
Import verifies compatibility, expected contents, and references before making
the restored project available.

When the project already exists at the destination, the imported copy receives
an independent identity and the next available copy name. A retry of the same
import request first checks for its existing restored result.

These decisions support R1, R2, R6, R8, and the shared failure criterion.

## 6. Working documents and delivery formats

A working document preserves ordered content and presentation settings.
Edits update that representation within the requested scope.

A version request retains its association with the captured document state.
When the request follows an edit, capture occurs after that edit is saved.

Retrying a pending version request uses its original capture even when later
edits have changed the working document. A new request captures the state
selected for that request.

Document generation receives the current document or the snapshot associated
with the selected saved version. It applies the presentation settings and
copy-specific instructions resolved by the application.

DOCX is the default output. DOC is a fallback when DOCX generation fails and
DOC output is available. An explicit PDF request uses PDF. Presentation follows
R7, including APA defaults and user decisions about aspects left open by a
supplied template.

The project representation supports editing, versioning, and generation from
the same recorded state. An older version can therefore retain its captured
presentation after the current document adopts another template.

This supports R6 and R7.

## 7. Architecture evaluation

Verification combines responsibility and dependency reviews, unit tests,
integration tests, and application-level scenarios.

Pytest is the selected test framework. Unit tests exercise model rules and
service decisions with controlled collaborators. Integration tests exercise
the relevant adapters and persistence mechanisms.

Shared contract scenarios check the behavior expected from substitutable
implementations. Adapter-specific tests check the technical guarantees needed
for their actual use.

| Scenario | Expected result and evidence |
| --- | --- |
| Add an alternative model client. | The client satisfies the shared contract and is connected through construction and composition. Review the impact on academic services. |
| Change or interrupt the model provider during reading. | Saved chapter results remain available and continuation identifies the first pending part. Exercise the contract and actual persistence recovery. |
| Submit an attachment and request reading in the same message. | Admission and saving complete first. The application offers reading and waits for a subsequent instruction. |
| Request new analysis of several documents. | The request is stopped before extraction and the one-document rule is explained. |
| Interrupt incorporation after writing the source file. | Retry verifies recorded effects and completes one incorporation before making reading available. |
| Research search becomes unavailable. | Saved work remains accessible and the application identifies the incomplete investigation. |
| Review a research finding. | Search authorization and adoption approval occur at their respective points before the corresponding effects. |
| Save an edit, fail its version save, and then save another edit. | Retry of the original version request uses its retained content and presentation. Verify across a restart. |
| Deliver an older APA version after changing the current template. | Generation uses the content and presentation of the selected state. |
| Transfer a project between compatible installations. | Sources, histories, activity progress, provenance, and versions resolve within the imported project. |
| Import where the same project already exists. | Both projects remain usable and the imported copy has independent identity and references. |
| Interrupt import after restoration and before confirmation. | Retry retrieves the verified restored project or completes its remaining work. |
| Fail DOCX generation when DOC output is available. | A DOC copy of the selected state is delivered and its format is identified. |

Controlled substitutes provide evidence about service decisions within their
tested scope. Durability, concurrent execution, filesystem coordination,
template fidelity, and recovery after restart require corresponding
integration evidence.

The [traceability matrix](../requirements/traceability.md) records planned
checks and links to evidence as implementation proceeds.

## 8. Detailed design and continuity

The third iteration establishes the modular organization, dependency rules,
selected design techniques, and verification direction for the refactor.

The following work carries forward.

| Area | Decision or evidence to complete |
| --- | --- |
| User interface | Refine navigation, components, application interactions, and presentation state. |
| Module contracts | Define concrete inputs, results, errors, collaboration boundaries, and retry semantics. |
| Models and persistence | Implement documented concepts and relationships, then define their SQLite representation and access operations. |
| Recovery | Define request identity, retained evidence, clarification handling, staging, and recovery record lifetime. |
| Consistency | Specify joint confirmation and coordination across repositories and files. |
| Search | Select and verify the implementation for relevance support and authorized research. |
| Document generation | Verify requested formats, DOC fallback, and fidelity to supplied templates. |
| Project transfer | Define package compatibility, consistent capture, restoration, and reference reconstruction. |
| Resource lifecycle | Define the scope and release of clients, connections, and shared resources. |
| Orchestration | Evaluate LangGraph against a concrete coordination and recovery scenario. |

Implementation proceeds manually in verifiable increments. Each increment
connects the documented behavior to its models, services, contracts, adapters,
and checks.

Executed evidence records the repository revision, setup, observed result,
and limitations. Findings that affect module boundaries or guarantees trigger
review of this architecture and its related contracts.