# Use-Case Catalog

These use cases describe what a user can accomplish with the Study and Research
AI Assistant in a local academic workspace. Each specification describes the
user's goal, the expected outcome, alternative scenarios, and planned checks.

The [functional specification](./functional-specification.md) defines
requirements R1–R8. The [requirements traceability matrix](./traceability.md)
connects those requirements to the design and planned verification.

## Use cases

| ID | Use case | User goal and observable outcome | Requirements |
| --- | --- | --- | --- |
| UC-01 | [Create an Academic Project](use-cases/uc-01-create-an-academic-project.md) | Open a saved project with a verified academic purpose and, when applicable, an admitted initial document. | [R1](./functional-specification.md#r1-create-an-academic-project), [R2](./functional-specification.md#r2-evaluate-and-incorporate-relevant-documents) for the initial document |
| UC-02 | [Incorporate a Source Document](use-cases/uc-02-incorporate-a-source-document.md) | Submit one PDF or Word document in a project conversation. The assistant explains the relevance decision or asks for more context. An admitted document becomes available after saving. | [R2](./functional-specification.md#r2-evaluate-and-incorporate-relevant-documents) |
| UC-03 | [Work Through a Reading](use-cases/uc-03-work-through-a-reading.md) | Receive an explanation of one incorporated document with references to the passages examined. Saved results let the user resume at the first pending part. | [R3](./functional-specification.md#r3-help-the-user-understand-a-reading), [R4](./functional-specification.md#r4-save-and-resume-project-work) for resuming |
| UC-04 | [Retrieve and Continue Project Work](use-cases/uc-04-retrieve-and-continue-project-work.md) | Retrieve a saved result with its provenance or continue an activity from its saved point, including comparisons that draw on saved analyses in the same project. | [R4](./functional-specification.md#r4-save-and-resume-project-work) |
| UC-05 | [Investigate an Open Question](use-cases/uc-05-investigate-an-open-question.md) | Decide whether to research a gap or inconsistency. Review the sources and findings, then decide whether to adopt a contribution and add its bibliographic reference. | [R5](./functional-specification.md#r5-investigate-an-open-question-using-external-sources) |
| UC-06 | [Draft Text in Conversation](use-cases/uc-06-draft-text-in-conversation.md) | Receive and review proposed text in the conversation. | [R6](./functional-specification.md#r6-draft-create-edit-and-save-document-versions) |
| UC-07 | [Create a Working Document](use-cases/uc-07-create-a-working-document.md) | Open a new working document in the project with the requested initial content. | [R6](./functional-specification.md#r6-draft-create-edit-and-save-document-versions) |
| UC-08 | [Edit a Working Document](use-cases/uc-08-edit-a-working-document.md) | Update the specified content or presentation settings of a working document while preserving content outside the requested scope. | [R6](./functional-specification.md#r6-draft-create-edit-and-save-document-versions), [R7](./functional-specification.md#r7-format-and-deliver-a-document-copy) for presentation changes |
| UC-09 | [Save a Document Version](use-cases/uc-09-save-a-document-version.md) | Save a retrievable version with the document content and presentation settings captured for that request. | [R6](./functional-specification.md#r6-draft-create-edit-and-save-document-versions) |
| UC-10 | [Format and Obtain a Document Copy](use-cases/uc-10-format-and-obtain-a-document-copy.md) | Obtain a file from the current working document or a saved version using the applicable presentation rules and delivery format. | [R7](./functional-specification.md#r7-format-and-deliver-a-document-copy) |
| UC-11 | [Export a Project](use-cases/uc-11-export-a-project.md) | Obtain one importable file with the project's records and documents from the same saved point. | [R8](./functional-specification.md#r8-transfer-a-saved-project-through-the-interface) |
| UC-12 | [Import a Project](use-cases/uc-12-import-a-project.md) | Open an exported project in a compatible installation and resume its saved work. If the project already exists there, open the import as an independent copy. | [R8](./functional-specification.md#r8-transfer-a-saved-project-through-the-interface) |

## Related workflows

- UC-01 and UC-02 use the same relevance rules for initial and later attachments.
  Once a document is saved, a separate user instruction starts UC-03. UC-04 can
  recover the saved reading results for later use.
- The search used by UC-01 and UC-02 supports an admission decision under R2.
  UC-05 applies R5 when a gap or inconsistency in the work calls for research.
- When the user requests an edit and a version together, UC-08 saves the edit
  before UC-09 captures the resulting state. UC-10 can deliver a copy of that
  version or the current working document.
- The file produced by UC-11 is the input to UC-12. The destination installation
  restores the saved work and uses its own configuration to continue it.
