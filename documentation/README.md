# Study and Research AI Assistant Documentation

The Study and Research AI Assistant is a personal application for academic study
and research. This documentation describes its scope, expected behavior, design,
and verification plan.

For installation, configuration, and usage, see the [repository README](../README.md).

## Iteration 1 — Closure

The first analysis and design iteration is complete for the scope described by
requirements R1–R8. The documents below record the agreed scope, requirements,
architecture, interfaces, and diagrams. They provide the reference for reviewing
changes in the next iteration.

The traceability matrix records the planned checks. Evidence from implementing
and testing the assistant is recorded as those checks are executed.

## Product and requirements

- [Purpose and scope](product/purpose-and-scope.md) — Product purpose, context of use, and scope.
- [Functional specification](requirements/functional-specification.md) — Requirements, acceptance criteria, operating conditions, and failure behavior.
- [Use-case catalog](requirements/use-cases-guide.md) — The twelve use cases and their links to R1–R8.

## Architecture and design

- [Architecture](design/architecture.md) — Application organization, persistence, workflow control, and integration decisions.
- [Components and interfaces](design/components-and-interfaces.md) — Component responsibilities, the information model, and operation contracts.
- [Diagram guide](design/diagram-guide.md) — Index of the diagrams and the design questions they address.

## Verification

- [Requirements traceability](requirements/traceability.md) — Links between requirements, design, and planned checks, with evidence to be recorded as checks are executed.

## Iteration 2 — Closure

The second analysis and design iteration is complete for requirements R1–R8.
It specifies twelve use cases, refines the logical information model, and
connects the requirements to use cases, design, and planned checks.

- [Project work and sources](design/diagrams/entity-relationship/project-work-and-sources.md) — Projects, conversations, incorporated sources, saved results, and activity progress.
- [Working documents and versions](design/diagrams/entity-relationship/working-documents-and-versions.md) — Working documents, version requests, captured states, and saved versions.

The [open recovery decisions](design/components-and-interfaces.md#open-recovery-decisions)
record the design questions that carry forward. The
[pending verification evidence](requirements/traceability.md#pending-evidence)
covers storage and version recovery, project transfer, DOC fallback and Word
template fidelity, and diagram rendering.

The commit that introduces this closure identifies the documentation baseline
for the second iteration.

## Iteration 3 — Architectural pattern

The third analysis and design iteration builds on the R1–R8 baseline from the
second iteration. It documents the proposed use of Ports and Adapters to organize
dependencies within the local modular application.

The [architectural pattern decision](design/architecture.md#11-architectural-pattern--ports-and-adapters)
defines the boundaries between the application core and its integrations,
compares the proposal with direct integration calls, and records the scenarios
for evaluating it against the requirements.

LangGraph remains a candidate for workflow coordination and execution recovery.
The scope of this iteration is analysis and design. Code refactoring and runtime
verification are deferred to subsequent development work.
