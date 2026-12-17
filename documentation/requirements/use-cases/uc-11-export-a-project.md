# UC-11. Export a Project

## Scope and level

- **Scope** — Study and Research AI Assistant.
- **Level** — User goal.

## Actors and interests

- **Primary actor** — The user wants to transfer a project's saved work and resume it in another compatible installation.

## Trigger

The user requests a project export through the application interface.

## Preconditions

The selected project is saved in the source installation.

## Guarantees

- **Minimum guarantee** — The source project remains available. If export fails, the assistant reports what it verified and what remains pending.
- **Success guarantee** — The user obtains one importable file containing the project records and documents from the same saved point.

## Main success scenario

1. The user selects a saved project through the interface and asks to export it.
2. The assistant identifies the selected project and determines the saved point
   from which it will collect the project's records and files.
3. The assistant generates one file containing the academic purpose,
   incorporated source documents, conversations and their histories, saved
   results and their provenance, working documents and saved versions, and the
   information needed to resume the saved activity.
4. The assistant verifies that the file contains the expected elements and
   that references between records and their files can be resolved within the
   export.
5. The assistant makes the file available to the user and confirms which
   project it contains.

## Extensions

| Step | Condition | Response and continuation |
| --- | --- | --- |
| 2a | Changes to the project are saved after the export has selected its source point. | The export in progress gathers records and files from the selected saved point. If the assistant cannot verify that they come from the same point, follow extension 4a. |
| 3a | An incorporated file referenced by the records at the selected saved point is missing. | The assistant identifies the missing file and reports that the export is incomplete. |
| 4a | The generated file is incomplete or contains references that cannot be resolved. | The assistant reports what it could not verify. It confirms the file is ready only after checking its integrity. |
| 5a | The file was generated and verified, but the user cannot obtain it through the interface. | The assistant reports that generation completed and delivery remains pending. |

## References and planned checks

UC-12 uses the export to restore the saved project in a compatible installation.
The destination installation uses its own configuration to resume the exported
work.

- [R8. Transfer a saved project through the interface](../functional-specification.md#r8-transfer-a-saved-project-through-the-interface) requires one importable file with the materials needed to continue the saved project.
- [Export and import a project](../../design/components-and-interfaces.md#7-export-and-import-a-project) describes the transfer contents, the saved point, and the destination checks.
- [Project work, conversations, and operation state](../../design/architecture.md#2-project-work-conversations-and-operation-state) describes the saved academic work and relationships carried by a project transfer and identifies portability of pending executions as an open decision.
- [Consistency of records and files](../../design/architecture.md#5-consistency-of-records-and-files) requires export records and files to come from the same saved point.

### Planned checks

| Requirement | Scenario | Expected observation |
| --- | --- | --- |
| R8 | Select one of several saved projects and export it through the interface. | The user obtains one importable file with the contents of the selected project. |
| R8 | Export a saved project that contains only its academic purpose and has no incorporated documents. | The user obtains an importable file containing the saved purpose. |
| R8 | Save an edit after the export selects its source point. | The file contains the records and documents that correspond to the same selected saved point. |
| R8, shared failure criterion | Attempt to export a project whose records reference a missing incorporated file. | The assistant identifies the missing file and reports that the export is incomplete. |
| R8, shared failure criterion | Generate and verify the export file, then cause delivery to fail through the interface. | The assistant reports that the file was generated and that delivery remains pending. |
| R8, handoff to UC-12 | Export a project with source documents, conversations, reading analyses, versions, and an unfinished activity. Import it in another compatible installation. | The user can open the source documents, view conversations, recover saved results and their references, access versions, and resume the activity from the exported point. |

The [requirements traceability matrix](../traceability.md) is the reference for
tracking verification evidence.
