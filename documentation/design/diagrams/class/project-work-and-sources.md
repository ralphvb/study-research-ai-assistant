# Project Work and Sources — Conceptual Class Diagram

```mermaid
classDiagram
    direction TB
    Project "1" -- "0..*" Conversation : contains
    Project "1" -- "0..*" SourceDocument : contains
    Conversation "1" -- "0..*" WorkResult : is the origin of
    WorkResult "0..*" -- "0..*" SourceDocument : uses as a source
```

## How to read this diagram

Each work result has an originating conversation. Another conversation in the same project can retrieve it with its source references. A reading analysis concerns one source document, while a comparison can draw on several. The originating conversation and all referenced incorporated documents belong to the same project.

[Diagram guide](../../diagram-guide.md)
