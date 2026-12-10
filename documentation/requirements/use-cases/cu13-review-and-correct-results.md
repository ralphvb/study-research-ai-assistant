# CU13 — Review and correct results

**Project:** Study and Research AI Assistant — S&R AI Assistant  
**Document type:** Use Case Specification  
**Functional status:** Approved; functional baseline dated 9 December 2026.  
**Editorial status:** Final English version of the Spanish specification approved during review.  
**Implementation and verification status:** Not assessed by this specification. Acceptance criteria are specified, not executed.  
**Shared rules:** [Shared functional baseline and decisions](shared-baseline.md).

## 1. Goal in Context

The user wants project results to remain evidence-based, faithful to sources and coherent, and actual errors to be corrected when detected.

Review participates during understanding, research and elaboration, and may also begin with a user observation or later discovery.

The system checks evidence, corrects what can be resolved, identifies effects on other content and retains the distinction between earlier interpretations, corrections and pending matters.

## 2. Scope and Level

| Field | Definition |
|---|---|
| Scope | S&R AI Assistant as a whole system, viewed through its interaction with the user. |
| Level | User goal concerning an identifiable result and review scope. |
| Start | Review during work, a user observation or later discovery of an error. |
| Closure boundary | An evidence-based correction is retained or resolution limits are communicated, with traceability and affected dependencies identified. |

Documentary changes follow [CU09](cu09-modify-working-document.md) when included in the request. Identifying an effect on another document does not by itself authorize modifying it.

Discarding a contribution that does not serve active work belongs to [CU14](cu14-discard-and-recover-contributions.md) and does not imply declaring it false.

## 3. Primary Actor and Stakeholders and Interests

**Primary actor:** the user developing a study or research project.

| Stakeholder | Protected interests |
|---|---|
| User | Obtain evidence-based results; correct errors even after accepting them; know uncertainty and effects; preserve history and avoid documentary changes outside the requested scope. |

## 4. Preconditions

- The result and its context can be identified.

An explicit user observation is not required when review forms part of requested work or an actual error is discovered later.

Checking may use the original or sufficient retained evidence, respecting its provenance and limitations.

## 5. Trigger

One of these situations occurs:

- Review during understanding, research or drafting.
- A user observation about a result.
- Later discovery of an actual error.

An observation initiates checking; it does not by itself establish that the proposed interpretation is correct.

## 6. Input Summary

| Input | Condition |
|---|---|
| Result under review | Identifies the affected claim, interpretation or content. |
| Observation or detected problem | Defines what needs checking. |
| Context and provenance | Explain how the result was obtained and used. |
| Available evidence | Supports checking and possible corrections. |
| Request scope | Determines which documentary changes are included. |

## 7. Minimal Guarantees

- Source claims, interpretations and the project's own decisions remain distinguishable.
- A direct quotation is not altered to fit an interpretation.
- Prior acceptance does not make an error true.
- History is not silently rewritten as if the error had never occurred.
- A specific claim without sufficient evidence remains pending and is not used as a confirmed fact.
- Doubt about one claim does not automatically invalidate the whole reading.
- Coherent content expansion is not by itself classified as a previous error.
- Affected dependencies are identified without modifying documents outside the requested scope.
- An incomplete correction is not reported as a completed update.
- Correction does not replace the project purpose.

## 8. Closure Guarantees and Output Summary

| Outcome | State and communication |
|---|---|
| Evidence-based correction | Correction retained with evidence, provenance and a distinction from the earlier interpretation. |
| Insufficient evidence | Specific claim pending review, without reuse as confirmed. |
| Incomplete application or saving | Actual effects and pending work communicated with their real scope. |
| Affected dependencies | Other claims or documents identified for review or modification within the authorized scope. |

Subsequent context retrieval, including project continuity information, must respect corrections and pending doubts.

## 9. Main Success Scenario

1. The system identifies the result, problem type and review scope.
2. It retrieves context, provenance and evidence, checking attributions against the original or sufficient retained evidence.
3. It reviews source fidelity, supporting evidence, coherence and relationship to the purpose.
4. It corrects what can be resolved and explains the correction, retaining applicable uncertainty explicitly.
5. It updates current knowledge and context, distinguishing the earlier interpretation from the corrected one.
6. It identifies other affected claims or documents.
7. It applies documentary changes through CU09 when included in the request; otherwise, it identifies that pending work.
8. It retains traceability and communicates what was corrected and what remains unresolved.

## 10. Extensions and Alternative Flows, Distinctions and Failures

| ID and origin | Condition and response | Continuation or outcome |
|---|---|---|
| A01 — Steps 2–4 | The observation questions a source attribution or interpretation. | Check the evidence. Do not modify a direct quotation to match an interpretation. Correct only what can be substantiated. |
| A02 — Steps 1–5 | Content expresses a user decision within the stable purpose. | Record it as a project decision without automatically attributing it to an author or confusing it with a source claim. |
| A03 — Steps 1–4 | Content coherently expands the topic. | Treat it as progressive development through CU05/CU06/CU09 as applicable, without considering expansion proof of an earlier error. |
| A04 — Steps 1–8 | An actual error is discovered in a previously accepted result. | Correct it and review its effects. Retain the historical distinction between the earlier result and its correction. |
| A05 — Steps 2–5 | Reasonable doubt exists, but evidence is insufficient to resolve it. | Mark the specific claim pending and avoid using it as confirmed. Do not invalidate the whole reading by default, under D04. |
| A06 — Steps 4–8 | A correction is verified, but its application or saving remains incomplete. | Communicate what was corrected, what was applied or retained and what remains pending. Do not report a completed update, under D04. |
| A07 — Steps 6–7 | Correction affects claims or documents outside the requested scope. | Identify dependencies and pending work without automatically modifying those documents. Changes included in the request follow CU09. |

## 11. Business Rules and Related Use Cases

- Review participates during elaboration and permits later error correction.
- A correction is grounded in evidence; it does not merely replace one opinion with another.
- Corrected interpretations and claims pending review must retain their state during context retrieval.
- D04 governs unverifiable claims and incomplete corrections.
- [CU05](cu05-understand-document.md), [CU07](cu07-research-external-sources.md) and CU09 produce results that may require review.
- CU09 applies documentary corrections included in the request.
- [CU06](cu06-develop-project-through-conversation.md) uses updated knowledge and context.
- CU14 allows contributions to be discarded without asserting that they are false.

**UML extension points:** none have been defined for this use case. The relationships above do not automatically declare `include` or `extend`.

## 12. Special Requirements and Technology and Data Variations

The use case covers errors of attribution, interpretation, supporting evidence or coherence, detected during work or later.

Review must preserve traceability between the result, evidence, correction and affected dependencies.

Concrete evidence criteria, review-state representation and mechanisms for propagating corrections into context remain pending. This specification does not prescribe confidence thresholds or a physical storage structure.

## 13. Acceptance Criteria

| ID | Criterion |
|---|---|
| AC13.1 | Review participates during research and elaboration and permits later error correction. |
| AC13.2 | Sources, interpretations and the project's own decisions remain distinguishable. |
| AC13.3 | The earlier interpretation that was corrected is not reused as current when context is retrieved. |
| AC13.4 | Coherent content evolution is not automatically classified as a previous failure. |
| AC13.5 | Affected dependencies are identified, and a document outside the requested scope is not altered. |
| AC13.6 | A claim pending review does not reappear as confirmed through a summary; an incomplete correction is not presented as complete. |

AC13.3 explicitly excludes the **earlier interpretation**, avoiding confusion with the corrected interpretation that should remain current.

## 14. Traceability and Open Issues

| Reference | Relationship |
|---|---|
| [Shared rules, sections 4–6](shared-baseline.md#4-versions-and-provenance) | Provenance, continuity and content control. |
| [D04](shared-baseline.md#7-approved-functional-decisions-d01d08) | Pending claims and incomplete corrections. |
| [E09](shared-baseline.md#9-cross-case-consistency-scenarios) | Previously accepted error discovered later. |
| [P11](shared-baseline.md#8-pending-definitions) | Evidence, quality and effect review. |
| [P12](shared-baseline.md#8-pending-definitions) | Provenance, attributions and source traceability. |

**Hypothetical example:** a theoretical thesis wrongly claims empirical validation of its model. On establishing that no application or evidence collection occurred, correct the claim and review its repetitions without changing the thesis purpose.

