# UC-10. Format and Obtain a Document Copy

## Scope and level

- **Scope** — Study and Research AI Assistant.
- **Level** — User goal.

## Actors and interests

- **Primary actor** — The user wants a file from the selected state of a document, with the applicable presentation settings and in the required format.

## Trigger

The user requests a copy of the current working document or of a saved version.

## Preconditions

The project contains the working document or saved version requested for delivery.

## Guarantees

- **Minimum guarantee** — The assistant preserves the content and presentation settings of the selected state. If delivery fails, it reports what remains pending and keeps that state available.
- **Success guarantee** — The user receives a copy of the selected state with the applicable presentation settings. The assistant identifies the source state and the format delivered.

## Main success scenario

1. The user requests a copy of a document in the project.
2. The assistant identifies the document and selects the requested state, either
   the current working document or a saved version.
3. The assistant determines the applicable presentation settings from the
   selected state and the user's instructions for the copy. If the selected
   state has no specific presentation settings and the user supplies none, the
   assistant applies the edition of APA current at the time of formatting.
4. The assistant generates an editable DOCX as the default format and verifies
   that the file is available for delivery.
5. The assistant delivers the copy and identifies the source state and the file
   format.

## Extensions

| Step | Condition | Response and continuation |
| --- | --- | --- |
| 2a | The source document or version is ambiguous. | The assistant asks the user to identify the document or version and returns to step 2 after clarification. |
| 3a | The user provides presentation instructions or a template for the copy. | The assistant applies those instructions when generating the file. If the user also asks to save the presentation change to the current working document, that update follows UC-08. |
| 3b | The template or instructions leave some aspects of the presentation open and the user has yet to decide how to handle them. | The assistant identifies the open aspects and asks whether to apply the current APA rules or leave them unspecified. It applies that decision to the copy. |
| 4a | The user explicitly requests a PDF. | The assistant generates a PDF from the selected state and delivers it in that format. |
| 4b | DOCX generation fails and DOC output is available. | The assistant generates and delivers a DOC file from the same selected state and identifies the format used. |
| 4c | Generation of the requested PDF fails, or DOCX generation fails and a DOC file cannot be delivered. | The assistant reports the failure and keeps the selected state available for a retry. |

## References and planned checks

[UC-08](uc-08-edit-a-working-document.md) updates the current working document
and its presentation settings. [UC-09](uc-09-save-a-document-version.md)
preserves the content and presentation settings captured for each saved version.
Presentation instructions supplied for a copy apply to the generated file. A
saved version retains its own presentation settings after the working document
adopts different settings.

- [R7. Format and deliver a document copy](../functional-specification.md#r7-format-and-deliver-a-document-copy) governs the source state, presentation rules, and delivery formats.
- [Draft, edit, version, and deliver a document](../../design/components-and-interfaces.md#6-draft-edit-version-and-deliver-a-document) describes how the selected state's content and presentation settings are used for delivery.
- [Working documents and delivery formats](../../design/architecture.md#6-working-documents-and-delivery-formats) describes generating a copy from the current working document or a selected version with its captured presentation settings.

### Planned checks

| Requirement | Scenario | Expected observation |
| --- | --- | --- |
| R7 | Request a copy of the current working document without specifying a format or presentation instructions when the document has no specific presentation settings. | The assistant delivers an editable DOCX using the edition of APA current at the time of formatting. |
| R7, UC-08 and UC-09 | Request a copy of a version saved with APA after applying an institutional template to the current working document. | The copy uses the selected version's content and presentation settings. A later copy of the current working document uses the institutional template. |
| R7 | Explicitly request a PDF of a saved version. | The assistant delivers a PDF with the content and presentation settings of the selected version. |
| R7 | Supply a template for the copy that sets margins and leaves citation rules open. | The assistant asks whether to apply APA to citations or leave them unspecified and generates the copy according to the user's decision. |
| R7 | Cause DOCX generation to fail when DOC output is available. | The assistant delivers a DOC file from the same state and identifies the format. |
| R7 | Cause generation of a requested PDF to fail. | The assistant reports that PDF delivery remains pending. The current working document or selected saved version remains available. |

The [requirements traceability matrix](../traceability.md) is the reference for
tracking verification evidence.
