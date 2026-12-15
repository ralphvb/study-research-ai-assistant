# Working Documents and Versions — Logical Entity–Relationship Diagram

A working document holds the current content and presentation settings for a
project document. A version request captures the selected state before
attempting to save a version. The saved version refers to that capture, so it
can be retrieved after the working document changes.

## Document ownership and version capture

```mermaid
erDiagram
    direction TB

    Project ||..o{ WorkingDocument : contains
    WorkingDocument ||..o{ VersionRequest : receives
    WorkingDocument ||..o{ DocumentSnapshot : "has captured states"
    VersionRequest |o..o| DocumentSnapshot : captures
    DocumentSnapshot ||..o| SavedVersion : supports

    Project {
        id project_id PK
    }

    WorkingDocument {
        id working_document_id PK
        id project_id FK
        string title "optional"
        sections current_sections "ordered content"
        settings current_presentation_settings "when available"
    }

    VersionRequest {
        id version_request_id PK
        id working_document_id FK
        string request_status
        id snapshot_id FK, UK "optional before capture"
    }

    DocumentSnapshot {
        id snapshot_id PK
        id working_document_id FK
        sections captured_sections "ordered content"
        settings captured_presentation_settings "when available"
        datetime captured_at
    }

    SavedVersion {
        id saved_version_id PK
        id snapshot_id FK, UK
        datetime saved_at
    }
```

`Project` uses the identifier defined in the
[project work and sources model](project-work-and-sources-er-diagram.md).
A project can contain multiple working documents. Each document belongs to one
project and can have multiple version requests and snapshots.

A version request can await capture while a preceding edit is being saved.
When capture completes, the request and its snapshot must refer to the same
working document. Each snapshot can support at most one saved version, and
each saved version refers to exactly one snapshot.

The request retains its link to the original snapshot for retries. The saved
version also links directly to its snapshot, so an imported version can retain
its captured state independently of the original request record.
`captured_at` records when the state was captured. `saved_at` records when the
version was saved.

## Creating, editing, versioning, and delivering a document

- [UC-07](../../../requirements/use-cases/uc-07-create-a-working-document.md)
  creates a working document with its initial sections and applicable
  presentation settings.
- [UC-08](../../../requirements/use-cases/uc-08-edit-a-working-document.md)
  updates the current working document. When the user requests an edit and a
  version together, the assistant saves the edit before capturing the resulting
  state.
- [UC-09](../../../requirements/use-cases/uc-09-save-a-document-version.md)
  captures the ordered content and applicable presentation settings for an
  explicit version request. The same request uses the original snapshot on
  retry. A new request captures the state selected for that request.
- [UC-10](../../../requirements/use-cases/uc-10-format-and-obtain-a-document-copy.md)
  generates a copy from the current working document or a saved version's
  snapshot. Presentation instructions supplied for the copy apply during
  delivery. A request to save a presentation change to the working document
  follows UC-08.

## Recovery scenario

A version request after edit 5 captures that state, but saving the version
fails. The user then saves edit 6 and applies a new template. Retrying the
original request saves a version of edit 5 with its captured presentation
settings. Requesting a new version captures edit 6 with the new template.
Either saved version can be selected for delivery.
