# Study and Research AI Assistant Documentation

Documentation version 1.0 records the accepted analysis and design reference
for the Study and Research AI Assistant.

The assistant is a personal application for academic study and research.
This documentation describes its scope, requirements, use cases, architecture,
information model, user interface, and verification strategy.

The fifth analysis and design iteration is complete.
Architecture version 1.0 is the structural reference for the manual refactor.

For installation, configuration, and usage, see the
[repository README](../README.md).

## Product and requirements

- [Purpose and scope](product/purpose-and-scope.md) — Academic purpose, context of use, and product boundaries.
- [Functional specification](requirements/functional-specification.md) — Requirements R1–R10, acceptance criteria, operating conditions, and failure behavior.
- [Use-case catalog](requirements/use-cases-guide.md) — UC-01–UC-14, user goals, and related workflows.

## Architecture and design

- [Architecture](design/architecture.md) — Modular organization, dependency rules, SOLID principles, selected patterns, persistence, and evaluation.
- [Components and interfaces](design/components-and-interfaces.md) — Responsibilities, information model, application contracts, and recovery decisions.
- [Source-code organization](design/source-code-organization.md) — Target packages, files, naming conventions, and dependency boundaries.
- [User interface](design/user-interface.md) — Project navigation, conversation, document actions, provider controls, and presentation state.
- [Diagram guide](design/diagram-guide.md) — Diagram catalog, purposes, and reading conventions.

## Verification

- [Verification strategy](design/verification-strategy.md) — Unit tests, integration tests, contract scenarios, application-level checks, and evidence reporting.
- [Requirements traceability](requirements/traceability.md) — Relationships between requirements, use cases, contracts, modules, diagrams, scenarios, and evidence.

## Iteration 1 — Closure

The first analysis and design iteration established the scope represented by
requirements R1–R8.

It recorded the product purpose, functional behavior, architecture,
component responsibilities, and initial diagrams.

These artifacts provided the reference for subsequent refinement.

## Iteration 2 — Closure

The second iteration specified UC-01–UC-12, refined the logical information
model, and connected requirements to use cases, design, and planned checks.

- [Project work and sources](design/diagrams/entity-relationship/project-work-and-sources.md) — Projects, conversations, sources, activities, results, and provenance.
- [Working documents and versions](design/diagrams/entity-relationship/working-documents-and-versions.md) — Working documents, version requests, retained captures, and saved versions.

Recovery mechanisms and implementation evidence carried forward into
subsequent work.

## Iteration 3 — Closure

The third iteration documented the proposed use of Ports and Adapters
within the local modular application.

It identified the application core, its academic rules, inbound operations,
outbound capabilities, and technical adapters.

The decision compared this organization with direct calls to concrete
integrations and established scenarios for evaluating the boundaries against
R1–R8.

Application control over user decisions and persistent effects remained
explicit. The workspace retained its role as the authoritative record
of saved academic work.

LangGraph remained a candidate for coordination and local execution recovery.
Detailed source-code organization and runtime verification carried forward.

## Iteration 4 — Closure

The fourth iteration developed the architectural proposal into an accepted
draft of the assistant's source-code organization.

It connected documented responsibilities to Python packages, functional
modules, model files, services, contracts, adapters, and tests.

### Modular organization

The iteration examined Magento, Laravel, and Django as references for
functional modularity, project conventions, and dependency composition.

The assistant adopted its own organization within the local application
and Ports and Adapters boundaries.

Modules group related concepts according to responsibility, lifecycle,
consistency, and collaboration.

| Module | Responsibility |
| --- | --- |
| `projects` | Academic-purpose verification, creation, and creation recovery. |
| `source_documents` | Relevance evaluation, incorporation, and source availability. |
| `conversations` | Conversations and ordered histories. |
| `activities` | Reading, comparisons, progress, and continuation. |
| `work_results` | Saved results, provenance, locations, and dependencies. |
| `working_documents` | Creation, editing, versioning, and delivery. |
| `research` | Research questions, authorization, findings, and adoption. |
| `project_transfer` | Consistent export, verified restoration, and independent copies. |

Each principal model receives a descriptive filename.
Related entities can share a functional module, including activity steps
and inputs within `activities`, and version requests, snapshots, and saved
versions within `working_documents`.

The responsible module's services coordinate its operations and collaborate
through public application operations or explicit capability contracts.

### Package and naming conventions

The target implementation uses the `sr_assistant` package.

- Named model files represent individual concepts.
- `services.py` coordinates application operations.
- `contracts.py` declares capabilities required by consumers.
- `adapters/` groups implementations by technology or capability.
- Adapter groups include `sqlite/`, `llm/`, `filesystem/`, `search/`,
  and `generator/`.
- Shared persistence mechanisms reside in `storage/`.
- Technical capabilities reside in `providers/`.
- Each language-model provider retains its own package with client and
  settings files.
- `dependencies.py` constructs and connects application collaborators.

The naming refinement established `generator/` for document generation and
`research/adapters/search/external.py` for the research-search adapter.

### Design principles and patterns

The iteration examined design patterns and their application to the assistant.

The selected techniques were the following.

- A factory function for constructing the selected language-model client.
- Explicit dependency injection for assembling services and collaborators.
- Adapters for translating application contracts to technical capabilities.
- Repository contracts and SQLite implementations for module persistence.

SOLID became a set of review criteria for responsibility, extension,
substitution, consumer interfaces, and dependency direction.

Factory Method, Abstract Factory, Singleton, and Unit of Work were examined
as candidates whose adoption depends on a concrete construction, lifecycle,
or coordination need.

### Verification organization

Pytest was selected for unit and integration testing.

Unit tests exercise model rules and service decisions with controlled
collaborators. Integration tests examine concrete persistence and technical
behavior.

Shared contract scenarios examine substitutable implementations.
Evidence about durable storage and recovery requires the corresponding
integration checks.

The iteration also introduced the application-boundary component view
and connected source-code organization and verification to the existing
requirements and contracts.

### Continuity

The architectural organization was accepted as a draft.

User interface structure, concrete recovery representations, transaction
coordination, and implementation verification carried forward.

The documented models provide the basis for implementing the corresponding
Python classes and persistence contracts.

## Iteration 5 — Closure and documentation version 1.0

The fifth iteration refined the UI package and its interactions and
consolidated architecture version 1.0 into documentation version 1.0.

The requirements now cover R1–R10, the catalog contains UC-01–UC-14,
and the verification strategy identifies VS-01–VS-33.

### Accepted interface

The interface provides a sidebar and a main conversation or document area.

- The sidebar presents project selection and creation.
- Options provide navigation and general provider controls.
- Documents becomes visible when a project is selected.
- The document list groups incorporated sources and working documents.
- Each document provides View, Download, and Delete actions.
- View opens document detail within the main area.
- Source download retrieves the stored file.
- Working-document download generates the selected state under R7.
- Deletion requires confirmation and follows its application policy.
- Provider selection applies to subsequent model-assisted requests.
- Provider testing appears beside that selection and identifies the tested
  provider and observed result.

Presentation state retains conversation context and message drafts across
view changes. Project changes update the displayed content and clear the
previous document selection.

### UI package refinement

The accepted organization assigns UI responsibilities to the following areas.

| Area | Responsibility |
| --- | --- |
| `app.py` and `session.py` | Screen composition and contextual presentation state. |
| `sidebar/projects.py` | Project selection and creation. |
| `sidebar/options/` | View navigation and provider selection and testing. |
| `conversation/` | History, request composition, attachments, and decisions. |
| `project_files/` | Grouped lists, shared actions, document detail, and return navigation. |

Application services determine academic behavior and persistent effects.
The UI presents their outcomes and obtains the required user decisions.

### Requirements and use cases added

| Requirement | Use case | Scope |
| --- | --- | --- |
| R9 | UC-13. Browse and Manage Project Documents | Contextual navigation, listing, viewing, downloading, and confirmed deletion. |
| R10 | UC-14. Select and Test a Model Provider | General provider selection and integrated diagnostics. |

Source and working-document services acquired the corresponding access
and deletion responsibilities.

The specifications identify deletion and provider-change policies requiring
detailed definition.

### Verification coverage

VS-01–VS-19 cover creation, admission, academic work, document production,
research, and transfer.

VS-20–VS-33 extend coverage to document navigation and actions,
presentation context, provider selection, and diagnostics.

The diagram catalog contains ten files and twelve Mermaid blocks.
The project-document navigation and actions flowchart complements the
application-boundary view and existing information and workflow diagrams.

The traceability matrix connects R1–R10, UC-01–UC-14, application contracts,
target components, and verification scenarios.

### Work enabled by this closure

The accepted reference supports implementing the assistant manually in
verifiable increments.

The initial increment develops project models, application contracts,
creation services, and their persistence and verification.

Subsequent increments implement source admission, resumable work,
document production, research, transfer, and their UI interactions.

Model implementation follows the documented concepts and relationships.
SQLite representation and operation mechanisms are developed with the
corresponding persistence contracts.

### Detailed decisions carried forward

The following decisions remain explicit.

- Concrete signatures, result types, errors, and recovery representations.
- Confirmation boundaries and coordination across repositories and files.
- Source-deletion effects on saved results, activities, and provenance.
- Working-document deletion effects on captures and saved versions.
- Provider changes during running and recoverable academic requests.
- Controls for creating and selecting multiple conversations.
- Placement of project import and export controls.
- Detailed previews and saved-version selection.
- Selection and verification of search and generation implementations.
- Resource lifecycles and evaluation of LangGraph for concrete coordination
  and recovery needs.

These decisions are resolved with their affected contracts and checks.

The [open recovery decisions](design/components-and-interfaces.md#open-recovery-decisions),
[architecture continuity](design/architecture.md#9-detailed-design-and-continuity),
and [verification completeness decisions](requirements/traceability.md#decisions-affecting-verification-completeness)
identify their scope.

## Documentation baseline and implementation evidence

The commit incorporating this closure identifies the documentation
version 1.0 baseline in `docs/general`.

Executed checks identify the implementation revision, setup, procedure,
observed result, and limitations.

The [pending evidence](requirements/traceability.md#pending-evidence)
is updated as verification is performed.

Changes affecting requirements, contracts, module boundaries, UI behavior,
or technical implementations trigger review of their related documentation
and evidence.
