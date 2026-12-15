# Diagram Guide

These diagrams illustrate selected relationships and workflows of the Study and Research AI Assistant. The [functional specification](../requirements/functional-specification.md) defines the requirements. [Components and interfaces](components-and-interfaces.md) provides the information model and operation contracts.

| Diagram | What it explains | Requirements |
| --- | --- | --- |
| [Project Work and Sources — Conceptual Class Diagram](diagrams/class/project-work-and-sources.md) | How results remain connected to their originating conversations and source documents. | R3, R4 |
| [Document Admission and Reading Confirmation — Sequence Diagram](diagrams/sequence/document-admission-and-reading-confirmation.md) | What happens between attaching a document and starting its reading analysis. | R2, R3 |
| [Reading Analysis by Chapter — Flowchart](diagrams/flowchart/reading-analysis-by-chapter.md) | How the assistant works through the requested scope of one document and resumes from saved progress. | R3, R4 |
| [Document Version Recovery — State Diagram](diagrams/state/document-version-recovery.md) | What happens when saving a requested version fails and the user retries. | R6 |
| [Project Import and Duplicate Handling — Flowchart](diagrams/flowchart/project-import-and-duplicate-handling.md) | How a project becomes available after import and how the assistant handles an existing copy. | R8 |
| [External Research and Source Adoption — Flowchart](diagrams/flowchart/external-research-and-source-adoption.md) | Where the user decides whether to search and whether to incorporate a finding. | R5 |
| [Project Work and Sources — Logical Entity–Relationship Diagram](diagrams/entity-relationship/project-work-and-sources.md) | How activities, saved results, and source references support resumption across conversations and after import. | R3, R4, R8 |
| [Working Documents and Versions — Logical Entity–Relationship Diagram](diagrams/entity-relationship/working-documents-and-versions.md) | How working documents, version requests, and captured states support version recovery and document delivery. | R6, R7 |

## Reading conventions

Each diagram has an English title, an editable Mermaid block, and a short guide to its scope or key decisions. The conceptual class diagram uses **WorkResult** for saved advances and **SourceDocument** for documents incorporated into the project.

## How to read the diagrams

### Project Work and Sources — Conceptual Class Diagram

Start with a `WorkResult` and follow its links to the conversation where it originated and the documents that support it. These links explain how another conversation in the same project can retrieve the result and identify where it came from.

### Document Admission and Reading Confirmation — Sequence Diagram

Read from the attachment submission through the relevance decision and successful save. Then locate the separate user instruction that starts the reading analysis after the assistant offers to begin.

### Reading Analysis by Chapter — Flowchart

Follow how the assistant works through the requested material and saves progress as it completes each part. On resumption, find the first pending part and follow how the assistant brings previously saved results into the explanation.

### Document Version Recovery — State Diagram

Follow the states of one explicit version request. The retry path returns to the state captured for that request. A new version request captures the state selected at the time of the new request.

### Project Import and Duplicate Handling — Flowchart

Start at file selection and follow the checks that make the restored project available. If the project already exists at the destination, follow the branch that creates an independent copy and assigns the next available copy name.

### External Research and Source Adoption — Flowchart

Locate the two decisions made by the user. The first authorizes the external search. The second follows the review of the findings and determines whether to incorporate a contribution and add its bibliographic reference.

### Project Work and Sources — Logical Entity–Relationship Diagram

Start with `Project` and follow the links to its conversations, sources, and `Activity` records. The second view shows how reading steps and comparison inputs support resumption. The third view shows how a saved result retains its sources, passage locations, and the analyses it used.

### Working Documents and Versions — Logical Entity–Relationship Diagram

Start with `WorkingDocument` and follow `VersionRequest` to `DocumentSnapshot`. The snapshot preserves the content and presentation captured for that request and supports the resulting `SavedVersion`. For document delivery, the user can select the current working document or the snapshot associated with a saved version.
