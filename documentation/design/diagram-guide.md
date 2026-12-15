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

## Reading conventions

Each diagram has an English title, an editable Mermaid block, and a short guide to its scope or key decisions. The conceptual class diagram uses **WorkResult** for saved advances and **SourceDocument** for documents incorporated into the project.
