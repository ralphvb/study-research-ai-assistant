# CU02 — Open and resume a project

**Project:** Study and Research AI Assistant — S&R AI Assistant  
**Document type:** Use Case Specification  
**Functional status:** Approved; functional baseline dated 9 December 2026.  
**Editorial status:** Final English version of the Spanish specification approved during review.  
**Implementation and verification status:** Not assessed by this specification. Acceptance criteria are specified, not executed.  
**Shared rules:** [Shared functional baseline and decisions](shared-baseline.md).

## 1. Goal in Context

The user wants to recover a saved project and continue from its actual state, including intellectual development, documents and incomplete operations whose progress has been retained.

Continuity does not depend on completing a section or explicitly requesting a save before closing the application.

## 2. Scope and Level

| Field | Definition |
|---|---|
| Scope | S&R AI Assistant as a whole system, viewed through its interaction with the user. |
| Level | User goal. |
| Start | The user selects an existing project. |
| Successful boundary | The project is active with access to retained work, its state and a continuation point based on recovered information. |

Subsequent requests follow the corresponding use cases. Opening the project does not automatically execute pending research, modifications or removals.

## 3. Primary Actor and Stakeholders and Interests

**Primary actor:** the user developing a study or research project.

| Stakeholder | Protected interests |
|---|---|
| User | Recover complete and incomplete progress; recognize what is available and what could not be recovered; continue without repeating effects; keep projects separate and respect previous corrections and discards. |

## 4. Preconditions

- The project is registered locally.

Documents, previous conversation and completed sections are not required.

## 5. Trigger

The user selects an existing project to open it.

## 6. Input Summary

| Input | Condition |
|---|---|
| Selected project | Required. |
| Continuation request | Supplied when the user decides to continue through conversation or interface actions. |

## 7. Minimal Guarantees

- Opening the project does not automatically repeat or reverse research, modifications or removals.
- A pending removal is not executed by opening the project; individual confirmation is still required.
- Discarded content is not automatically reactivated.
- An earlier interpretation that has been corrected is not presented as current again merely because the project is recovered.
- Information from another project is not automatically transferred to the selected project.
- If recovery partly fails, the system reports what could not be recovered. Failure is not represented as confirmed absence of data.
- Cancelling a task preserves its validly saved results and prevents late changes or new chained operations.

## 8. Success Guarantees and Output Summary

On successful completion:

- The project is active with its identity and purpose recovered.
- Access to retained conversation, documents and versions, understandings, decisions and pending work is restored, respecting their actual availability.
- Saved progress and incomplete operations are identified.
- A continuation point based on information actually retained is displayed.
- The user can continue through conversation or interface actions.

Access to retained information does not imply loading all of it into a model call.

## 9. Main Success Scenario

1. The user selects an existing project.
2. The system retrieves its identity and purpose.
3. The system restores access to retained conversation, documents and versions, understandings, decisions and pending work.
4. The system recovers the work state and identifies incomplete operations and saved progress.
5. The system displays the active project and a brief indication of the continuation point.
6. The user requests continuation through conversation or an interface action.
7. The system prepares relevant context for that request, respecting versions, corrections and discarded contributions, and directs continuation to the corresponding use case.

Step 7 does not require including all history or all documents in the model context.

## 10. Extensions and Alternative Flows and Failures

| ID and origin | Condition and response | Continuation or outcome |
|---|---|---|
| A01 — Steps 3–5 | The project has no previous conversation or documents. The system recognizes that state without treating it as a recovery failure. | Display the project ready to begin. Continue to step 6. |
| A02 — Step 4 | An operation was interrupted. The system identifies saved progress and effects already completed. | Before resumption, check relevant changes to documents, instructions and knowledge. Continuation respects completed work and does not automatically repeat its effects. |
| A03 — Steps 4–6 | A removal is pending. The system preserves its identification and pending state. | Opening does not execute it. If removal is continued, apply CU12 with individual confirmation. |
| A04 — Steps 3–5 | A file was removed. The system shows its unavailability and preserves its identification and acquired knowledge. | Allow continuation using retained information with its limitations. Subsequent consultation or understanding follows CU04/CU05 without simulating access to the original. |
| A05 — Steps 3–5 | Recovery of one or more components fails. The system identifies what could not be recovered. | Report the partial scope and what remains available. Do not claim complete recovery or treat retrieval failure as confirmed absence of data. |
| A06 — Steps 1–7 | The user switches projects. The system retrieves and uses the context of the selected project. | Continue with the selected project without automatically transferring information or knowledge from the previous one. |
| A07 — Steps 4–7 | A task in progress is cancelled. The system stops new actions and prevents late changes or subsequent operations belonging to that task. | Preserve validly saved results. If resumed later, check completed effects and relevant changes before continuing. Reopening does not automatically repeat or undo the work. |

## 11. Business Rules and Related Use Cases

- Recover the actual retained state, including incomplete progress.
- Consultable history and the context sent to the model are distinct concepts.
- File availability is separate from its identity, version and retained knowledge.
- Recovery respects corrections, pending doubts and discards.
- Consulting discarded content does not reactivate it. Explicit recovery follows [CU14](cu14-discard-and-recover-contributions.md).
- D07 governs cancellation and resumption.
- D08 governs consultation and recovery of discarded contributions.
- CU04–CU14 provide the operations for continuing work, as listed in the [catalog](README.md#catalog).

**UML extension points:** none have been defined for this use case. The references above do not automatically declare `include` or `extend` relationships.

## 12. Special Requirements and Technology and Data Variations

Recovery must survive local closing and restarting for work that has been saved.

Execution maintains independent data and configuration per computer. Real-time synchronization between computers has not been agreed.

Concrete recovery and context-preparation mechanisms and their operational limits remain to be defined. The representation, persistence and retrieval of project continuity information remain design decisions; this specification does not prescribe a particular token budget.

## 13. Acceptance Criteria

| ID | Criterion |
|---|---|
| AC02.1 | Saved unfinished progress is recovered after closing and restarting. |
| AC02.2 | Opening does not repeat research, modifications or removals. |
| AC02.3 | Project B does not automatically use the context of project A. |
| AC02.4 | Discarded or corrected content does not reappear as current merely because the project is reopened. |
| AC02.5 | Consultable complete history and the context of an individual call remain distinct concepts. |
| AC02.6 | Continuing a task checks completed effects and relevant changes; cancellation neither undoes saved results nor applies late changes. |

## 14. Traceability and Open Issues

| Reference | Relationship |
|---|---|
| [Shared rules, sections 4–6](shared-baseline.md#4-versions-and-provenance) | Versions, provenance, persistence, continuity and content control. |
| [D07](shared-baseline.md#7-approved-functional-decisions-d01d08) | Cancellation and resumption. |
| [D08](shared-baseline.md#7-approved-functional-decisions-d01d08) | Respect for discards, corrections and explicit recovery. |
| [E01](shared-baseline.md#9-cross-case-consistency-scenarios) | Project created without a file. |
| [E05](shared-baseline.md#9-cross-case-consistency-scenarios) | Continuing unfinished work another day. |
| [E10–E12](shared-baseline.md#9-cross-case-consistency-scenarios) | Continuity with removed files or version files. |
| [E13](shared-baseline.md#9-cross-case-consistency-scenarios) | Reopening a project with discarded contributions. |
| [P06](shared-baseline.md#8-pending-definitions) | States and technical recovery. |
| [P09/P10](shared-baseline.md#8-pending-definitions) | Persistence, work representation and context preparation. |

