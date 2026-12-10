# CU01 — Create a project

**Project:** Study and Research AI Assistant — S&R AI Assistant  
**Document type:** Use Case Specification  
**Functional status:** Approved; functional baseline dated 9 December 2026.  
**Editorial status:** Final English version of the Spanish specification approved during review.  
**Implementation and verification status:** Not assessed by this specification. Acceptance criteria are specified, not executed.  
**Shared rules:** [Shared functional baseline and decisions](shared-baseline.md).

## 1. Goal in Context

The user wants to establish a workspace for a study or research project with a name and a valid purpose.

The user may include one initial document in the same request. In that case, both the purpose and the attachment's relevance must be accepted before creation is completed.

## 2. Scope and Level

| Field | Definition |
|---|---|
| Scope | S&R AI Assistant as a whole system, viewed through its interaction with the user. |
| Level | User goal. |
| Start | The user requests project creation through the form. |
| Successful boundary | The project is saved and active, with the accepted attachment associated when it forms part of the request. |

Subsequent document consultation and understanding belong to [CU04](cu04-consult-document-content.md) and [CU05](cu05-understand-document.md). Incorporation during creation does not execute these operations automatically.

## 3. Primary Actor and Stakeholders and Interests

**Primary actor:** the user developing a study or research project.

| Stakeholder | Protected interests |
|---|---|
| User | Create the project with the supplied information; understand rejection or uncertainty; correct the request while retaining available inputs; avoid duplicates and silent omission of the attachment. |

The specification accounts for a provider participating in evaluations without selecting a provider, configuration or technical contract.

## 4. Preconditions

- The project creation operation is available.
- A persisted project is not required to evaluate the request.

Purpose validity and attachment relevance are checked during the flow.

## 5. Trigger

The user submits the project creation request through the form.

## 6. Input Summary

| Input | Condition |
|---|---|
| Project name | Required. |
| Project purpose | Required. |
| One PDF, DOC or DOCX file | Optional. |
| Attachment document type | Required when a file is included. |

## 7. Minimal Guarantees

These conditions are preserved even when creation does not complete:

- Available inputs are retained so the request can be corrected or resolved.
- Completed creation is not reported while evaluations remain pending or save effects remain unresolved.
- An attachment included in the request is not silently omitted.
- Before retrying a save, its previous effects are checked to avoid duplicates.
- No permanent copy of a rejected file is retained.
- Incorporation does not automatically produce document understanding.

Retention of form inputs does not by itself establish an additional guarantee that an unfinished creation request can be recovered after the application restarts.

## 8. Success Guarantees and Output Summary

On successful completion:

- The project is saved with its identity, name and accepted purpose.
- If an attachment was included, the accepted file is saved and associated with the project.
- Known extraction or document-evaluation limitations are retained when applicable.
- The project is active.
- The system reports completed creation and allows work to continue.

## 9. Main Success Scenario

1. The user supplies a name and purpose and requests creation. The user may include one initial file and specify its document type.
2. The system validates the required inputs.
3. The system evaluates the purpose and accepts it as belonging to study or research.
4. When an attachment exists, the system obtains sufficient evidence through extraction and OCR as applicable, evaluates its relationship to the purpose, and accepts it. Without an attachment, it continues to step 5.
5. The system saves the project and, when included and accepted, the associated attachment.
6. The system activates the project and reports that creation is complete.

## 10. Extensions and Alternative Flows and Failures

| ID and origin | Condition and response | Continuation or outcome |
|---|---|---|
| A01 — Step 2 | Required inputs are missing. The system identifies what is missing and retains the other form values. | The user can correct the inputs at step 1. The request is validated again at step 2. |
| A02 — Step 3 | The purpose is outside the scope of study or research. The system explains the rejection and allows reformulation. | Creation does not complete. The reformulated purpose is evaluated again at step 3 after validating the changed inputs. |
| A03 — Step 3 | The purpose is ambiguous. The system requests a specific clarification before evaluating the attachment and allows the purpose to be completed or reformulated in the same form. | Creation remains pending and the other inputs are retained. After clarification, purpose evaluation is repeated. |
| A04 — Step 4 | The attachment is not relevant. The system explains the rejection and allows replacement or explicit removal. | Creation does not complete while that file remains included. A replacement is validated and evaluated again. If the attachment is removed, the request may proceed without a file, reusing purpose evaluation only if it remains valid. |
| A05 — Step 4 | Extraction is partial but provides sufficient evidence of relevance. The system retains and communicates its limitations. A title or matching words alone are insufficient. | The system may accept the attachment and continue to step 5. |
| A06 — Step 4 | Initial evidence is insufficient. The system expands its review. If uncertainty remains, it requests clarification of the expected relationship and checks that explanation against the file. | If sufficient relevance is established, continue to step 5. If irrelevance is established, apply A04. If the matter cannot be resolved, creation remains pending. Extraction failure does not establish irrelevance. |
| A07 — Steps 3–4 | The provider fails during evaluation. The system reports that evaluation did not complete and retains available inputs. | This is not presented as an academic rejection. On retry, resume the affected evaluation and check that its inputs remain valid. |
| A08 — Step 5 | Saving fails. The system retains available data and checks which effects were persisted. | Complete or reverse partial effects as appropriate before retrying. Do not report success, duplicate creation or silently omit the attachment. |
| A09 — Steps 3–5 | Inputs used in an earlier evaluation change. The system determines which results remain valid. | Repeat affected validations and evaluations. Changing the purpose also affects document evaluation; changing the file or its type affects attachment evaluation. |

## 11. Business Rules and Related Use Cases

- Apply the shared rules for purpose, identity and document admission.
- Relevance may be **thematic or functional**. A presentation template may be relevant without discussing the research topic.
- Absence of a table of contents alone does not justify rejecting a document.
- Admission does not require complete extraction and does not constitute understanding.
- [CU03](cu03-incorporate-document.md) shares admission rules for incorporating documents into an existing project.
- [CU02](cu02-open-and-resume-project.md) opens and resumes a saved project.
- CU04 and CU05 provide subsequent consultation and understanding of the admitted document.
- D01 preserves the general rule governing project identity and purpose.

**UML extension points:** none have been defined for this use case. The references above express functional relationships without automatically declaring `include` or `extend`.

## 12. Special Requirements and Technology and Data Variations

Input retention, truthful state reporting and failure recovery are expressed through the guarantees and extensions above.

The planned variations are:

- PDF, DOC and DOCX files.
- Digital extraction, OCR or a combination, depending on the content.

Performance, resource, cost and retry thresholds remain to be defined. This specification assigns no values to them.

## 13. Acceptance Criteria

| ID | Criterion |
|---|---|
| AC01.1 | A valid purpose allows creation without a file and leaves the project active. |
| AC01.2 | An attachment requires a document type and evaluation before registration. |
| AC01.3 | Ambiguity preserves the inputs and prevents project creation until resolved. |
| AC01.4 | Explicitly removing the attachment allows a creation request without it. |
| AC01.5 | No permanent copy of a rejected file is retained, and incorporation does not automatically produce document understanding. |
| AC01.6 | A retry does not duplicate creation, and success is reported only after completion. |

## 14. Traceability and Open Issues

| Reference | Relationship |
|---|---|
| [Shared rules, sections 1–2](shared-baseline.md#1-project-purpose-and-identity) | Purpose, admission and separation of incorporation from understanding. |
| [E01](shared-baseline.md#9-cross-case-consistency-scenarios) | Creation without a file. |
| [E02](shared-baseline.md#9-cross-case-consistency-scenarios) | Creation with a rejected attachment. |
| [P02/P04](shared-baseline.md#8-pending-definitions) | Document-type list and relevance criteria. |
| [P05](shared-baseline.md#8-pending-definitions) | Extraction, OCR, coverage and limitations. |
| [P06](shared-baseline.md#8-pending-definitions) | States, persistence, partial effects and technical recovery. |

