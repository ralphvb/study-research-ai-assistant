# UC-08. Edit a Working Document

## Scope and level

- **Scope** — Study and Research AI Assistant.
- **Level** — User goal.

## Actors and interests

- **Primary actor** — The user wants to change part of a working document or adapt its presentation while preserving existing work outside the requested scope.

## Trigger

The user asks to apply a content or presentation change to an existing
working document.

## Preconditions

The project contains the working document to be edited.

## Guarantees

- **Minimum guarantee** — The assistant preserves content outside the requested scope. If an operation fails, it reports which changes it verified and which remain pending.
- **Success guarantee** — The user can open the current working document with the requested change applied. A presentation-only change preserves the content already developed.

## Main success scenario

1. The user requests a change to part of a working document, such as replacing
   the justification section with text they have reviewed in the conversation.
2. The assistant identifies the document, the section or passage to update, and
   the requested change.
3. The assistant applies the change within the requested scope and preserves
   the remaining content and unaffected presentation settings.
4. The assistant saves the edit in the current working document and verifies
   that the change was recorded.
5. The assistant confirms what was updated and that the edited document is
   available.

## Extensions

| Step | Condition | Response and continuation |
| --- | --- | --- |
| 2a | The document, section, or requested change is ambiguous. | The assistant asks for the specific clarification it needs, such as which of two documents to update. Once the user clarifies, return to step 2. |
| 3a | The user supplies new presentation instructions or a template for a document that already contains developed content. | The assistant updates the applicable presentation settings, preserves the content, and proceeds to save the current working document. |
| 3b | The instructions or template define only some aspects of the presentation. | The assistant identifies the open aspects and asks whether to apply the current edition of APA to those aspects or leave them unspecified. It applies the supplied instructions and the user's decision. |
| 4a or 5a | Saving fails or the assistant cannot confirm that the edit was recorded. | The assistant reports what it could verify and what remains pending. On retry of the same request, it checks the saved state and completes any pending change without applying an already recorded edit twice. |
| After step 5 | The user requested an edit and a saved version in the same request. | Once the edit is saved, UC-09 captures the resulting document state, including its content and presentation settings. If saving the version fails, the assistant preserves the saved edit and reports the two outcomes separately. |

## References and planned checks

[UC-06](uc-06-draft-text-in-conversation.md) covers a request to propose an edit
in conversation. This case applies a requested change to the current working
document. UC-09 saves a version on explicit request, and UC-10 generates and
delivers a copy in the requested format.

- [R6. Draft, create, edit, and save document versions](../functional-specification.md#r6-draft-create-edit-and-save-document-versions) governs scoped edits to the current working document and the order of editing and saving a version.
- [R7. Format and deliver a document copy](../functional-specification.md#r7-format-and-deliver-a-document-copy) governs presentation instructions and preservation of developed content when applying a later template.
- [Draft, edit, version, and deliver a document](../../design/components-and-interfaces.md#6-draft-edit-version-and-deliver-a-document) describes how edits, presentation settings, and version requests are handled.
- [Working documents and delivery formats](../../design/architecture.md#6-working-documents-and-delivery-formats) describes how the project retains content, sections, and presentation settings.
- [Consistency of records and files](../../design/architecture.md#5-consistency-of-records-and-files) describes verification on retry and separate reporting of the edit and version outcomes.

### Planned checks

| Requirement | Scenario | Expected observation |
| --- | --- | --- |
| R6 | Ask to rewrite only the justification section of a working document. | The justification is updated and the remaining sections retain their content. |
| R6 | Ask to change “the introduction” when two documents match the request. | The assistant asks which document to edit before applying a change. |
| R7 | Supply an institutional template after developing the document content. | The working document adopts the template's presentation settings and retains its content. |
| R7 | Supply a template that sets the margins and leaves citation rules unspecified. | The assistant identifies citation rules as an open aspect and asks whether to apply APA or leave it unspecified. |
| R6, shared failure criterion | Interrupt an edit that adds a paragraph after it has been saved and before the assistant confirms it, then retry the same request. | The assistant detects and confirms the saved edit. The added paragraph appears once. |
| R6, handoff to UC-09 | Ask to edit a section and save a version. | The version captures the document after the edit. If saving the version fails, the edited section remains available in the current working document. |

The [requirements traceability matrix](../traceability.md) is the reference for
tracking verification evidence.
