# CU12 — Remove a file or a specific version

**Project:** Study and Research AI Assistant — S&R AI Assistant  
**Document type:** Use Case Specification  
**Functional status:** Approved; functional baseline dated 9 December 2026.  
**Editorial status:** Final English version of the Spanish specification approved during review.  
**Implementation and verification status:** Not assessed by this specification. Acceptance criteria are specified, not executed.  
**Shared rules:** [Shared functional baseline and decisions](shared-baseline.md).

## 1. Goal in Context

The user wants to remove a specific file from the project, including a version's file or an output, while preserving acquired knowledge and developed work.

The system identifies the target, explains the consequences and requests individual confirmation before removing it.

The operation removes the physical file and updates its availability. It retains identity and provenance, together with actually saved understanding, references and extracted/OCR text.

## 2. Scope and Level

| Field | Definition |
|---|---|
| Scope | S&R AI Assistant as a whole system, viewed through its interaction with the user. |
| Level | User goal. |
| Start | A conversational removal request or equivalent interface action. |
| Successful boundary | Only the confirmed file is removed and marked unavailable, with identity, provenance and knowledge retained. |

Removing a file is distinct from correcting results or discarding contributions from active development. Those operations belong to [CU13](cu13-review-and-correct-results.md) and [CU14](cu14-discard-and-recover-contributions.md).

## 3. Primary Actor and Stakeholders and Interests

**Primary actor:** the user developing a study or research project.

| Stakeholder | Protected interests |
|---|---|
| User | Know exactly what will be removed; confirm each target; retain other versions, knowledge and related documents; know partial failures and distinguish available files from retained information. |

## 4. Preconditions

- The specific file, version file or output can be identified.

An ambiguous reference must be resolved before confirmation is requested.

Confirmation is obtained during the flow; it is not presumed from a general request.

## 5. Trigger

The user requests file removal through conversation or uses the corresponding interface action.

Both channels require individual identification and confirmation.

## 6. Input Summary

| Input | Condition |
|---|---|
| File, version file or output | One specific target per operation. |
| Project and identification data | Distinguish the target from other versions or files. |
| Explicit individual confirmation | Required before removing the identified target. |

Confirmation for one file does not authorize removal of others.

## 7. Minimal Guarantees

- No target is removed without its individual confirmation.
- Cancelling confirmation changes neither the file nor memory.
- Other versions and files are neither removed nor modified.
- Removal does not cascade to documents that used the source.
- Acquired knowledge, its provenance and limitations are preserved.
- Actually saved extracted/OCR text from admitted files is preserved.
- Partial failure is not reported as complete removal.
- Knowledge is not erased as compensation for failure.
- Removing the current file does not promote an earlier version.
- Removal neither reverses corrections nor reactivates discarded contributions.

## 8. Success Guarantees and Output Summary

On successful completion:

- Only the confirmed file is removed and its internal temporary copies are cleaned up, if any.
- Its identity and provenance remain retained.
- The original file is identified as unavailable.
- Other versions, outputs and documents remain intact.
- The following existing information is preserved:

| Retained information | Scope |
|---|---|
| Retained document understanding | Acquired understanding and its limitations. |
| References to source content | Retained references, excerpts and provenance. |
| Extracted/OCR text | Actually saved content, version, locations, coverage and known errors or uncertainty. |
| Conversation and decisions | Retained development and agreements. |
| Bibliographic information | Retained data and relationships. |
| Other developed documents | Content built using the source, without automatic removal. |

Cleaning temporary copies does not authorize erasing these retained representations.

## 9. Main Success Scenario

1. The system identifies the name, project and specific file, version or output.
2. It clarifies ambiguity; a generic request is not interpreted as removal of all versions.
3. It displays the target and explains loss of file access, preservation of knowledge and preservation of other targets.
4. It requests individual confirmation.
5. The user confirms removal of the identified target.
6. The system removes only that file and cleans its internal temporary copies, if any.
7. It updates availability and communicates the actual outcome.

## 10. Extensions and Alternative Flows, Retained Information and Failures

If the user cancels or does not confirm at steps 4–5, the system neither removes the file nor modifies memory. The operation ends without applying removal.

| ID and origin | Condition and response | Continuation or outcome |
|---|---|---|
| A01 — Steps 1–6 | Other versions exist or several targets are to be removed. | Preserve the others. Each additional target requires its own identification and confirmation; confirmation for one does not authorize removal of another. |
| A02 — Steps 3–7 | The file has understanding, references or content used in the project. | Retain acquired document understanding, references to source content and retained excerpts, conversation, decisions, bibliographic information and other developed documents. A retained reference does not constitute current verification of the removed original. |
| A03 — Steps 1–6 | The file has related outputs, for example an editable and its PDF. | Remove only the confirmed target. Removing the editable does not automatically remove the PDF or other outputs. |
| A04 — Steps 6–7 | Removal fails or produces partial effects. | Communicate actual state without reporting complete success. Preserve knowledge and do not erase it as compensation. |
| A05 — Steps 6–7 | The current version's file is removed. | Preserve its identity and current-version status with the file unavailable. Do not promote an earlier version, under D05. |
| A06 — Subsequent CU03 | The user reincorporates a file identical to the removed one. | Restore availability and association without creating another version or duplicating understanding. Restoring an earlier version does not make it current or reverse corrections or discards. |
| A07 — Steps 3–7 | Saved extracted/OCR text from an admitted file exists. | Preserve it with provenance, version, locations, coverage and known errors or uncertainty. It may support consultation and new understanding without implying original availability or completed understanding. |
| A08 — Subsequent CU04/CU05 | Consultation or understanding needs elements that were not retained. | Request the file and communicate the limitation. Admission does not require extracting all content, and rejected files are not retained permanently. |

## 11. Business Rules and Related Use Cases

- Each file or version file requires its own confirmation, whether initiated through conversation or the interface.
- Physical availability, version identity and current status, and knowledge state are distinct dimensions.
- D05 governs current-version status and identical reincorporation.
- D06 governs retention and use of saved extracted/OCR text.
- [CU03](cu03-incorporate-document.md) restores files through reincorporation.
- [CU04](cu04-consult-document-content.md) communicates original unavailability and allows consultation of retained representations.
- [CU05](cu05-understand-document.md) may develop new understanding from sufficient retained content.
- CU13 corrects results; CU14 reversibly excludes contributions.
- This operation does not implement permanent knowledge deletion.

**UML extension points:** none have been defined for this use case. The relationships above do not automatically declare `include` or `extend`.

## 12. Special Requirements and Technology and Data Variations

Removal may start through conversation or the interface and affect a consultation file, editable, version file or output.

Individual scope and confirmation apply in all cases.

Physical removal, temporary cleanup, availability updates and failure recovery mechanisms remain to be defined. This specification does not assume a single atomic transaction across database and files.

## 13. Acceptance Criteria

| ID | Criterion |
|---|---|
| AC12.1 | Removing v1 leaves v2/v3/v4 and their knowledge intact. |
| AC12.2 | Each version requires its own confirmation, whether initiated through conversation or the interface. |
| AC12.3 | Cancellation changes neither the file nor memory. |
| AC12.4 | Access to the removed original disappears, but acquired knowledge remains identifiable and usable with its limitation. |
| AC12.5 | There is no automatic cascade to documents that used the source. |
| AC12.6 | Partial failure is communicated and does not erase knowledge as compensation. |
| AC12.7 | Removing the current file does not promote another version; identical reincorporation does not create a new version. |
| AC12.8 | Removal preserves saved extraction/OCR and their limitations, together with understanding, references and developed content. |

## 14. Traceability and Open Issues

| Reference | Relationship |
|---|---|
| [Shared rules, sections 2 and 4–6](shared-baseline.md#2-incorporation-consultation-and-understanding) | Representations, versions, provenance and content control. |
| [D05](shared-baseline.md#7-approved-functional-decisions-d01d08) | Current-version status, availability and identical reincorporation. |
| [D06](shared-baseline.md#7-approved-functional-decisions-d01d08) | Retention of extracted/OCR text and subsequent use. |
| [E10](shared-baseline.md#9-cross-case-consistency-scenarios) | Individual removal of earlier version files. |
| [E11](shared-baseline.md#9-cross-case-consistency-scenarios) | Consultation of a source whose file was removed. |
| [E12](shared-baseline.md#9-cross-case-consistency-scenarios) | Removal of the current file and restoration of its association. |
| [P05–P08](shared-baseline.md#8-pending-definitions) | Representations, states, versions and physical removal. |
| [P12](shared-baseline.md#8-pending-definitions) | Provenance and references to removed sources. |

