# External Research and Source Adoption — Flowchart

```mermaid
flowchart TD
    A(["Identify a gap or inconsistency"]) --> B["Discuss the issue with the user"]
    B --> C{"Does the user authorize the search?"}
    C -->|No| D(["Continue with the existing work"])
    C -->|Yes| E["Search for external sources"]
    E --> F["Report findings and open questions"]
    F --> G{"Does a finding help clarify the issue?"}
    G -->|No| H(["Keep the question open"])
    G -->|Yes| I["Propose a contribution and its reference"]
    I --> J{"Does the user approve the addition?"}
    J -->|No| K(["Keep the findings in the conversation"])
    J -->|Yes| L(["Incorporate the contribution and add its reference"])
```

## How to read this diagram

Read the two decisions in order. The first authorizes an external search during the work. The second determines whether the finding and its reference become part of the work. If the user declines the second, the findings remain available in the conversation.

[Diagram guide](../../diagram-guide.md)
