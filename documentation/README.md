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

The third iteration established the architectural draft for the manual
refactor.

It defined functional modules, Ports and Adapters, source-code conventions,
SOLID review criteria, selected design techniques, and the verification
approach.

The draft assigned responsibilities to projects, source documents,
conversations, activities, work results, working documents, research,
and project transfer.

Application services coordinate operations through contracts.
Adapters translate those contracts into technical capabilities.
Dependency composition connects the concrete implementations.

User interface refinement and detailed operation mechanisms carried forward.

## Iteration 5 — Closure and documentation version 1.0

The fifth iteration consolidates architecture version 1.0 and the agreed
user interface into documentation version 1.0.

The requirements now cover R1–R10, the catalog contains UC-01–UC-14,
and the verification strategy identifies VS-01–VS-33.

### Accepted architecture

The assistant uses a local modular organization with Ports and Adapters
at its technical boundaries.

| Module | Responsibility |
| --- | --- |
| `projects` | Purpose verification, creation, and creation recovery. |
| `source_documents` | Relevance, incorporation, source access, and deletion under its defined policy. |
| `conversations` | Conversations and ordered histories. |
| `activities` | Reading, comparisons, progress, and continuation. |
| `work_results` | Saved results, provenance, locations, and dependencies. |
| `working_documents` | Creation, editing, versioning, viewing, generation, and deletion under its defined policy. |
| `research` | Research questions, authorization, findings, and adoption. |
| `project_transfer` | Consistent export, verified restoration, and independent copies. |

Related models are grouped according to responsibility, lifecycle,
and consistency needs.

Shared storage mechanisms reside in `storage/`.
Technical capabilities reside in `providers/`.
Each language-model provider has its own client and settings package.

The selected implementation techniques include a model-client factory,
explicit dependency injection, adapters, and repository contracts.

SOLID guides review of responsibilities, extension points, substitution,
consumer interfaces, and dependency direction.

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

### Requirements and use cases added

| Requirement | Use case | Scope |
| --- | --- | --- |
| R9 | UC-13. Browse and Manage Project Documents | Contextual navigation, listing, viewing, downloading, and confirmed deletion. |
| R10 | UC-14. Select and Test a Model Provider | General provider selection and integrated diagnostics. |

The corresponding specifications identify the deletion and provider-change
policies requiring detailed definition.

### Verification coverage

The strategy defines unit, integration, shared-contract, and application-level
verification.

VS-01–VS-19 cover creation, admission, academic work, document production,
research, and transfer.

VS-20–VS-33 extend coverage to document navigation and actions,
presentation context, provider selection, and diagnostics.

The diagram catalog contains ten files and twelve Mermaid blocks.
It includes the application-boundary view and the project-document navigation
and actions flowchart.

Execution evidence is recorded against the revision, setup, procedure,
observed result, and limitations of each check.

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

The [pending evidence](requirements/traceability.md#pending-evidence)
is updated as verification is performed.

Changes affecting requirements, contracts, module boundaries, UI behavior,
or technical implementations trigger review of their related documentation
and evidence.