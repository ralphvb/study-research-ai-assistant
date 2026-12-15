# UC-07. Create a Working Document

## Scope and level

- **Scope** — Study and Research AI Assistant.
- **Level** — User goal.

## Actors and interests

- **Primary actor** — The user wants a working document in the project with the requested initial content, so they can reopen it and continue developing it.

## Trigger

The user explicitly asks to create a new working document in the project.

## Preconditions

The request is made in a conversation within an existing project.

## Guarantees

- **Minimum guarantee** — The assistant preserves existing documents and drafts already available in the conversation. If creation is incomplete, it reports what was prepared or saved and what remains pending.
- **Success guarantee** — The project contains a new saved working document with the requested initial content and applicable presentation settings. The user can open it and continue working on it.

## Main success scenario

1. The user asks to create a working document and indicates what it should
   contain. They can select a draft from the conversation or describe the
   content they want.
2. The assistant identifies the project, the content to use, and the applicable
   instructions for the document's structure or presentation.
3. The assistant prepares the initial content. If the user selected an earlier
   draft, the assistant uses that text and applies any changes requested for
   the new document.
4. The assistant saves the new working document in the project with its
   content, sections, and applicable presentation settings.
5. The assistant verifies that the saved document can be opened and confirms
   its availability to the user.

## Extensions

| Step | Condition | Response and continuation |
| --- | --- | --- |
| 2a | Several drafts could match the request, or essential information about the initial content is missing. | The assistant asks a specific question, such as which draft to use. Once the user clarifies, return to step 2. |
| 2b | It is unclear whether the user wants a new document or an edit to an existing one. | The assistant asks which result the user wants. Continue in UC-07 to create a new document, or use UC-08 to edit an existing one. |
| 3a | Preparation of the initial content is interrupted. | The assistant reports which material is available and what still needs to be prepared to complete creation. |
| 4a or 5a | Saving fails or the assistant cannot confirm that the document can be opened. | The assistant reports what it could verify. If the user retries the same request, the assistant checks whether the document was saved and recovers the existing result or completes the pending creation without creating a duplicate. |

## References and planned checks

[UC-06](uc-06-draft-text-in-conversation.md) can supply a conversational draft
as the initial content. UC-08 covers later edits to the saved document, UC-09
covers saving a version on request, and UC-10 covers obtaining a copy in a
delivery format. Presentation settings supplied during creation are retained
with the working document for later use.

- [R6. Draft, create, edit, and save document versions](../functional-specification.md#r6-draft-create-edit-and-save-document-versions) requires the requested content to be available in a new project document when the user asks to create one.
- [Draft, edit, version, and deliver a document](../../design/components-and-interfaces.md#6-draft-edit-version-and-deliver-a-document) describes creating a working document with the requested content and applicable presentation settings.
- [Working documents and delivery formats](../../design/architecture.md#6-working-documents-and-delivery-formats) describes the content, sections, and presentation settings retained by the project.
- [Consistency of records and files](../../design/architecture.md#5-consistency-of-records-and-files) describes verification before confirming availability and recovery on retry.

### Planned checks

| Requirement | Scenario | Expected observation |
| --- | --- | --- |
| R6 | Ask to create a working document with content described in the same request. | The user can open the new project document and find the requested content. |
| R6 | Select one of two conversational drafts and ask to create a document from it. | The new document contains the selected draft, and both drafts remain available in the conversation history. |
| R6 | Provide presentation settings in the same request as document creation. | The working document is saved with the requested content and presentation settings. |
| R6, handoff to UC-08 | Make a request that could mean either creating a document or changing an existing working document. | The assistant clarifies which outcome the user wants before applying changes. |
| R6, shared failure criterion | Interrupt the operation after the document is saved and before its availability is confirmed, then retry the same request. | The assistant retrieves the saved document and confirms its availability. One document exists for the request. |

The [requirements traceability matrix](../traceability.md) is the reference for
tracking verification evidence.
