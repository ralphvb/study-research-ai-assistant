# Reading Analysis by Chapter — Flowchart

```mermaid
flowchart TD
    A(["Receive reading analysis request"]) --> B{"Multiple documents requested?"}
    B -->|Yes| C(["Reject request and explain the one-document rule"])
    B -->|No| D["Plan the requested scope and load saved progress"]
    D --> E{"More parts to process in this run?"}
    E -->|Yes| F["Extract and analyze the next part"]
    F --> G["Save the result, source references, and coverage"]
    G --> E
    E -->|No| H{"Whole document requested?"}
    H -->|Yes| I["Integrate the available chapter results"]
    H -->|No| J(["Report results and coverage gaps"])
    I --> J
```

## How to read this diagram

The assistant checks how many documents the user requested before extraction. For an admitted document, the requested scope determines what enters the loop. The reader uses chapters when they can be located, and sections or page ranges when needed. If chapters 1 and 2 were saved before an interruption, the assistant can resume with chapter 3 and use the saved results in the final synthesis.

[Diagram guide](../../diagram-guide.md)
