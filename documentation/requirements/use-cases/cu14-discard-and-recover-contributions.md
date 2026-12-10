# CU14 — Discard and recover project contributions

**Project:** Study and Research AI Assistant — S&R AI Assistant  
**Document type:** Use Case Specification  
**Functional status:** Approved; functional baseline dated 9 December 2026.  
**Editorial status:** Final English version of the Spanish specification approved during review.  
**Implementation and verification status:** Not assessed by this specification. Acceptance criteria are specified, not executed.  
**Shared rules:** [Shared functional baseline and decisions](shared-baseline.md).

## 1. Goal in Context

The user wants to exclude a specific contribution from active development without losing it and retain the ability to consult or recover it later.

Discarding excludes that content from automatic selection as a current foundation. It does not imply declaring it false or deleting files, documents or history.

Explicit recovery allows reintegration into active work when compatible with subsequent decisions, corrections and doubts.

## 2. Scope and Level

| Field | Definition |
|---|---|
| Scope | S&R AI Assistant as a whole system, viewed through its interaction with the user. |
| Level | User goal. |
| Start | A request to discard, consult discarded content or recover a contribution. |
| Successful boundary | The action is performed with content and provenance retained, actual state communicated, and corrections and doubts respected. |

File removal belongs to [CU12](cu12-remove-file-or-version.md), and result correction to [CU13](cu13-review-and-correct-results.md).

Discarding or recovering a contribution does not automatically modify documents that used it. Documentary changes follow [CU09](cu09-modify-working-document.md) when included in the request.

## 3. Primary Actor and Stakeholders and Interests

**Primary actor:** the user developing a study or research project.

| Stakeholder | Protected interests |
|---|---|
| User | Control what contributes to active work; retain content and provenance; consult without reactivation; recover without reversing corrections; know effects on documents and avoid cascading discards. |

## 4. Preconditions

- The project and specific contribution are identified.

Ambiguity about content or action is clarified before changing its state.

The contribution need not correspond to an independent file.

## 5. Trigger

The user requests one of these actions:

- Discard a contribution.
- Consult a discarded contribution.
- Recover a discarded contribution.

Each action retains its specific effects and requirements.

## 6. Input Summary

| Input | Condition |
|---|---|
| Specific contribution | Identifies the affected content. |
| Requested action | Discard, consult or recover. |
| Action scope | Defines which content is excluded, consulted or recovered. |
| Discard confirmation | Required before applying discard. |
| Explicit recovery request | Sufficiently clear; does not require a second equivalent confirmation. |

## 7. Minimal Guarantees

- Discard is not applied without confirmation.
- Content and provenance are retained.
- Discard does not imply falsehood.
- Files, documents and history are not deleted.
- Exclusion applies to identified content without globally banning a concept or cascading discard to related content.
- Consultation does not reactivate the contribution.
- Reopening the project or generating a summary does not silently reverse discard.
- Recovery does not restore an earlier error as confirmed knowledge or erase pending doubts.
- Discard or recovery does not automatically modify documents.
- Failure preserves content and is communicated according to actual state.

## 8. Success Guarantees and Output Summary

| Action | Successful outcome |
|---|---|
| Discard | Contribution retained with provenance and discarded status, excluded from automatic selection as a current foundation. |
| Consult | Contribution presented with discarded status without reactivation. |
| Recover | Active-work availability restored through a compatible explicit request, respecting corrections and doubts. |

If a state change fails, preserve content and report what occurred. An inconsistent operation is not presented as successful.

## 9. Main Success Scenarios

Three flows are retained because their effects and confirmation requirements differ.

### 9.1 Discard a contribution

1. The system identifies the specific contribution.
2. It shows what will be excluded and its known relationships to developed content.
3. It requests confirmation.
4. After confirmation, it marks the contribution discarded while retaining content and provenance.
5. It updates continuity so the contribution is not automatically selected as a current foundation.
6. It communicates the result and keeps subsequent consultation and recovery available.

### 9.2 Consult a discarded contribution

1. The system identifies the requested discarded contribution.
2. It presents the contribution with its status.
3. It preserves discard; consultation does not reactivate the contribution.

### 9.3 Recover a contribution

1. The system identifies the contribution from a sufficiently clear explicit recovery request.
2. It checks its relationship to subsequent decisions, corrections and doubts.
3. It clarifies conflicts or ambiguity and reintegrates the contribution when compatible. Clear recovery does not require another confirmation.
4. It communicates the actual active-work state, retaining provenance and pending uncertainty.

## 10. Extensions and Alternative Flows and Failures

| ID and origin | Condition and response | Continuation or outcome |
|---|---|---|
| A01 — Steps 9.1.3–4 | The user cancels or does not confirm discard. | Do not apply the change. The contribution retains its previous state. |
| A02 — Steps 9.1.2–6 | The contribution is valid but does not contribute to current development. | Allow discard without declaring it false or permanently deleting files, history, documents or knowledge. |
| A03 — Steps 9.1.2–6 | A document used the contribution. | Identify the relationship for a review decision. Do not automatically modify the document because of discard. |
| A04 — Steps 9.1.4–5 | The contribution is related to other content or shares a concept with it. | Limit exclusion to the identified content. Do not automatically extend discard or establish a global ban on the concept. |
| A05 — Steps 9.1.5–6 | The project is later reopened or a summary generated. | Preserve discarded status and prevent silent reactivation. |
| A06 — Steps 9.2.2–3 | The user consults the discarded contribution. | Show it as discarded without recovering it, under D08. |
| A07 — Steps 9.3.2–3 | Subsequent corrections or doubts relate to the contribution. | Identify those relationships and clarify necessary conflicts. Do not restore an error as confirmed, reverse corrections or erase pending doubts. |
| A08 — Steps 9.3.3–4 | Recovery relates to existing documents. | Restore active-work availability without modifying documents by itself. Changes included in the request follow CU09. |
| A09 — Steps 9.1.4–6 or 9.3.3–4 | State change fails or an inconsistency remains. | Preserve content, communicate actual state and resolve inconsistencies before reporting success, under D08. |

## 11. Business Rules and Related Use Cases

- Discard is reversible and requires confirmation.
- Consulting discarded content does not constitute recovery.
- A clear explicit recovery request does not require additional confirmation.
- Recovery respects subsequent decisions, corrections and doubts.
- D08 governs consultation, recovery and state-change failures.
- [CU02](cu02-open-and-resume-project.md) and [CU06](cu06-develop-project-through-conversation.md) respect active or discarded status during context retrieval and selection.
- CU13 corrects errors and retains their traceability.
- CU12 removes files individually.
- CU09 performs documentary changes included in the request.
- Permanent knowledge deletion is deferred and is not part of this use case.

**UML extension points:** none have been defined for this use case. The three flows and their relationships to other cases do not automatically declare `include` or `extend`.

## 12. Special Requirements and Technology and Data Variations

Context selection and summaries must respect contribution state and distinguish discard, correction and pending doubt.

Content and provenance must remain available for consultation and recovery.

State representation, context-selection mechanisms and failure recovery remain to be defined. This specification does not prescribe classes, tables or a specific memory architecture.

## 13. Acceptance Criteria

| ID | Criterion |
|---|---|
| AC14.1 | Discard preserves content and provenance after confirmation. |
| AC14.2 | Discarded content is no longer automatically selected as current knowledge. |
| AC14.3 | Contributions can be consulted and recovered without deleting documents or files. |
| AC14.4 | Relationships to already developed content are communicated. |
| AC14.5 | Reopening or summarizing does not undo discard. |
| AC14.6 | Consultation does not reactivate; explicit recovery respects subsequent corrections and doubts. |
| AC14.7 | Recovery does not modify documents by itself, and a failed state change is not reported as success. |

## 14. Traceability and Open Issues

| Reference | Relationship |
|---|---|
| [Shared rules, sections 5–6](shared-baseline.md#5-persistence-continuity-cancellation-and-resumption) | Continuity, context selection and content control. |
| [D08](shared-baseline.md#7-approved-functional-decisions-d01d08) | Consultation, recovery and failure handling. |
| [E13](shared-baseline.md#9-cross-case-consistency-scenarios) | Discard and reopen without automatic reactivation. |
| [P09/P10](shared-baseline.md#8-pending-definitions) | Persistence, work representation and context selection. |
| [P11](shared-baseline.md#8-pending-definitions) | Respect for corrections, doubts and review states. |

