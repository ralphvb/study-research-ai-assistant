# CU08 — Create a working document

**Project:** Study and Research AI Assistant — S&R AI Assistant  
**Document type:** Use Case Specification  
**Functional status:** Approved; functional baseline dated 9 December 2026.  
**Editorial status:** Final English version of the Spanish specification approved during review.  
**Implementation and verification status:** Not assessed by this specification. Acceptance criteria are specified, not executed.  
**Shared rules:** [Shared functional baseline and decisions](shared-baseline.md).

## 1. Goal in Context

The user wants to start an editable document to record and progressively develop project content.

The document may begin as an outline, partial draft or set of incomplete sections. An institutional template and final wording are not required.

The system retrieves relevant development, creates the editable, retains its provenance and saves the state needed for later continuation.

## 2. Scope and Level

| Field | Definition |
|---|---|
| Scope | S&R AI Assistant as a whole system, viewed through its interaction with the user. |
| Level | User goal. |
| Start | A clear document-creation request, directly or within a larger task. |
| Successful boundary | A document associated with the project, with its first version saved, provenance and continuation state. |

Continuing an existing editable belongs to [CU09](cu09-modify-working-document.md). Subsequently adapting its presentation belongs to [CU10](cu10-apply-presentation-instructions.md). Obtaining output files belongs to [CU11](cu11-obtain-document-outputs.md).

## 3. Primary Actor and Stakeholders and Interests

**Primary actor:** the user developing a study or research project.

| Stakeholder | Protected interests |
|---|---|
| User | Record progress without waiting to finish the research; create without a template; preserve source materials; recover the document after restart and distinguish drafts, proposals and final content. |

## 4. Preconditions

- The project is open.
- The intent to create a document is sufficiently identified.

A template, completed sections and a previous working document are not required.

If creation versus modification intent is ambiguous, clarify it before performing the operation.

## 5. Trigger

The user requests creation of an editable document, directly or as part of a larger task.

Exploratory conversation alone does not trigger file creation.

## 6. Input Summary

| Input | Condition |
|---|---|
| Creation instructions | Define the document's purpose and scope. |
| Relevant conversation and development | Supply content, decisions, proposals and pending work. |
| Related materials | Used when applicable and allow provenance identification. |
| Template or presentation instructions | Optional. |

The user does not need to provide complete content or a definitive structure.

## 7. Minimal Guarantees

- Absence of a template does not block creation.
- Arguments, references and completed sections are not invented to fill the document.
- Saving proposals or pending work does not turn them into final results.
- A derived document retains its origin relationship without overwriting the source material.
- Conversation without file-creation intent remains conversational development.
- Failures distinguish available progress from actually saved content.
- A saved first version is not reported if creation did not complete.
- Cancellation preserves validly saved results and prevents new actions or late changes.

## 8. Success Guarantees and Output Summary

On successful completion:

- An editable document associated with the project exists.
- Its first version is saved, even as a partial draft.
- Its provenance and relationship to source materials are retained when applicable.
- Pending work and the provisional nature of content remain identified.
- A work state supporting continuation through CU09 is retained.
- The saved document can be recovered after local closing and restarting.

Creation does not imply that research is complete or that an institutional format not yet available has been applied.

## 9. Main Success Scenario

1. The system identifies the document to create, its purpose and any origin relationship to other materials.
2. It retrieves relevant project development.
3. It uses an available applicable template or begins with a provisional structure.
4. It develops the initial outline, paragraphs or sections and identifies pending work.
5. It creates and saves the editable and records its provenance.
6. It retains work state for continuation through CU09 and communicates the actual creation outcome.

## 10. Extensions and Alternative Flows and Failures

| ID and origin | Condition and response | Continuation or outcome |
|---|---|---|
| A01 — Step 1 | Conversation is exploratory and does not express intent to create a file. | Retain development through CU06/CU02. Do not automatically create an editable for every discussion. |
| A02 — Step 1 | It is unclear whether the user wants a new document or modification of an existing one. | Request clarification. If creation is intended, resume step 1; if modification is intended, direct the request to CU09. |
| A03 — Steps 3–5 | No specific template is available. | Begin with a provisional structure and legible base presentation, with APA as the formatting direction. Continue creation without requiring an institutional file. |
| A04 — Steps 3–6 | A template or presentation instructions arrive after document creation. | Adapt existing development through CU10 when requested, preserving work and earlier versions. Do not restart the research. |
| A05 — Steps 4–5 | Content is incomplete. | Save the draft with its pending work without inventing arguments, references or completed sections. Continue to step 6. |
| A06 — Steps 5–6 | Generation or saving fails. | Preserve available progress and communicate what was not persisted. Before recovery or retry, check previous effects to avoid duplicates. Do not report a saved first version if it does not exist. |
| A07 — Steps 3–6 | The user cancels the task. | Stop new actions and prevent late changes, preserving validly saved effects. Before resumption, check completed work and relevant changes under D07. |

## 11. Business Rules and Related Use Cases

- A project may contain one or several documents according to its goal.
- An independent file is not automatically created for each section.
- A provisional editable may begin without a template or finished content.
- DOCX is the default editable format; DOC is a compatibility alternative.
- PDF is generated from an identified editable version; it is not the document directly modified.
- Saving a file does not automatically approve the proposals it contains.
- [CU06](cu06-develop-project-through-conversation.md) develops conversational content.
- CU09 continues or modifies the editable.
- CU10 applies presentation and later instructions.
- CU11 provides document outputs.
- [CU02](cu02-open-and-resume-project.md) recovers saved work.
- D07 governs cancellation and resumption.

**UML extension points:** none have been defined for this use case. The relationships above do not automatically declare `include` or `extend`.

## 12. Special Requirements and Technology and Data Variations

Documents may contain provisional structures, outlines, paragraphs or incomplete sections, with or without an applicable template.

Base presentation must be legible and follow the agreed APA direction. The specific edition and verifiable profile remain pending.

DOCX/DOC compatibility, presentation fidelity, and generation and recovery mechanisms require later definition. This specification does not select tools or guarantee unverified fidelity.

## 13. Acceptance Criteria

| ID | Criterion |
|---|---|
| AC08.1 | Creating a partial draft does not require a template or completed sections. |
| AC08.2 | A successfully saved document can be recovered after restart. |
| AC08.3 | A project supports one or several documents according to its goal; sections are not automatically split into files. |
| AC08.4 | A derived document retains its origin relationship without overwriting the source material. |
| AC08.5 | Pending work and proposals are not presented as final content merely because they were saved in a file. |

## 14. Traceability and Open Issues

| Reference | Relationship |
|---|---|
| [Shared rules, sections 3–5](shared-baseline.md#3-document-formats-development-and-presentation) | Formats, presentation, versions and continuity. |
| [D07](shared-baseline.md#7-approved-functional-decisions-d01d08) | Cancellation and resumption. |
| [E05](shared-baseline.md#9-cross-case-consistency-scenarios) | Retention and recovery of unfinished work. |
| [E07](shared-baseline.md#9-cross-case-consistency-scenarios) | Later adaptation to institutional formatting. |
| [P01/P11](shared-baseline.md#8-pending-definitions) | Presentation, APA edition and verifiable fidelity. |
| [P07](shared-baseline.md#8-pending-definitions) | Recoverable version frequency versus incremental saves. |
| [P13](shared-baseline.md#8-pending-definitions) | Compatibility and generation and conversion integrations. |

**Validation example:** the thesis proposal supplies context; a provisional editable accumulates progress; a later institutional template supports presentation adaptation. This does not require every project to contain three files of those types.

