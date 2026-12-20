# Project Document Navigation and Actions — Flowchart

This view describes access to the selected project's documents and the
View, Download, and Delete actions under R9 and UC-13.

It follows the [user interface](../../user-interface.md) and
[document-management contracts](../../components-and-interfaces.md#8-browse-and-manage-project-documents).

```mermaid
flowchart TD
    A{"Project selected?"}
    A -->|No| B["Hide Documents option"]
    B -->|User selects a project| A
    A -->|Yes| C["Show Documents option"]
    C -->|User opens Documents| D["List project sources and working documents"]
    D -->|User selects a document| E["Show document actions"]

    E -->|View| F["Present available content and limitations"]
    F -->|Return| D

    E -->|Download| G["Deliver stored source or generate selected document state"]

    E -->|Delete| H["Identify target and explain deletion effects"]
    H --> I{"User confirms?"}
    I -->|Cancel| E
    I -->|Confirm| J["Execute deletion under its policy"]
    J --> K["Report verified effects and pending work"]
    K --> L["Refresh list and reconcile selection"]
    L --> D
```

## How to read this diagram

Start with the selected-project condition.

Documents becomes visible when a project is selected. The user opens that
view to obtain the project's source and working-document groups.

Selecting a document reveals its action menu.

View presents available content and identifies access limitations.
The return action restores the list.

Download follows the operation applicable to the selected document type.

Delete presents the target and policy effects before confirmation.
After execution, the interface uses the verified outcome to update the list
and document selection.

## Action semantics

| Action | Incorporated source | Working document |
| --- | --- | --- |
| View | Present available source content. | Present current content or the selected saved version. |
| Download | Retrieve the stored file. | Follow UC-10 to generate the selected state under R7. |
| Delete | Apply the source-deletion policy through `source_documents`. | Apply the working-document deletion policy through `working_documents`. |

Each operation resolves its target within the selected project.

## Context transitions

Changing projects clears the previous document selection and open actions.
The active documents view loads the new project's contents.

Switching between conversation and documents retains the selected conversation
and its message draft within their project context.

These transitions are implemented through presentation state and application
operations.

## Empty, unavailable, and partial outcomes

An empty project or group presents its corresponding empty state.

Unavailable content and failed delivery are reported through the application
outcome.

After verified removal, the selected item's detail and actions are cleared.
Partial deletion reports completed effects and pending cleanup separately.

A failed list refresh preserves the reported operation outcome and identifies
the pending presentation update.

## Scope and verification

The diagram focuses on document navigation and actions.
Its deletion branch depends on the policies governing related results,
activities, snapshots, versions, and file cleanup.

Detailed preview controls, version selection, and recovery mechanisms are
specified with their operation contracts.

Verification examines contextual visibility, project isolation, navigation,
delivery, cancellation, and confirmed deletion effects.

The [UC-13 specification](../../../requirements/use-cases/uc-13-browse-and-manage-project-documents.md)
defines the main scenario and extensions.

The [verification strategy](../../verification-strategy.md) identifies
related scenarios VS-20–VS-28.

[Diagram guide](../../diagram-guide.md)
