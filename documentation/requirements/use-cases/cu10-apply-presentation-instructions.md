# CU10 — Apply presentation instructions

**Project:** Study and Research AI Assistant — S&R AI Assistant  
**Document type:** Use Case Specification  
**Functional status:** Approved; functional baseline dated 9 December 2026.  
**Editorial status:** Final English version of the Spanish specification approved during review.  
**Implementation and verification status:** Not assessed by this specification. Acceptance criteria are specified, not executed.  
**Shared rules:** [Shared functional baseline and decisions](shared-baseline.md).

## 1. Goal in Context

The user wants to adapt an editable document's presentation and structure to applicable instructions while preserving developed content.

The system uses APA as a base and applies explicit or institutional instructions to the aspects they specify. Without a template, it can format the document using the default profile.

Adaptation may occur after document development has begun and does not require restarting the research.

## 2. Scope and Level

| Field | Definition |
|---|---|
| Scope | S&R AI Assistant as a whole system, viewed through its interaction with the user. |
| Level | User goal. |
| Start | A request to format an editable or adapt it to instructions or a template. |
| Successful boundary | A new version saved with presentation applied, identifying performed checks, limitations and pending work. |

Adaptation includes styles, formatting and reorganization required for presentation. It does not authorize inventing content to complete a structure.

Document creation belongs to [CU08](cu08-create-working-document.md); content changes to [CU09](cu09-modify-working-document.md); output delivery to [CU11](cu11-obtain-document-outputs.md), when included in the request.

## 3. Primary Actor and Stakeholders and Interests

**Primary actor:** the user developing a study or research project.

| Stakeholder | Protected interests |
|---|---|
| User | Apply instructions without losing developed content; format without depending on a template; retain earlier versions; know conflicts, verified elements and fidelity limitations. |

## 4. Preconditions

- An editable document is available.

An institutional template and completed content are not required.

The document, its version and applicable instructions are identified during the flow.

## 5. Trigger

The user requests document formatting or adaptation to instructions or a template.

A request such as “Format it” allows use of the base profile without requiring the user to provide every editorial value.

## 6. Input Summary

| Input | Condition |
|---|---|
| Editable document and version | Identify the content to adapt. |
| Presentation request | Defines the adaptation goal. |
| Default APA-based profile | Base for aspects without specific instructions; its edition and verifiable detail remain pending. |
| Explicit or institutional instructions | Optional; govern the aspects they specify. |
| Template | Optional; guides formatting and structural mapping. |

## 7. Minimal Guarantees

- Absence of a template does not block presentation application.
- Developed content is preserved.
- Material conflicts without an established priority are clarified before applying the affected formatting.
- Chapters, arguments, references and results are not invented to fill a template.
- The earlier version is retained.
- Errors and unverifiable fidelity are communicated.
- Exact compliance is not claimed without verification.
- A failed adaptation is not presented as complete.
- Cancellation preserves validly saved results and prevents new actions or late changes.

## 8. Success Guarantees and Output Summary

On successful completion:

- A new saved version exists with presentation applied.
- Developed content is preserved and mapped to the required structure.
- The earlier version remains available under versioning rules.
- Applied instructions are identified.
- Verified elements, limitations and pending requirements are distinguished.

Adaptation does not turn incomplete sections into completed research or guarantee fidelity beyond what was actually checked.

## 9. Main Success Scenario

1. The system identifies the document, version and applicable instructions.
2. It determines the presentation profile: APA is the base when no specific instructions exist.
3. It applies explicit or institutional instructions to their specified aspects and APA to the rest; it clarifies conflicts without an established priority.
4. It maps existing content to the required structure.
5. It applies styles, formatting and reorganization needed for adaptation.
6. It identifies gaps or ambiguous mappings without inventing content to complete them.
7. It verifies supported elements and saves a new version.
8. It communicates applied rules, verification results and limitations.

## 10. Extensions and Alternative Flows and Failures

| ID and origin | Condition and response | Continuation or outcome |
|---|---|---|
| A01 — Steps 2–3 | The user requests formatting without supplying a template or specific instructions. | Use the base profile without requiring editorial values or an institutional file. Continue to step 4. |
| A02 — Steps 3–7 | A template arrives after development of the provisional document. | Adapt existing work while preserving the provisional version and reference file. Continue with verification and saving. |
| A03 — Steps 4–6 | The structure requires sections whose content does not yet exist or whose mapping is ambiguous. | Identify gaps and clarify what is necessary. Do not invent chapters, arguments or references to fill the template. Communicate pending work. |
| A04 — Step 7 | Determine whether adaptation continues the same document or produces another. | Adaptation creates a new version of the same document. If the requested goal requires a separate one, coordinate CU08 and preserve the origin relationship. |
| A05 — Steps 7–8 | Errors are detected, adaptation or saving fails, or fidelity cannot be verified. | Preserve earlier valid versions and communicate actual state, affected elements and pending work. Do not report exact compliance or completed adaptation without supporting evidence. |
| A06 — Steps 4–8 | The user cancels the task. | Stop new actions and prevent late changes. Preserve validly saved results and check effects and relevant changes before resuming, under D07. |

## 11. Business Rules and Related Use Cases

- APA is the presentation base.
- Explicit or institutional instructions govern their specified aspects; APA supplements the rest.
- When instructions conflict without a clear priority, request clarification.
- A template does not establish that content exists for all its sections.
- Required reorganization must preserve developed content.
- A later template allows existing work to be adapted without restarting research.
- CU08 may create a document using a template.
- CU09 performs content changes included in the request.
- CU11 obtains outputs from identified versions.
- D07 governs cancellation and resumption.

**UML extension points:** none have been defined for this use case. The relationships above do not automatically declare `include` or `extend`.

## 12. Special Requirements and Technology and Data Variations

The use case covers base presentation without a template, specific instructions and adaptation to templates received later.

Verification must limit claims to supported and checked elements.

The APA edition, verifiable editorial profile, supported elements and fidelity levels remain pending. This specification does not select an edition or claim that the profile is already implemented.

## 13. Acceptance Criteria

| ID | Criterion |
|---|---|
| AC10.1 | Absence of a template does not block formatting. |
| AC10.2 | Known instructions are applied without losing developed content. |
| AC10.3 | Material conflicts are clarified instead of silently resolved. |
| AC10.4 | The earlier version is retained, and satisfied versus pending requirements are distinguished. |
| AC10.5 | An empty template does not turn research gaps into invented results. |

## 14. Traceability and Open Issues

| Reference | Relationship |
|---|---|
| [Shared rules, sections 3–5](shared-baseline.md#3-document-formats-development-and-presentation) | Presentation, versions and continuity. |
| [D07](shared-baseline.md#7-approved-functional-decisions-d01d08) | Cancellation and resumption. |
| [E07](shared-baseline.md#9-cross-case-consistency-scenarios) | Adaptation to institutional formatting received later. |
| [P01/P11](shared-baseline.md#8-pending-definitions) | APA edition, editorial profile, supported elements and verifiable fidelity. |
| [P13](shared-baseline.md#8-pending-definitions) | Compatibility and conversion integrations. |

