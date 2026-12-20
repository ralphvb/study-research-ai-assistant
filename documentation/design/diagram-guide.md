# Diagram Guide

These diagrams illustrate selected responsibilities, relationships, and
workflows of architecture version 1.0.

The [functional specification](../requirements/functional-specification.md)
defines R1–R10.
The [use-case catalog](../requirements/use-cases-guide.md) describes UC-01–UC-14.

The [architecture](architecture.md) defines organization and dependencies.
[Components and interfaces](components-and-interfaces.md) defines the
information model and operation contracts.

[Source-code organization](source-code-organization.md) assigns responsibilities
to packages and files.
The [UI specification](user-interface.md) defines navigation and interaction.

## Diagram catalog

| Diagram | What it explains | Requirements |
| --- | --- | --- |
| [Application Boundaries — Component View](diagrams/components/application-boundaries.md) | Responsibilities and dependencies between UI, application operations, models, contracts, adapters, storage, and providers. | R1–R10 |
| [Project Work and Sources — Conceptual Class Diagram](diagrams/class/project-work-and-sources.md) | Relationships between projects, conversations, source documents, and saved results. | R3, R4 |
| [Document Admission and Reading Confirmation — Sequence Diagram](diagrams/sequence/document-admission-and-reading-confirmation.md) | Admission, saving, and the subsequent instruction that begins reading. | R2, R3 |
| [Reading Analysis by Chapter — Flowchart](diagrams/flowchart/reading-analysis-by-chapter.md) | Requested scope, processing, saved results, and continuation. | R3, R4 |
| [Document Version Recovery — State Diagram](diagrams/state/document-version-recovery.md) | Retained state and retry of an explicit version request. | R6 |
| [Project Import and Duplicate Handling — Flowchart](diagrams/flowchart/project-import-and-duplicate-handling.md) | Validation, restoration, and independent imported copies. | R8 |
| [External Research and Source Adoption — Flowchart](diagrams/flowchart/external-research-and-source-adoption.md) | Search authorization and the later adoption decision. | R5 |
| [Project Document Navigation and Actions — Flowchart](diagrams/flowchart/project-document-navigation-and-actions.md) | Contextual document access and View, Download, and Delete actions. | R9, R7 for generated copies |
| [Project Work and Sources — Logical Entity–Relationship Diagram](diagrams/entity-relationship/project-work-and-sources.md) | Saved activities, results, provenance, and relationships supporting continuation and transfer. | R3, R4, R8 |
| [Working Documents and Versions — Logical Entity–Relationship Diagram](diagrams/entity-relationship/working-documents-and-versions.md) | Working documents, version requests, captures, and saved versions. | R6, R7 |

## Reading conventions

Each diagram file contains an English title, editable Mermaid content,
and an explanation of its scope.

The catalog contains ten diagram files and twelve Mermaid blocks.
The project work and sources ER model uses three blocks to describe related
parts of one logical model.

`WorkResult` identifies saved advances.
`SourceDocument` identifies incorporated sources.

Each view selects the relationships relevant to its question.
Its text and referenced contracts define applicable rules and omitted detail.

## Views and their relationship

| View | Question |
| --- | --- |
| Application boundaries | Which responsibilities consume contracts and which implement technical capabilities? |
| Conceptual information | What concepts exist and how are they related? |
| Interaction | Which participants collaborate during an operation? |
| Processing flow | Which decisions and steps occur within the selected scope? |
| State | How does a request progress and recover? |
| Logical data | Which records and integrity rules support saved work? |
| Document interaction | How does project context determine access and document actions? |

Module ownership is defined in
[components and interfaces](components-and-interfaces.md#11-functional-modules).

The directory tree is defined in
[source-code organization](source-code-organization.md).

An architectural participant can be realized through several classes,
functions, and files.

## How to read the diagrams

### Application Boundaries — Component View

Start with the UI and its dependency on application operations.

Locate the models and capability contracts consumed by services.
Then follow the implementations that use storage and providers.

Solid arrows show dependency directions.
The dashed arrow shows contract implementation.

Dependency composition constructs and connects participants.
At runtime, application operations invoke supplied implementations through
their contracts.

General provider selection and diagnostics are application capabilities
available through this boundary.

### Project Work and Sources — Conceptual Class Diagram

Start with a result and follow its originating conversation and supporting
documents.

The relationships explain how another conversation in the project retrieves
the result with its provenance.

A reading result concerns one source.
A comparison can use several sources and saved analyses.

### Document Admission and Reading Confirmation — Sequence Diagram

Follow attachment submission, relevance evaluation, and successful saving.

The file and project association are confirmed before reading is offered.
A separate user instruction starts reading, including when the attachment
message originally requested analysis.

The workflow coordinator represents the responsible application services.

### Reading Analysis by Chapter — Flowchart

Start with the multiple-document check before extraction.

Follow how requested scope and saved progress determine the next part.

Results retain sources and coverage.
Continuation after completed chapters 1 and 2 identifies chapter 3 as pending
and uses earlier saved results.

### Document Version Recovery — State Diagram

The states concern one explicit version request.

Follow capture before saving and retry using that retained state.

A failed request after edit 5 retains its capture when edit 6 is later saved.
A new request captures the state selected for that new request.

### Project Import and Duplicate Handling — Flowchart

Follow compatibility, content, and reference verification.

An existing destination project leads to an independent imported identity
and the next available copy name.

Availability follows verified restoration.
The operation contract also defines retry after restoration completes
before confirmation is delivered.

### External Research and Source Adoption — Flowchart

Locate the authorization to search and the later approval to adopt.

The adoption decision concerns the contribution and its bibliographic
reference.

Declined findings remain available in the conversation.
Admission search follows R2 and its own contract.

### Project Document Navigation and Actions — Flowchart

Start with project selection and the visibility of Documents.

The selected project determines its source and working-document groups.

Selecting an item reveals View, Download, and Delete.
View provides available content.
Download retrieves a stored source or generates a working-document copy.

Delete identifies the target and effects before confirmation.
The verified outcome determines list refresh and selection updates.

Deletion policies and recovery details are defined in the corresponding
application contracts.

### Project Work and Sources — Logical Entity–Relationship Diagram

The first block shows ownership, originating conversations, sources,
activities, and results.

The second shows reading steps and selected comparison inputs.

The third shows sources, locations, and the input analyses actually used
by a saved result.

Integrity rules keep references within their project.
Independent-copy import reconstructs them within the restored copy.

### Working Documents and Versions — Logical Entity–Relationship Diagram

Follow the working document, version request, retained capture, and
saved version.

The request retains its capture for retry.
A saved version references its snapshot directly for retrieval and transfer.

Delivery uses the current document or the selected version's capture.

## Provider interaction references

General provider selection and diagnostics are specified in
[UC-14](../requirements/use-cases/uc-14-select-and-test-a-model-provider.md)
and the [provider contracts](components-and-interfaces.md#9-select-and-test-the-general-model-provider).

These references define pending and running presentation, diagnostic outcomes,
and association between a result and the provider tested.

Continuation of running or recoverable academic requests after a provider
change remains an explicit contract decision.

## Review and verification

Review each view against requirements, contracts, and related representations.

Check responsibilities, relationship meanings, cardinalities, decision points,
and recovery paths within the declared scope.

Rendering verification covers all twelve Mermaid blocks in GitHub and
the VS Code Markdown preview.

Record the documentation revision, environment, observed result, and
rendering limitations.

Runtime checks examine implemented behavior.
The [verification strategy](verification-strategy.md) defines the approach.

The [traceability matrix](../requirements/traceability.md) records requirement,
design, scenario, and evidence relationships.
