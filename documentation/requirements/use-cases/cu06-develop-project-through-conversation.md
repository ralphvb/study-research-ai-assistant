# CU06 — Develop the project through conversation

**Project:** Study and Research AI Assistant — S&R AI Assistant  
**Document type:** Use Case Specification  
**Functional status:** Approved; functional baseline dated 9 December 2026.  
**Editorial status:** Final English version of the Spanish specification approved during review.  
**Implementation and verification status:** Not assessed by this specification. Acceptance criteria are specified, not executed.  
**Shared rules:** [Shared functional baseline and decisions](shared-baseline.md).

## 1. Goal in Context

The user wants to develop concepts, questions, arguments or content within the project purpose through a conversational request.

The system retrieves relevant context and coordinates the operations needed to address that request, retaining progress and distinguishing supporting evidence, interpretations, proposals, decisions and pending work.

Development may begin without documents and continue progressively, even when no section is complete or no editable document exists yet.

## 2. Scope and Level

| Field | Definition |
|---|---|
| Scope | S&R AI Assistant as a whole system, viewed through its interaction with the user. |
| Level | User goal, concerning a specific development request. |
| Start | The user submits a conversational request within an open project. |
| Successful boundary | The request is addressed with retained conceptual or documentary progress and communication of results and pending work. |

The complete project may develop over multiple exchanges. Completing a request does not declare the research finished.

Consultation, understanding, research, document creation, modification, presentation and delivery follow their respective use cases when included in the task.

## 3. Primary Actor and Stakeholders and Interests

**Primary actor:** the user developing a study or research project.

| Stakeholder | Protected interests |
|---|---|
| User | Progress through natural requests without decomposing every internal operation; preserve the purpose and progress; distinguish exploration from approved decisions; control documentary changes and continue after interruptions. |

## 4. Preconditions

- The project is open.

Incorporated documents and an existing editable are not required to begin conversational development.

## 5. Trigger

The user submits a request through conversation.

The request may ask for an explanation, explore a proposal or include a compound task involving research and documentary changes.

## 6. Input Summary

| Input | Condition |
|---|---|
| User request | Defines the immediate goal and included operations. |
| Project purpose | Reference for determining the request's relationship to the project. |
| Relevant conversation and work state | Supply retained decisions, alternatives and pending work. |
| Understandings, references and originals | Used when necessary and available. |
| Research and source restrictions | Considered according to the task and the user's instructions. |

Loading all history or all documents into every model call is not required.

## 7. Minimal Guarantees

- The request does not replace the project purpose with another goal.
- Coherent expansions are distinguished from changes of direction.
- An ambiguous relationship is clarified before continuing the affected development.
- Context respects versions, corrections and discarded contributions.
- A proposal does not become an approved decision merely because it was drafted or saved.
- A draft requested in conversation does not automatically modify an editable.
- Validly saved results are preserved when a task remains incomplete or is cancelled.
- Cancellation stops new actions and prevents late changes.
- A compound task is not reported as complete while some parts remain pending.

## 8. Success Guarantees and Output Summary

On successful completion of the request:

- A response or progress corresponding to the request is provided.
- Conversation and work state are retained.
- Documentary changes included in the request and actually saved are identified.
- Supporting evidence, interpretations, proposals, decisions and pending work remain distinguishable.
- The result and continuation point are communicated when applicable.

| Progress type | Outcome |
|---|---|
| Conceptual | Explanations, relationships, arguments or proposals retained in conversational development. |
| Documentary | Requested creation or modification, following the corresponding use case and its actual save state. |
| Incomplete | Available progress and identified pending work without requiring a completed section. |

## 9. Main Success Scenario

1. The system interprets the request's goal and its relationship to the project purpose.
2. It retrieves relevant context, respecting versions, corrections and discards.
3. It clarifies necessary decisions that cannot reasonably be inferred.
4. It coordinates consultation, understanding, research, drafting or editing as requested.
5. It develops the response and reviews its supporting evidence through CU13.
6. It retains conversation and work state, together with authorized and actually saved documentary changes.
7. It communicates the result and pending work, distinguishing exploration, proposals and approved decisions.

## 10. Extensions and Alternative Flows and Limits

| ID and origin | Condition and response | Continuation or outcome |
|---|---|---|
| A01 — Steps 4–7 | The user requests an explanation, for example: “Explain this relationship.” | Develop the explanation and retain conversational progress. Do not infer a documentary modification from that request. |
| A02 — Steps 4–6 | The user requests a compound task, for example: “Research, draft and incorporate a section.” | Coordinate CU07/CU09 and necessary operations included in the instruction, without requiring another authorization for every internal step. Continue to step 7, reporting completed and pending work. |
| A03 — Steps 4–6 | The user requests a conversational draft, for example: “Draft a proposal here.” | Retain the proposal in conversation without automatically modifying an editable or recording it as an approved decision. |
| A04 — Steps 1–3 | The request concerns another goal, or its contribution to the purpose is ambiguous. | If the relationship is ambiguous, ask and check it. If it belongs to another project, explain and offer to create a separate one without automatically creating it or transferring context. Clarification does not authorize a change of direction. |
| A05 — Steps 1–6 | The request coherently expands development within the purpose. | Continue and retain how it contributes to the project. Expansion alone is not classified as an error in previous work. |
| A06 — Steps 6–7 | Intellectual work remains unfinished, without final wording or a completed section. | Retain progress and its continuation point, identifying alternatives and pending work. Do not wait for a completed section to retain the work. |
| A07 — Steps 4–7 | A compound task is interrupted or cancelled. | Preserve validly saved results and identify completed, incomplete and unstarted parts. Cancellation stops new actions and prevents late changes. Before resumption, check effects and relevant changes without automatically repeating or undoing saved work. |

## 11. Business Rules and Related Use Cases

- One request can coordinate several use cases without requiring the user to enumerate every internal operation.
- D01 allows coherent expansions and preserves the project purpose.
- Another academic task may belong to a different project.
- Clarification is requested when necessary and not reasonably inferable.
- Clear modification instructions authorize the changes included in them.
- Compound requests retain the specific confirmations required by [CU12](cu12-remove-file-or-version.md) for file removal and [CU14](cu14-discard-and-recover-contributions.md) for discarding contributions.
- D07 governs cancellation and resumption.
- CU04–CU11 provide coordinated operations, as listed in the [catalog](README.md#catalog).
- [CU13](cu13-review-and-correct-results.md) reviews supporting evidence and allows result correction.
- CU14 governs discard and recovery of contributions for active work.
- [CU02](cu02-open-and-resume-project.md) retrieves retained work for later continuation.

**UML extension points:** none have been defined for this use case. Functional coordination does not automatically declare `include` or `extend` relationships.

## 12. Special Requirements and Technology and Data Variations

Development may occur with or without documents, through simple or compound tasks, and with conceptual, documentary or still-incomplete results.

Persistence must retain saved progress after local closing and restarting without depending on section completion.

Work-representation, context-selection and technical recovery mechanisms remain to be defined. This specification does not prescribe an agent architecture, node distribution or specific memory implementation.

## 13. Acceptance Criteria

| ID | Criterion |
|---|---|
| AC06.1 | One request can coordinate several use cases without manual decomposition by the user. |
| AC06.2 | A project can be developed without attachments. |
| AC06.3 | A saved proposal does not automatically become an accepted decision. |
| AC06.4 | Intellectual progress is retained even without a completed section. |
| AC06.5 | A task distinct from the thesis does not replace the purpose of that thesis project. |
| AC06.6 | An ambiguous expansion is clarified; another task neither creates a project automatically nor receives transferred context automatically. |
| AC06.7 | Cancellation during drafting preserves saved research and does not subsequently incorporate the cancelled section. |

The thesis is a validation example. These rules also apply to other study or research projects.

## 14. Traceability and Open Issues

| Reference | Relationship |
|---|---|
| [Shared rules, sections 1 and 4–6](shared-baseline.md#1-project-purpose-and-identity) | Purpose, versions, continuity and content control. |
| [D01](shared-baseline.md#7-approved-functional-decisions-d01d08) | Coherent expansion, ambiguity and separation of goals. |
| [D07](shared-baseline.md#7-approved-functional-decisions-d01d08) | Cancellation and resumption of compound tasks. |
| [E01](shared-baseline.md#9-cross-case-consistency-scenarios) | Conversational development without an initial file. |
| [E05](shared-baseline.md#9-cross-case-consistency-scenarios) | Continuing unfinished intellectual and documentary work. |
| [E08](shared-baseline.md#9-cross-case-consistency-scenarios) | Researching claims during development. |
| [E09](shared-baseline.md#9-cross-case-consistency-scenarios) | Correcting errors discovered later. |
| [E13](shared-baseline.md#9-cross-case-consistency-scenarios) | Respecting discards when retrieving context. |
| [E14](shared-baseline.md#9-cross-case-consistency-scenarios) | Request belonging to another task or project. |
| [P06](shared-baseline.md#8-pending-definitions) | States and recovery. |
| [P09/P10](shared-baseline.md#8-pending-definitions) | Persistence and context preparation. |

