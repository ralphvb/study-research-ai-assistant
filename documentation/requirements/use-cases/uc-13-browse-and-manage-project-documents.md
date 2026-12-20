# UC-13. Browse and Manage Project Documents

## Scope and level

- **Scope** — Study and Research AI Assistant.
- **Level** — User goal.

## Actors and interests

- **Primary actor** — The user wants to locate documents belonging to the
  selected project, consult their content, obtain a copy, or request deletion
  with clear information about its effects.

## Trigger

The user selects Documents in the sidebar options area.

## Preconditions

- A project is selected.
- The interface has access to the application operations for that project.

The Documents navigation option is visible when a project is selected.

## Guarantees

- **Minimum guarantee** — The assistant preserves work outside the confirmed
  operation's scope. It reports unavailable content, failed delivery, or
  partial deletion according to the verified outcome. Cancelling deletion
  preserves the selected document.
- **Success guarantee** — The user sees the selected project's document list
  and completes the chosen action. Viewing identifies the selected document.
  Downloading provides its stored source file or the requested working-document
  copy. Completed deletion updates the list and clears the deleted item's
  selection.

Deletion effects follow the applicable policy, including treatment of related
results, activities, snapshots, and versions.

## Main success scenario

1. The user selects a project in the sidebar.
2. The assistant makes the Documents navigation option available.
3. The user opens Documents.
4. The assistant identifies the project and displays its incorporated sources
   and working documents in separate groups.
5. The user selects a document.
6. The assistant reveals an expandable menu with View, Download, and Delete.
7. The user chooses View.
8. The assistant retrieves the selected document's available content and
   presents its detail in the main area. It identifies the document and the
   selected version when applicable.
9. The user returns to the list.
10. The assistant displays the selected project's document groups.

## Extensions

| Step | Condition | Response and continuation |
| --- | --- | --- |
| Before step 1 | No project is selected. | The Documents option remains hidden. The user can select or create a project. |
| 3a | The user switches from Conversation to Documents. | The assistant retains the selected conversation and its message in preparation. |
| 4a | The project has no documents. | The assistant presents an empty state identifying the selected project. |
| 4b | One document group has no items. | The assistant presents the corresponding empty state for that group. |
| 4c | Retrieving the list fails or returns only part of the available information. | The assistant reports the verified outcome and any pending retrieval. Existing saved work remains available. |
| 5a | The user selects another project. | The assistant clears the previous project's document selection and open actions, retains the active view, and loads the new project's list. |
| 5b | The selected item is no longer available in the project. | The assistant reports its current availability and refreshes the relevant list. |
| 7a | The user chooses Download for an incorporated source. | The assistant retrieves the stored source file, verifies its availability for delivery, and provides the copy. |
| 7b | The user chooses Download for a working document or saved version. | The assistant resolves the requested state and follows UC-10 for presentation, format, generation, and delivery. |
| 7c | The user chooses Delete. | Follow the deletion scenario below. |
| 8a | Only part of the requested content can be accessed. | The assistant presents the available material and identifies the limitations reported by the application. |
| 8b | Content retrieval fails. | The assistant reports the problem and retains the project context so the user can retry or return to the list. |
| 8c | The user selects an available saved version of a working document. | The assistant presents that version's captured content and identifies the selected version. |
| 9a | The user returns to Conversation. | The assistant restores the selected conversation and its message in preparation. |

### Source download failure

If an incorporated source's stored file is missing or cannot be delivered,
the assistant reports what it could verify and what remains pending.

The source reference and observed file availability are handled through the
application contract.

### Working-document download

The selected state can be the current working document or an available saved
version.

UC-10 governs the applicable presentation settings and delivery format.
When the document or version is ambiguous, the assistant asks for the
information needed to resolve the selection.

## Deletion scenario

1. The user chooses Delete for a document in the selected project.
2. The assistant resolves the target document and determines the effects of
   the applicable deletion policy.
3. The assistant requests explicit confirmation identifying the document and
   describing those effects.
4. The user confirms deletion.
5. The application executes the confirmed operation and verifies its effects.
6. The assistant reports the outcome.
7. After verified removal, the interface refreshes the list and clears the
   removed document's detail and selection.

### Deletion extensions

| Step | Condition | Response and continuation |
| --- | --- | --- |
| 3a | The user cancels or leaves the confirmation without confirming. | The assistant preserves the document and returns to the available document actions. |
| 4a | The project or selected document changes before confirmation is submitted. | The application resolves the confirmation against its original target and verifies that its scope remains valid before proceeding. The interface presents any required updated confirmation. |
| 5a | Deletion fails before any removal is verified. | The assistant reports the verified state and the pending operation. |
| 5b | Deletion completes only in part. | The assistant identifies the effects already verified and any remaining cleanup or record changes. |
| 5c | The outcome is uncertain. | The assistant reports the uncertainty. A retry follows the operation's recovery contract and checks recorded effects. |
| 7a | Removal completes but refreshing the list fails. | The assistant reports the confirmed removal and the pending presentation refresh. |

## Application responsibilities

| Participant | Responsibility |
| --- | --- |
| UI navigation | Make Documents available for a selected project and retain view context. |
| Project document view | Present source and working-document groups belonging to the selected project. |
| Shared action menu | Present View, Download, Delete, and the deletion confirmation interaction. |
| Source-document operations | Resolve incorporated sources and perform source access, download, and deletion under their contracts. |
| Working-document operations | Resolve current or saved content and perform delivery and deletion under their contracts. |
| Persistence and file adapters | Retrieve or modify records and files and provide the evidence needed to report outcomes. |

The interface submits the selected project and document context.
Application services verify the target and determine the operation's
persistent effects.

## References and planned checks

- [R9. Navigate and manage project documents](../functional-specification.md#r9-navigate-and-manage-project-documents)
  defines contextual access, document actions, and navigation behavior.
- [R7. Format and deliver a document copy](../functional-specification.md#r7-format-and-deliver-a-document-copy)
  governs working-document downloads.
- [UC-10. Format and Obtain a Document Copy](uc-10-format-and-obtain-a-document-copy.md)
  specifies generation and delivery from the selected state.
- [User interface](../../design/user-interface.md)
  describes the document list, action menu, preview, and presentation state.
- [Components and interfaces](../../design/components-and-interfaces.md)
  defines the participating application responsibilities.
- [Shared failure criterion](../functional-specification.md#shared-failure-criterion)
  governs reporting after failure or partial completion.

### Planned checks

| Requirement | Scenario | Expected observation |
| --- | --- | --- |
| R9 | Open the assistant without selecting a project. | Documents is hidden. |
| R9 | Select a project and open Documents. | The option becomes available and the list identifies the selected project. |
| R9 | Open a project containing sources and working documents. | The two groups contain only that project's items. |
| R9 | Open a project or group with no documents. | The corresponding empty state is shown. |
| R9 | Switch projects while a document detail or action menu is open. | The old selection is cleared and the new project's list is displayed. |
| R9 | Switch between Conversation and Documents. | The selected conversation and its message in preparation are recovered. |
| R9 | Choose View for a source with partial access. | Available content and its limitations are identified. |
| R9 | Download an incorporated source. | The stored source file is delivered. |
| R7, R9 | Download a selected saved version. | UC-10 delivers the selected version's content and presentation. |
| R9 | Open Delete and cancel confirmation. | The document remains available. |
| R9 | Confirm deletion under the defined policy. | The reported effects match the confirmed scope and the removed item's selection is cleared. |
| R9, shared failure criterion | Interrupt deletion after a defined partial effect. | Verified effects and pending work are reported and recovery follows the operation contract. |
| R9 | Complete deletion and interrupt the list refresh. | The confirmed outcome is retained and the presentation refresh remains pending. |

The [traceability matrix](../traceability.md) records the links to implemented
checks and execution evidence.

## Pending deletion decisions

The following policies require completion before the deletion path is
fully specified.

- Treatment of results and activities referencing a deleted source.
- Treatment of snapshots and saved versions associated with a deleted
  working document.
- Preservation of provenance and meaningful references for retained work.
- Coordination and recovery of record removal and physical file cleanup.

These decisions must remain coherent with R4, R6, and R8.

The exact preview and version-selection controls are refined with the
corresponding UI implementation.
