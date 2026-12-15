# UC-09. Save a Document Version

## Scope and level

- **Scope** — Study and Research AI Assistant.
- **Level** — User goal.

## Actors and interests

- **Primary actor** — The user wants to preserve a document state that they can retrieve later as they continue editing the content or changing the presentation of the current working document.

## Trigger

The user explicitly asks to save a version of a working document.

## Preconditions

The project contains the working document for which the user requests a version.

## Guarantees

- **Minimum guarantee** — The assistant preserves the current working document, saved edits, and existing versions. If saving the new version fails after its state has been captured, the assistant retains that capture for a retry of the same request and reports what remains pending.
- **Success guarantee** — The user can retrieve the saved version with its association to the working document and with the content and presentation settings captured for the request.

## Main success scenario

1. The user asks to save a version of a working document.
2. The assistant identifies the document and the current state that corresponds
   to the request. If the request also includes an edit, the assistant uses
   the resulting state after UC-08 saves the edit.
3. Before attempting to save the version, the assistant captures the content
   and presentation settings of that state and associates the capture with the
   request.
4. The assistant saves the version from the captured state and associates it
   with the working document.
5. The assistant verifies that the version can be retrieved and confirms which
   version was saved. The user can continue editing the working document and
   later retrieve the version with its original content and presentation
   settings.

## Extensions

| Step | Condition | Response and continuation |
| --- | --- | --- |
| 2a | Several documents could match, or it is unclear whether the user wants to retry a pending request or save a new version. | The assistant asks the user to identify the document or clarify which request to carry out before continuing. |
| 2b | The request includes an edit that has yet to be saved. | The edit follows UC-08. Saving the version remains pending until the assistant can capture the state after the edit. |
| 4a | Saving the version fails after the state is captured. | The assistant reports that the version remains pending and retains the capture. If the user retries the same request, the assistant saves the version with the content and presentation settings originally captured, even if the working document has changed. |
| 4b or 5a | The operation is interrupted and it is unclear whether the version was saved. | On retry of the same request, the assistant checks for an existing saved version for that request. If the version exists, it confirms that result. If the version remains pending, it completes the save from the original capture. |
| After 4a | The user explicitly requests a new version while an earlier request remains pending. | The assistant captures the current state for the new request. The original capture remains available for retrying the pending request. |

## References and planned checks

[UC-08](uc-08-edit-a-working-document.md) saves an edit in the current working
document. If the user requests both an edit and a version, versioning starts
after the edit is saved. When the edit succeeds and saving the version fails,
the assistant reports that the edit is available in the working document and
that the version remains pending. UC-10 covers obtaining a copy of a saved
version in the requested delivery format.

- [R6. Draft, create, edit, and save document versions](../functional-specification.md#r6-draft-create-edit-and-save-document-versions) governs explicit version requests, capture after an edit, and the state used on retry.
- [Draft, edit, version, and deliver a document](../../design/components-and-interfaces.md#6-draft-edit-version-and-deliver-a-document) describes retaining the captured state associated with a version request and reporting edit and version outcomes separately.
- [Working documents and delivery formats](../../design/architecture.md#6-working-documents-and-delivery-formats) describes how a saved version preserves the document's content and presentation settings.
- [Consistency of records and files](../../design/architecture.md#5-consistency-of-records-and-files) describes verification on retry and preservation of successful outcomes when another part of the request fails.

### Planned checks

| Requirement | Scenario | Expected observation |
| --- | --- | --- |
| R6, handoff from UC-08 | Request an edit and a saved version in the same request. | The version contains the state saved after the edit. If saving the version fails, the edit remains available in the current working document. |
| R6 | Saving a version fails after edit 5. Save edit 6, change the presentation settings, and retry the original version request. | The recovered version contains the content and presentation settings captured after edit 5. The working document retains edit 6 and the new presentation settings. |
| R6 | With the earlier request still pending, ask for a new version of the current working document after edit 6 and the presentation change. | The new request captures edit 6 and the current presentation settings. The earlier request retains its own captured state for a retry. |
| R6, shared failure criterion | Interrupt the operation after saving the version and before confirming the result, then retry the same request. | The assistant retrieves and confirms the saved version. A single version exists for that request. |
| R6 | Make 17 edits and request versions after edits 5, 9, and 15. | The user can retrieve the three requested versions and open the working document with edit 17. |

The [requirements traceability matrix](../traceability.md) is the reference for
tracking verification evidence.
