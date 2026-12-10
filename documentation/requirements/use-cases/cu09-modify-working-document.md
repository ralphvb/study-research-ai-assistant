# CU09 — Modify a working document

**Project:** Study and Research AI Assistant — S&R AI Assistant  
**Document type:** Use Case Specification  
**Functional status:** Approved; functional baseline dated 9 December 2026.  
**Editorial status:** Final English version of the Spanish specification approved during review.  
**Implementation and verification status:** Not assessed by this specification. Acceptance criteria are specified, not executed.  
**Shared rules:** [Shared functional baseline and decisions](shared-baseline.md).

## 1. Goal in Context

The user wants to continue, extend, correct or reorganize the content of an existing editable document.

The system identifies the document, starting version and requested scope. It applies changes, reviews their supporting evidence and effects, and saves a new version while preserving earlier versions and content outside the modification.

Work may progress through partial drafts without waiting to complete a section.

## 2. Scope and Level

| Field | Definition |
|---|---|
| Scope | S&R AI Assistant as a whole system, viewed through its interaction with the user. |
| Level | User goal. |
| Start | A conversational instruction to modify an existing editable. |
| Successful boundary | Changes saved as a new version, with earlier versions retained, content outside the scope preserved and the result communicated. |

Creating a document belongs to [CU08](cu08-create-working-document.md). Applying presentation instructions belongs to [CU10](cu10-apply-presentation-instructions.md). Obtaining output files belongs to [CU11](cu11-obtain-document-outputs.md).

One request may coordinate these use cases when their operations are included.

## 3. Primary Actor and Stakeholders and Interests

**Primary actor:** the user developing a study or research project.

| Stakeholder | Protected interests |
|---|---|
| User | Apply requested changes to the correct version; preserve other work and earlier versions; know effects and pending work; distinguish suggestions from actually applied modifications and recover after failures. |

## 4. Preconditions

- The working document and starting version are identified.

If the document, version or scope is ambiguous, clarify it before applying the affected changes.

Neither the document nor the section needs to be complete.

## 5. Trigger

The user submits a modification instruction through conversation, directly or within a larger task.

A request for suggestions does not by itself request their incorporation into the document.

## 6. Input Summary

| Input | Condition |
|---|---|
| Modification instructions | Define the change and its scope. |
| Document and starting version | Identify the content to work on. |
| Relevant context | Supplies development, decisions and applicable restrictions. |
| Available sources and understandings | Used when modification requires supporting evidence or contrast. |

The user does not need to specify the next version number.

## 7. Minimal Guarantees

- Content outside the requested scope is preserved.
- Earlier versions are retained until individually removed.
- A conversational proposal is distinguished from an applied change.
- Failure does not replace the available version with an incomplete version.
- Effects on other sections are identified without automatically modifying content outside the request.
- The new version does not automatically inherit understanding, coverage or references as if its content had already been read.
- Incomplete corrections are communicated with their actual scope.
- Cancellation preserves validly saved results and prevents new actions or late changes.

## 8. Success Guarantees and Output Summary

On successful modification:

- Changes are saved as a new version.
- The new version becomes current after saving completes correctly.
- Earlier versions remain recoverable until individually removed.
- Content outside the modification scope is preserved.
- The continuation point is updated.
- Changes and remaining work are reported.

A **successfully saved partial draft** may constitute valid progress. It differs from a failed modification whose incomplete result must not replace the latest available version.

## 9. Main Success Scenario

1. The system identifies the document, starting version and modification scope.
2. It retrieves that version's content and the necessary context.
3. It consults or researches when required by the requested change.
4. It applies changes and preserves content outside the scope.
5. It reviews coherence, supporting evidence and effects on other sections through CU13.
6. It saves the new version and updates the continuation point.
7. It communicates applied changes and relevant pending work.

## 10. Extensions and Alternative Flows and Failures

| ID and origin | Condition and response | Continuation or outcome |
|---|---|---|
| A01 — Steps 1–6 | The user gives a clear instruction, for example: “Incorporate this section.” | Perform the modification included in the instruction without another formal approval for every internal operation. Continue with review, saving and communication. |
| A02 — Steps 1–4 | The user requests suggestions or a proposed change. | Respond in conversation without automatically modifying the editable. Incorporation takes place when included in the request. |
| A03 — Steps 4–5 | Changing an objective or content affects other sections. | Identify dependencies and modify what the request includes without changing the project's direction. Identify effects requiring additional work outside that scope. |
| A04 — Steps 4–6 | Development remains partial. | Retain the draft and pending work without waiting to complete the section. If successfully saved, report progress as partial. |
| A05 — Steps 6–7 | Saving fails. | Preserve the latest correctly persisted version and communicate the failure. Do not replace the available version with an incomplete one or report successful saving. |
| A06 — Step 6 | A new version containing modified content is generated. | Preserve the provenance of earlier readings and references. Do not automatically attribute their coverage to the new version or present it as already understood. |
| A07 — Steps 3–7 | The user cancels the task. | Stop new actions and prevent late edits. Preserve validly saved progress and, before resumption, check completed effects and relevant changes under D07. |
| A08 — Steps 5–7 | A correction is applied under D04, but its application or saving remains incomplete. | Communicate what was corrected, what was saved and what remains pending. Do not present the update as completed or reuse a claim pending review as confirmed. |

## 11. Business Rules and Related Use Cases

- A clear modification instruction authorizes the changes it includes.
- A request for suggestions does not automatically authorize their application.
- Refining objectives, arguments or sections within the purpose does not replace the project purpose.
- Affected dependencies are reviewed while respecting the requested scope.
- The assistant manages versions.
- Readings and references retain their link to the version actually consulted.
- D04 governs incomplete corrections and claims pending review.
- D07 governs cancellation and resumption.
- CU08 creates the document; CU10 applies presentation; [CU13](cu13-review-and-correct-results.md) reviews and corrects results.
- [CU12](cu12-remove-file-or-version.md) removes files or versions through individual identification and confirmation.
- [CU04](cu04-consult-document-content.md)/[CU05](cu05-understand-document.md) and [CU07](cu07-research-external-sources.md) provide consultation, understanding and research when necessary.

**UML extension points:** none have been defined for this use case. The relationships above do not automatically declare `include` or `extend`.

## 12. Special Requirements and Technology and Data Variations

The use case covers extension, correction, continuation and reorganization of editables, including partial drafts.

The operation must preserve work outside its scope and keep earlier versions recoverable.

Recoverable version frequency versus incremental saves, change comparison, and reference migration or invalidation remain to be defined. This specification does not require every internal operation to generate an independent version.

## 13. Acceptance Criteria

| ID | Criterion |
|---|---|
| AC09.1 | Working on the justification preserves the theoretical framework when it is outside the changes. |
| AC09.2 | A saved modification keeps the earlier version recoverable until individually removed. |
| AC09.3 | A conversational proposal is distinguished from an applied change. |
| AC09.4 | The system reports what changed and what remains incomplete. |
| AC09.5 | A failed modification does not replace the available version with an incomplete one. |

The justification and theoretical framework are validation examples; preservation of content outside the scope also applies to other documents.

## 14. Traceability and Open Issues

| Reference | Relationship |
|---|---|
| [Shared rules, sections 3–6](shared-baseline.md#3-document-formats-development-and-presentation) | Working documents, versions, continuity and content control. |
| [D04](shared-baseline.md#7-approved-functional-decisions-d01d08) | Incomplete correction and communication of actual scope. |
| [D07](shared-baseline.md#7-approved-functional-decisions-d01d08) | Cancellation and resumption. |
| [E05](shared-baseline.md#9-cross-case-consistency-scenarios) | Retention and continuation of incomplete progress. |
| [E09](shared-baseline.md#9-cross-case-consistency-scenarios) | Error correction and dependency review. |
| [P06](shared-baseline.md#8-pending-definitions) | Saving, states and technical recovery. |
| [P07](shared-baseline.md#8-pending-definitions) | Version frequency and reference handling. |
| [P11](shared-baseline.md#8-pending-definitions) | Quality, effect review and change verification. |

