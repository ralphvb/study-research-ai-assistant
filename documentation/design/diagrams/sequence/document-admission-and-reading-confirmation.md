# Document Admission and Reading Confirmation — Sequence Diagram

```mermaid
sequenceDiagram
    actor U as User
    participant I as Conversation Interface
    participant C as Workflow Coordinator
    participant E as Relevance Evaluator
    participant S as Workspace Storage

    U->>I: Attach a document and request reading analysis
    I->>C: Submit attachment and request
    C->>E: Assess relevance to the project
    E-->>C: Return relevant finding and evidence
    C->>S: Save and link the source document
    S-->>C: Confirm incorporation
    C-->>I: Report admission and offer reading analysis
    I-->>U: Confirm saving and ask whether to proceed

    alt User confirms or requests reading analysis
        U->>I: Confirm reading analysis
        I->>C: Submit the follow-up instruction
        C->>C: Start analysis of the saved source document
    else User gives another instruction
        U->>I: Give a different instruction
        I->>C: Submit the new request
        C->>C: Handle the new request
    end
```

## How to read this diagram

Follow the messages from top to bottom. This scenario covers a relevant document that is saved successfully. Storage confirms that the file and its project association are available before the assistant offers reading analysis. The analysis starts after a follow-up instruction, even when the user requested it with the attachment.

[Diagram guide](../../diagram-guide.md)
