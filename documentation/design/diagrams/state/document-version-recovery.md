# Document Version Recovery — State Diagram

```mermaid
stateDiagram-v2
    direction TB
    state "Version requested" as Requested
    state "Saving version" as Saving
    state "Save pending" as Pending
    state "Version available" as Available

    [*] --> Requested
    Requested --> Saving: Retain the requested document state
    Saving --> Available: Save succeeds
    Saving --> Pending: Save fails
    Pending --> Saving: Retry using the retained state
    Available --> [*]
```

## How to read this diagram

The states belong to one explicit version request. If saving a version after edit 5 fails, retrying that request uses the content and presentation captured after edit 5. A new request after edit 6 captures the newer state.

[Diagram guide](../../diagram-guide.md)
