# Diagram Guide

These diagrams illustrate selected responsibilities, relationships, and
workflows of the Study and Research AI Assistant.

The [functional specification](../requirements/functional-specification.md)
defines requirements R1–R8.
The [architecture](architecture.md) defines the application organization and
dependency rules.
[Components and interfaces](components-and-interfaces.md) defines the logical
information model and operation contracts.
[Source-code organization](source-code-organization.md) assigns those
responsibilities to packages and files.

The third analysis and design iteration adds the application-boundary view
to the existing information and workflow views.

## Diagram catalog

| Diagram | What it explains | Requirements |
| --- | --- | --- |
| [Application Boundaries — Component View](diagrams/component/application-boundaries.md) | How services, models, contracts, adapters, and technical capabilities relate within the modular application. | R1–R8 |
| [Project Work and Sources — Conceptual Class Diagram](diagrams/class/project-work-and-sources.md) | How saved results remain connected to their originating conversations and source documents. | R3, R4 |
| [Document Admission and Reading Confirmation — Sequence Diagram](diagrams/sequence/document-admission-and-reading-confirmation.md) | The interaction between submitting a document, confirming incorporation, and receiving the subsequent instruction to begin reading. | R2, R3 |
| [Reading Analysis by Chapter — Flowchart](diagrams/flowchart/reading-analysis-by-chapter.md) | How one reading follows the requested scope and resumes from saved progress. | R3, R4 |
| [Document Version Recovery — State Diagram](diagrams/state/document-version-recovery.md) | How an explicit version request retains its selected state when saving fails and the user retries. | R6 |
| [Project Import and Duplicate Handling — Flowchart](diagrams/flowchart/project-import-and-duplicate-handling.md) | How import verifies and restores a project and assigns an independent copy when the project already exists. | R8 |
| [External Research and Source Adoption — Flowchart](diagrams/flowchart/external-research-and-source-adoption.md) | Where the user authorizes research and later decides whether to incorporate a finding and its reference. | R5 |
| [Project Work and Sources — Logical Entity–Relationship Diagram](diagrams/entity-relationship/project-work-and-sources.md) | How activities, results, dependencies, and source locations support continuation across conversations and after import. | R3, R4, R8 |
| [Working Documents and Versions — Logical Entity–Relationship Diagram](diagrams/entity-relationship/working-documents-and-versions.md) | How working documents, requests, captures, and saved versions support recovery and delivery. | R6, R7 |

## Reading conventions

Each diagram file contains an English title, editable Mermaid content, and
an explanation of its scope.

The catalog contains nine diagram files and eleven Mermaid blocks. The logical
ER model for project work and sources uses three blocks to present related
parts of the same model.

The conceptual class model uses `WorkResult` for saved advances and
`SourceDocument` for incorporated documents.

A diagram selects the relationships relevant to its question. Its accompanying
text and referenced contracts explain applicable rules and omitted detail.

## Views and their relationship

| View | Question |
| --- | --- |
| Application boundaries | Which responsibilities depend on application contracts and which implement technical capabilities? |
| Conceptual information | What concepts exist and how are they related? |
| Interaction | Which participants collaborate during a particular operation? |
| Processing flow | What decisions and processing steps occur within the selected scope? |
| State | How does a particular request change state? |
| Logical data | What records, relationships, and integrity rules support saved work? |

Module ownership is described in
[components and interfaces](components-and-interfaces.md#11-functional-modules).

The directory tree is described in
[source-code organization](source-code-organization.md).
An architectural participant can be realized through several files and classes.

## How to read the diagrams

### Application Boundaries — Component View

Start with the user interface and follow its dependency on application
services.

Locate the domain models and capability contracts used by those services.
Then follow the adapters that implement the contracts and use storage or
technical providers.

Solid arrows show dependency directions between the displayed responsibilities.
The dashed arrow shows implementation of a contract.

Dependency composition constructs and connects the participants.
At runtime, services invoke the supplied implementations through the
capabilities defined by their contracts.

### Project Work and Sources — Conceptual Class Diagram

Start with a `WorkResult` and follow its links to the conversation where it
originated and the documents that support it.

These relationships explain how another conversation in the same project
can retrieve the result with its provenance.

A reading result concerns one source document. A comparison can draw on
several sources and saved analyses.

### Document Admission and Reading Confirmation — Sequence Diagram

Read from attachment submission through the relevance decision and successful
saving.

Storage confirms the availability of the file and its project association
before the application offers reading analysis.

Locate the separate user instruction that starts reading. This instruction is
required even when the attachment message included a request for analysis.

The workflow coordinator represents the application services responsible for
the operation. Its realization follows the module responsibilities described
in components and interfaces.

### Reading Analysis by Chapter — Flowchart

Start with the check for multiple documents, which occurs before extraction.

Follow how the requested scope and saved progress determine the parts to
process. The application uses chapters when identifiable and sections or page
ranges otherwise.

Observe the saving of results, source references, and coverage.
When chapters 1 and 2 are complete, continuation identifies chapter 3 as the
next pending part and uses the previously saved results.

### Document Version Recovery — State Diagram

The states belong to one explicit version request.

Follow capture of the requested document state before version saving.
The retry path uses that retained state.

If saving after edit 5 fails and edit 6 is later applied, retry of the original
request still uses the capture after edit 5.
A new request captures the state selected for the new request.

### Project Import and Duplicate Handling — Flowchart

Start with package selection and follow compatibility, file, and reference
checks.

When the same project already exists, the imported copy receives an independent
identity and the next available copy name.

The project becomes available after restoration and verification.
Existing projects remain available when an import is incomplete or incompatible.

The operation contract also defines recovery when restoration completed before
confirmation was delivered.

### External Research and Source Adoption — Flowchart

Locate the two user decisions.

The first authorizes investigation of the agreed question.
The second follows review of the findings and determines whether to apply
the contribution and add its bibliographic reference.

Findings remain available in the conversation when the user chooses to
continue without adopting them.

Source-admission search follows R2 and its separate contract.

### Project Work and Sources — Logical Entity–Relationship Diagram

The first view shows project ownership, originating conversations, sources,
activities, and saved results.

The second view shows ordered reading steps and the saved analyses selected
for comparisons.

The third view shows source associations, available passage locations, and
the input analyses actually used by a saved result.

Follow the integrity rules that keep references within the same project.
During independent-copy import, restored references resolve within that copy.

### Working Documents and Versions — Logical Entity–Relationship Diagram

Start with `WorkingDocument` and follow `VersionRequest` to
`DocumentSnapshot`.

The snapshot retains the selected content and presentation settings.
`SavedVersion` refers directly to that snapshot.

The same request retains its original capture on retry. A saved version can
be retrieved through its snapshot after import.

Delivery selects the current working document or a saved version's capture.

## Review and verification

Review each diagram against its referenced requirements, contracts, and
related views.

Check participant responsibilities, relationship meanings, cardinalities,
decision points, and recovery paths within the declared scope.

Rendering verification covers all eleven Mermaid blocks in GitHub and the
VS Code Markdown preview. Record the documentation revision, environment,
observed result, and any rendering limitation.

Runtime checks examine the implementation of the depicted behavior.
The [verification strategy](verification-strategy.md) defines the approach,
and the [traceability matrix](../requirements/traceability.md) records the
connections to planned checks and executed evidence.