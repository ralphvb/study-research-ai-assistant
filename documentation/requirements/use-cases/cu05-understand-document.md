# CU05 — Request document understanding

**Project:** Study and Research AI Assistant — S&R AI Assistant  
**Document type:** Use Case Specification  
**Functional status:** Approved; functional baseline dated 9 December 2026.  
**Editorial status:** Final English version of the Spanish specification approved during review.  
**Implementation and verification status:** Not assessed by this specification. Acceptance criteria are specified, not executed.  
**Shared rules:** [Shared functional baseline and decisions](shared-baseline.md).

## 1. Goal in Context

The user wants to interpret an entire document or a bounded scope and retain evidence-based understanding that can be reused to develop the project.

The system reuses available understanding, processes the additional content needed and integrates results from the same version, retaining references, coverage and limitations.

Completing the request and covering the entire document are distinct outcomes. Fully understanding a requested chapter may complete the task while leaving document coverage partial.

## 2. Scope and Level

| Field | Definition |
|---|---|
| Scope | S&R AI Assistant as a whole system, viewed through its interaction with the user. |
| Level | User goal. |
| Start | The user requests understanding through conversation after document admission. |
| Successful boundary | Understanding of the requested scope is integrated and retained with references, coverage and limitations, and a response communicates the actual outcome. |

Admission belongs to [CU01](cu01-create-project.md)/[CU03](cu03-incorporate-document.md), and content access to [CU04](cu04-consult-document-content.md). Using understanding to develop arguments or modify documents belongs to the applicable subsequent use cases.

## 3. Primary Actor and Stakeholders and Interests

**Primary actor:** the user developing a study or research project.

| Stakeholder | Protected interests |
|---|---|
| User | Obtain evidence-based understanding of the requested scope; reuse retained readings; know omissions and limitations; preserve version-specific provenance; continue after failures without losing previous understanding or duplicating results. |

## 4. Preconditions

- The document has been admitted.
- The version and requested scope can be identified from the request and context.

If the original was removed, sufficiently complete saved extracted/OCR text may support the requested scope, with its provenance and limitations identified.

Previous understanding is not required. Identification ambiguities are clarified before processing the content.

## 5. Trigger

The user requests through conversation to understand or analyze a document or part of it.

File incorporation does not execute this use case automatically.

## 6. Input Summary

| Input | Condition |
|---|---|
| Document and version | Identified from the request and context. |
| Requested scope | The complete document or bounded content. |
| Instructions | Guide the requested understanding. |
| Retained understanding and references | Retrieved when available and relevant. |
| Available content | Original or sufficient retained representation, with its limitations. |

The user may request the complete document without manually dividing its processing into pages or blocks.

## 7. Minimal Guarantees

- Understanding and references retain their document and version provenance.
- A new version is not automatically attributed the understanding or coverage of another.
- Failure does not delete previous understanding or get reported as successful persistence.
- Processed content, saved results and integrated understanding remain distinct.
- Pending or inaccessible parts are communicated.
- Source claims, interpretations and proposals remain distinguishable.
- Retries check existing progress to avoid duplicates.
- Cancellation preserves validly saved results, stops new actions and prevents late changes.
- Use of retained extraction is not presented as access to the original or evidence of prior understanding.

## 8. Success Guarantees and Output Summary

On successful completion of the requested scope:

- An evidence-based response is provided.
- Acquired document understanding is retained with references to its supporting source content, identifying the consulted version, evidence and provenance.
- Achieved coverage, limitations and applicable pending work are recorded.
- New understanding is integrated with relevant readings of the same version.
- A reasoned relationship to the project purpose is retained.

The outcome distinguishes:

| Dimension | What is communicated |
|---|---|
| Request completion | Whether the requested scope was fully addressed. |
| Document coverage | Which parts are understood, pending or inaccessible. |
| Persistence | Which results were saved. |
| Integration | Which results form part of the current integrated understanding. |

Processing all blocks is insufficient to claim global understanding without integrating the whole.

## 9. Main Success Scenario

1. The system identifies the document, version and scope from the conversational request and clarifies necessary ambiguities.
2. It retrieves available understanding and determines what can be reused and which additional reading is needed.
3. It consults and processes the requested scope, internally organizing extensive content when appropriate.
4. It develops evidence-based understanding and its reasoned relationship to the purpose.
5. It integrates new understanding with readings of the same version, reviewing contradictions and qualifications.
6. It saves understanding, references, coverage, pending work and limitations.
7. It responds, distinguishing what was completed, what was retained and integrated, and what remains pending.

## 10. Extensions and Alternative Flows and Failures

| ID and origin | Condition and response | Continuation or outcome |
|---|---|---|
| A01 — Steps 1–7 | The user requests a chapter, and it is fully processed and integrated. | Report the request as completed while explicitly retaining partial coverage of the complete document. |
| A02 — Steps 3–7 | The user requests the complete document, but some parts remain unprocessed or unintegrated. | Identify covered, pending and inaccessible parts and report the request as incomplete. Processing all blocks does not by itself establish global understanding. |
| A03 — Steps 2–5 | Further parts of the same version are requested. | Progressively extend or revise retained understanding without replacing established understanding without a basis. Continue with integration and saving. |
| A04 — Steps 2–5 | Deeper examination requires consulting the source again. | Return to the original when necessary and available. A summary does not replace every source consultation. If necessary elements are missing, communicate the limitation. |
| A05 — Steps 5–7 | Later reading qualifies or corrects an earlier interpretation. | Update the explanation and communicate corrections affecting previously presented conclusions, retaining traceability. |
| A06 — Steps 1–2 | The request concerns another version of the document. | Do not automatically inherit previous coverage. Determine the understanding and reading appropriate to the requested version and continue from step 2. |
| A07 — Steps 2–3 | The original was removed, but saved extracted/OCR text exists. | If sufficient, develop new understanding while declaring the representation, coverage and limitations. If unretained elements are needed, request the file and communicate the scope that cannot be completed. Retaining extraction does not mean it has been understood. |
| A08 — Steps 3–7 | The provider fails during processing. | Preserve actually saved progress and communicate the interruption. Before continuing, check completed work to avoid duplicates. |
| A09 — Steps 6–7 | Saving an available result fails. | Report that the result has not yet been retained and preserve previously saved understanding. Do not report successful persistence. |
| A10 — Steps 5–7 | Integration of new results with existing understanding fails. | Distinguish newly saved progress from the current integrated understanding. Do not present integration as complete. |
| A11 — Steps 3–7 | The user cancels the task. | Stop new actions and preserve validly saved results. A late provider response neither applies changes nor continues the task. Before resumption, check completed effects and relevant changes. |

## 11. Business Rules and Related Use Cases

- Understanding is requested after admission; it is not generated by uploading the file.
- Readings of the same version may progressively extend and revise its understanding.
- A synthesis does not replace every subsequent consultation of source content.
- Integration must consider relationships, contradictions and qualifications.
- D06 allows new understanding from retained extracted/OCR text, with explicit limitations.
- D07 governs cancellation and resumption.
- CU04 provides content access.
- [CU06](cu06-develop-project-through-conversation.md) uses understanding to develop the project.
- [CU13](cu13-review-and-correct-results.md) provides result review and correction.
- [CU14](cu14-discard-and-recover-contributions.md) excludes contributions from active development without permanently erasing them.

**UML extension points:** none have been defined for this use case. The relationships above do not automatically declare `include` or `extend`.

## 12. Special Requirements and Technology and Data Variations

The use case covers complete documents or bounded scopes, digital content, OCR-recognized content and representations retained after removal of the original.

Internal organization of extensive processing does not require manual division by the user or establish unlimited capacity.

Concrete processing and integration strategies, technical coverage criteria, resources and recovery mechanisms remain to be defined. This specification does not prescribe block sizes, token budgets or a specific architecture.

## 13. Acceptance Criteria

| ID | Criterion |
|---|---|
| AC05.1 | Request completion is distinguished from document coverage. |
| AC05.2 | Processing all blocks is insufficient to claim global understanding without integrating the whole. |
| AC05.3 | Further readings extend or revise version-specific understanding and retain provenance. |
| AC05.4 | Failure neither deletes previous understanding nor is reported as successful persistence. |
| AC05.5 | A retry checks progress to avoid duplicate results and references. |
| AC05.6 | Source claims, interpretations and proposals remain distinguishable. |
| AC05.7 | A late response after cancellation neither continues the task nor applies changes; understanding based on retained extraction declares its representation and limitations. |

## 14. Traceability and Open Issues

| Reference | Relationship |
|---|---|
| [Shared rules, sections 2 and 4–6](shared-baseline.md#2-incorporation-consultation-and-understanding) | Separation of operations, versions, continuity and content control. |
| [D06](shared-baseline.md#7-approved-functional-decisions-d01d08) | Understanding from retained extracted/OCR text. |
| [D07](shared-baseline.md#7-approved-functional-decisions-d01d08) | Cancellation and resumption. |
| [E03](shared-baseline.md#9-cross-case-consistency-scenarios) | Admission separate from subsequent understanding. |
| [E04](shared-baseline.md#9-cross-case-consistency-scenarios) | Partial OCR and declaration of coverage and limitations. |
| [E11](shared-baseline.md#9-cross-case-consistency-scenarios) | Understanding from retained representations of a removed source. |
| [P05](shared-baseline.md#8-pending-definitions) | Extraction, coverage and content processing. |
| [P06](shared-baseline.md#8-pending-definitions) | States, saving and recovery. |
| [P07](shared-baseline.md#8-pending-definitions) | Versions and their relationship to readings and references. |
| [P11](shared-baseline.md#8-pending-definitions) | Fidelity, integration, review and quality of understanding. |

