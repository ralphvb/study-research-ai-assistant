# UC-12. Import a Project

## Scope and level

- **Scope** — Study and Research AI Assistant.
- **Level** — User goal.

## Actors and interests

- **Primary actor** — The user wants to open an exported project in another installation and continue working with its saved documents, conversations, results, and versions.

## Trigger

The user selects a project export file and asks to import it through the
application interface.

## Preconditions

The user has access to the export file and can start an import in the
destination installation.

## Guarantees

- **Minimum guarantee** — The assistant preserves the projects already present in the destination. If the import fails, it reports what it verified and what remains pending.
- **Success guarantee** — The imported project is available with its saved work, internal relationships, and saved continuation point. If the project already exists in the destination, the imported copy has its own identity and can be used independently.

## Main success scenario

1. The user selects the project file exported through UC-11 in the application
   interface.
2. The assistant checks the file's compatibility with the destination
   installation, verifies that it contains the expected records and documents,
   and checks that their references can be resolved.
3. The assistant identifies the project in the file and checks whether the same
   project already exists in the destination. In this scenario, the project can
   be imported under its original name.
4. The assistant restores the project, its source documents, conversation
   histories, saved results and their provenance, working documents, saved
   versions, and continuation point. It reconstructs the relationships between
   those elements in the destination installation.
5. The assistant verifies that the restored records, files, and references are
   available before showing the project in the interface. It confirms the
   name under which the project was imported.
6. The user opens the project and can resume work from the saved point. The
   destination installation uses its own configuration to continue the activity.

## Extensions

| Step | Condition | Response and continuation |
| --- | --- | --- |
| 2a | The file is incompatible with the destination installation. | The assistant reports the incompatibility and ends the attempt. Existing projects remain available. |
| 2b | The file is incomplete, an expected document is missing, or a reference cannot be resolved. | The assistant identifies the problem and reports that the import is incomplete. The imported project becomes available only after a verified import. |
| 3a | The same project already exists in the destination. | The assistant gives the copy an independent identity and the next available copy name. If `research` already exists, it uses `research_copia`. If that name is occupied, it uses `research_copia_2` or the next available name. It restores the files and references within the copy and confirms the copy's name when the import completes. |
| 4a or 5a | Restoration is interrupted or its outcome could not be confirmed. | The assistant reports what it verified. On retry of the same request, it checks whether restoration was completed. If a verified result exists, it retrieves that result. If steps remain pending, it completes them before showing the project. |

## References and planned checks

[UC-11](uc-11-export-a-project.md) provides the file containing the project's
records and documents from one saved point. Retrying the same import request
recovers its result if restoration was already completed. A new request to
import the same project follows the independent copy rule in extension 3a.

- [R8. Transfer a saved project through the interface](../functional-specification.md#r8-transfer-a-saved-project-through-the-interface) governs restoration in a compatible installation, independent copies, and preservation of existing projects.
- [Export and import a project](../../design/components-and-interfaces.md#7-export-and-import-a-project) describes the destination checks and reconstruction of relationships between records and files.
- [Local operation and providers](../../design/architecture.md#4-local-operation-and-providers) describes installation-specific configuration, provider selection, and integration availability. The imported project uses the destination installation's configuration for subsequent operations.
- [Consistency of records and files](../../design/architecture.md#5-consistency-of-records-and-files) describes verification before availability and recovery on retry.

### Planned checks

| Requirement | Scenario | Expected observation |
| --- | --- | --- |
| R8 | Import a project with sources, conversations, analyses, working documents, versions, and an unfinished activity in another compatible installation. | The user can open the sources, view conversations, recover analyses with their provenance, access the working documents and versions, and resume the activity from the saved point. |
| R8 | Import `research` into an installation where the same project already exists. | The assistant creates `research_copia`. Both projects open independently, and an edit in the copy is saved to that copy. |
| R8 | Make a new import request when `research_copia` also exists. | The assistant creates `research_copia_2` or the next available copy name. Existing projects remain available with their own data. |
| R8 | Select a file that is incompatible with the destination installation. | The assistant reports the incompatibility and preserves the existing projects in the destination. |
| R8 | Select an incomplete file or one with a reference to a missing source document. | The assistant identifies the missing element and keeps the imported project unavailable pending verification. |
| R8, shared failure criterion | Interrupt the process after restoration completes and before the assistant confirms the result, then retry the same request. | The assistant retrieves the restored project and confirms its availability. One imported project exists for that request. |

The [requirements traceability matrix](../traceability.md) is the reference for
tracking verification evidence.
