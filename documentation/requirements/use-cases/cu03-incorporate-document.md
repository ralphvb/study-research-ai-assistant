# CU03 — Incorporate a document

**Project:** Study and Research AI Assistant — S&R AI Assistant  
**Document type:** Use Case Specification  
**Functional status:** Approved; functional baseline dated 9 December 2026.  
**Editorial status:** Final English version of the Spanish specification approved during review.  
**Implementation and verification status:** Not assessed by this specification. Acceptance criteria are specified, not executed.  
**Shared rules:** [Shared functional baseline and decisions](shared-baseline.md).

## 1. Goal in Context

The user wants to incorporate one relevant file into an existing project.

The system identifies whether it belongs to a new document, continues an existing document or is identical to the file of a known version. Incorporation preserves the document and version association without automatically generating understanding.

## 2. Scope and Level

| Field | Definition |
|---|---|
| Scope | S&R AI Assistant as a whole system, viewed through its interaction with the user. |
| Level | User goal. |
| Start | The user requests incorporation of a file into an identified project. |
| Successful boundary | The accepted file is available and associated with the corresponding document and version, or an existing identical version is recognized without duplication. |

Subsequent consultation and understanding belong to [CU04](cu04-consult-document-content.md) and [CU05](cu05-understand-document.md). External source discovery belongs to [CU07](cu07-research-external-sources.md) and may lead to this operation when the request includes incorporating the file.

## 3. Primary Actor and Stakeholders and Interests

**Primary actor:** the user developing a study or research project.

| Stakeholder | Protected interests |
|---|---|
| User | Incorporate the file into the correct project; know whether it is accepted, rejected or pending; retain earlier versions; avoid duplicates, overwrites and ambiguous associations; keep existing work usable when failures occur. |

## 4. Preconditions

- The project is open.
- The destination project is identified.

File relevance and its relationship to existing documents or versions are checked during the flow.

## 5. Trigger

The user requests incorporation of a selected file.

A prior request to locate and incorporate an external file also expresses that intent, under D03.

## 6. Input Summary

| Input | Condition |
|---|---|
| One PDF, DOC or DOCX file | Required. |
| Document type | Required. |
| Project purpose | Reference for relevance evaluation. |
| Request and relevant context | Information used to identify the document, its continuity and the corresponding version. |

The user does not need to supply the next version number.

## 7. Minimal Guarantees

- Rejected, pending or failed incorporation does not block conversation or existing documents.
- Partial saving is not reported as completed incorporation.
- A matching filename does not authorize overwriting a file.
- An ambiguous relationship is clarified before versions are associated.
- An identical file does not create another version merely because it is incorporated again.
- Retained corrections and discards are not reversed when a file is restored.
- No permanent copy of a rejected file is retained.
- Incorporation does not automatically produce document understanding or attribute an earlier version's understanding to new content.

## 8. Success Guarantees and Output Summary

The successful outcome depends on the identified relationship:

| Situation | Outcome |
|---|---|
| New document | The accepted file is saved and associated with the project, with its document and version identity. |
| Continuation of a document | The system assigns the next version and makes it current after successful incorporation, retaining earlier versions. |
| Identical file already available | The existing version is recognized without duplicating the file, association or version. |
| Identical file previously removed | Availability and association are restored without creating another version, duplicating understanding or altering corrections and discards. |

Known limitations are retained and actual availability is communicated. Restoring an earlier version does not make it current.

## 9. Main Success Scenario

1. The user selects a file, specifies its document type and requests incorporation into the project.
2. The system validates the inputs.
3. The system uses the request, file and context to identify its relationship to existing documents and versions.
4. The system obtains sufficient evidence and accepts its relevance to the purpose, applying the admission rules shared with CU01.
5. The system saves the file, its document and version association, and known limitations. For a continuation, it assigns the next version.
6. For a successfully incorporated continuation, the system makes the new version current and retains earlier versions.
7. The system confirms the outcome and the file's availability in the project.

Identical files follow A01 or A02 according to their availability.

## 10. Extensions and Alternative Flows and Failures

| ID and origin | Condition and response | Continuation or outcome |
|---|---|---|
| A01 — Step 3 | The file is identical to one already available. The system identifies the existing version and avoids duplicating the file or association. It does not silently change its name, type or retained understanding. | Communicate the available version through step 7. Do not create another version. |
| A02 — Steps 3–6 | The file is identical to that of a version whose file was removed. The system restores its availability and association. | Communicate the outcome through step 7 without creating another version or duplicating understanding. An earlier version is not promoted to current. Respect subsequent corrections and discards. |
| A03 — Step 3 | The filename matches but the content differs. The system does not overwrite based on that match and identifies whether this is a continuation or another document. | If the relationship is clear, continue to step 4. If ambiguous, request clarification before associating versions and resume identification. |
| A04 — Step 3 | Content is similar but not identical. Translations, editions or distinct documents may be involved. | Do not infer identity from similarity alone. Resolve the relationship using the file and context; clarify if necessary and continue to step 4. |
| A05 — Steps 5–6 | The user does not supply a version number for a recognizable continuation. | The system assigns the next number. Incorporation continues without requiring the user to provide that numbering. |
| A06 — Step 4 | The file is a new version of a previously accepted document. | Evaluate the new content. Earlier admission neither guarantees acceptance nor automatically transfers understanding or coverage. If accepted, continue to step 5. |
| A07 — Steps 2–7 | Incorporation is rejected, remains pending or fails. Apply CU01 rules for uncertain evaluation, partial extraction and failures when relevant. | Communicate the actual state and keep the existing project usable. Insufficient evidence is not presented as established irrelevance. Partial saving is not reported as success; check previous effects before retrying. |
| A08 — Steps 1–4 | The file comes from external research. The system checks that the request includes incorporation and follows this flow with a document type and evaluation. | A prior explicit instruction is sufficient; clarify only missing information or ambiguity. If only a reference or abstract exists without an accessible file, retain the research record without reporting incorporation. |

## 11. Business Rules and Related Use Cases

- Incorporate one file at a time.
- Document type guides evaluation but does not establish relevance.
- Apply [CU01](cu01-create-project.md) rules for thematic or functional relationships, insufficient evidence and partial recovery of content.
- Filename alone does not determine identity or continuity.
- A derived document and a new version of the same document are distinct relationships.
- Readings and references remain linked to the version actually consulted.
- CU04 and CU05 provide subsequent document consultation and understanding.
- CU07 locates external sources; D03 determines when their incorporation is included in the request.
- [CU12](cu12-remove-file-or-version.md) removes files individually; D05 governs identical reincorporation.

**UML extension points:** none have been defined for this use case. Sharing rules with CU01 does not automatically declare an `include` or `extend` relationship.

## 12. Special Requirements and Technology and Data Variations

The planned variations are PDF, DOC and DOCX, with digital extraction, OCR or a combination depending on the content.

Technical identification of identical files, version comparison and recovery mechanisms remain design work. This specification does not prescribe algorithms, similarity thresholds or a concrete incremental-save policy.

## 13. Acceptance Criteria

| ID | Criterion |
|---|---|
| AC03.1 | A relevant file is incorporated without automatically producing document understanding. |
| AC03.2 | Failed or pending incorporation does not block conversation or existing documents. |
| AC03.3 | Incorporating an identical file does not create another version. |
| AC03.4 | A recognizable continuation receives the next version even if the user does not number it. |
| AC03.5 | An ambiguous relationship is clarified before versions are associated. |
| AC03.6 | A new version does not automatically inherit its predecessor's understanding or coverage. |
| AC03.7 | An external file is incorporated only when the request includes incorporation and follows CU03 with a document type and evaluation; a reference or abstract without a file is not presented as an incorporated document. |

## 14. Traceability and Open Issues

| Reference | Relationship |
|---|---|
| [Shared rules, sections 2 and 4](shared-baseline.md#2-incorporation-consultation-and-understanding) | Admission, separation of operations, versions and provenance. |
| [D03](shared-baseline.md#7-approved-functional-decisions-d01d08) | Incorporation of externally located files. |
| [D05](shared-baseline.md#7-approved-functional-decisions-d01d08) | Restoration of identical files without duplicating versions or altering current-version status. |
| [E03](shared-baseline.md#9-cross-case-consistency-scenarios) | Admitted document without automatic understanding. |
| [E04](shared-baseline.md#9-cross-case-consistency-scenarios) | Admission with partial OCR and sufficient evidence. |
| [E06](shared-baseline.md#9-cross-case-consistency-scenarios) | New version supplied by the user. |
| [E12](shared-baseline.md#9-cross-case-consistency-scenarios) | Restoration of the association after a file is removed. |
| [P02/P04](shared-baseline.md#8-pending-definitions) | Document types and relevance criteria. |
| [P05](shared-baseline.md#8-pending-definitions) | Extraction, OCR and coverage. |
| [P06/P07](shared-baseline.md#8-pending-definitions) | Recovery, technical identity and versioning. |

