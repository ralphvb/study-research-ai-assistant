# Project Import and Duplicate Handling — Flowchart

```mermaid
flowchart TD
    A(["Select a project package"]) --> B["Validate compatibility, files, and references"]
    B --> C{"Package valid?"}
    C -->|No| F(["Report the issue and preserve existing projects"])
    C -->|Yes| D{"Same project already exists?"}
    D -->|Yes| E["Prepare an independent copy with the next available name"]
    D -->|No| G["Prepare the project for import"]
    E --> H["Restore files and rebuild project references"]
    G --> H
    H --> I{"Restoration complete?"}
    I -->|No| F
    I -->|Yes| J(["Make the imported project available"])
```

## How to read this diagram

When the same project already exists, the imported copy receives its own identity and the next available copy name. It becomes available after its files and references are restored. If validation or restoration fails, the assistant reports the issue and preserves the existing projects.

[Diagram guide](../../diagram-guide.md)
