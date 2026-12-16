# Study and Research AI Assistant Documentation

The Study and Research AI Assistant is a personal application for academic
study and research. This documentation describes its scope, expected behavior,
design, and verification plan.

For installation, configuration, and usage, see the
[repository README](../README.md).

## Iteration 1 — Closure

The first analysis and design iteration is complete for the scope described by
requirements R1–R8.

It established the product scope, functional requirements, architecture,
component responsibilities, and initial diagrams.

These artifacts provide the reference for subsequent analysis, design,
implementation, and verification.

## Product and requirements

- [Purpose and scope](product/purpose-and-scope.md) — Product purpose, context of use, and boundaries.
- [Functional specification](requirements/functional-specification.md) — Requirements R1–R8, acceptance criteria, operating conditions, and failure behavior.
- [Use-case catalog](requirements/use-cases-guide.md) — Twelve use cases and their relationships to the requirements.

## Architecture and design

- [Architecture](design/architecture.md) — Application organization, dependency rules, design principles, persistence, and architectural evaluation.
- [Components and interfaces](design/components-and-interfaces.md) — Module responsibilities, logical information model, operation contracts, and recovery decisions.
- [Source-code organization](design/source-code-organization.md) — Target packages, modules, files, naming conventions, and dependency rules.
- [Diagram guide](design/diagram-guide.md) — Diagram catalog, reading conventions, and relationships between views.

## Verification

- [Verification strategy](design/verification-strategy.md) — Unit tests, integration tests, contract scenarios, application-level checks, and evidence reporting.
- [Requirements traceability](requirements/traceability.md) — Relationships between requirements, use cases, modules, contracts, diagrams, scenarios, and verification evidence.

## Iteration 2 — Closure

The second analysis and design iteration is complete for requirements R1–R8.

It specified twelve use cases, refined the logical information model, and
connected the requirements to use cases, design, and planned checks.

- [Project work and sources](design/diagrams/entity-relationship/project-work-and-sources.md) — Projects, conversations, incorporated sources, activities, results, and provenance.
- [Working documents and versions](design/diagrams/entity-relationship/working-documents-and-versions.md) — Working documents, version requests, retained captures, and saved versions.

The iteration carried forward detailed recovery decisions and the evidence
needed to verify storage, transfer, document generation, and diagram rendering.

The commit that introduces its closure identifies the second-iteration
documentation baseline.

## Iteration 3 — Closure

The third analysis and design iteration is complete.

It develops the R1–R8 baseline into an accepted architectural draft for the
manual refactor. The draft defines the modular organization, technical
boundaries, source-code conventions, selected design techniques, and
verification approach.

### Architectural organization

The assistant is organized as a local modular application using Ports and
Adapters at its technical boundaries.

Functional responsibilities are assigned to the following modules.

| Module | Responsibility |
| --- | --- |
| `projects` | Academic-purpose verification, project creation, and creation recovery. |
| `source_documents` | Relevance evaluation, incorporation, and source availability. |
| `conversations` | Conversations and their ordered histories. |
| `activities` | Reading, comparisons, saved progress, and continuation. |
| `work_results` | Saved results, provenance, source locations, and dependencies. |
| `working_documents` | Document creation, editing, versioning, and delivery. |
| `research` | Research questions, authorization, findings, and adoption. |
| `project_transfer` | Consistent export, verified restoration, and independent copies. |

Related entities are grouped according to their functional responsibility,
lifecycle, and consistency requirements.

Application services coordinate operations through explicit contracts.
Adapters translate those contracts to concrete technologies and are grouped
by capability, including SQLite, language models, filesystem access, search,
and document generation.

Shared storage mechanisms reside in `storage/`.
Technical capabilities reside in `providers/`, with a separate package for
each language-model provider.

### Design principles and techniques

The accepted draft applies SOLID as criteria for reviewing responsibilities,
extension points, contract behavior, interface scope, and dependency direction.

The selected techniques include the following.

- A factory function for constructing the selected language-model client.
- Explicit dependency injection for assembling services and collaborators.
- Adapters for translating application contracts to technical capabilities.
- Repository contracts and SQLite implementations for module persistence.

Resource lifecycle and transaction coordination are developed with their
concrete operation contracts.

LangGraph remains a candidate for coordination and local execution recovery.
Application services retain responsibility for academic rules, user decisions,
and persistent actions.

### Verification and traceability

The verification strategy selects pytest and defines unit, integration,
shared-contract, and application-level checks.

Scenarios VS-01–VS-19 connect representative requirement behavior to planned
verification. The traceability matrix also covers architectural decisions,
shared failure behavior, and pending evidence.

The diagram catalog contains nine files and eleven Mermaid blocks, including
the application-boundary view added in this iteration.

### Continuity

The accepted architectural draft provides the basis for implementing and
checking the assistant in increments.

The following work carries forward.

- Refine the user interface structure and interactions.
- Define concrete contract signatures, results, errors, and retry behavior.
- Implement the documented models and their persistence.
- Resolve recovery representations and transaction boundaries.
- Select and verify search and document-generation implementations.
- Evaluate resource lifecycles and orchestration needs.
- Record execution evidence against the requirements and contracts.

The [open recovery decisions](design/components-and-interfaces.md#open-recovery-decisions),
[architecture continuity](design/architecture.md#8-detailed-design-and-continuity),
and [pending evidence](requirements/traceability.md#pending-evidence)
identify the remaining questions and verification needs.

Implementation evidence records the revision, setup, procedure, observed
result, and limitations of each executed check.