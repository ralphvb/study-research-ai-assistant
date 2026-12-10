# CU04 — Consult document content through conversation

**Project:** Study and Research AI Assistant — S&R AI Assistant  
**Document type:** Use Case Specification  
**Functional status:** Approved; functional baseline dated 9 December 2026.  
**Editorial status:** Final English version of the Spanish specification approved during review.  
**Implementation and verification status:** Not assessed by this specification. Acceptance criteria are specified, not executed.  
**Shared rules:** [Shared functional baseline and decisions](shared-baseline.md).

## 1. Goal in Context

The user wants to access a document or locate specific content through a conversational request.

The system identifies the corresponding document and version and presents the file or passage with its provenance, location and limitations.

When the original file has been removed, the system may consult retained representations—knowledge, excerpts and saved extracted/OCR text—identifying what it uses without presenting these as access to the original.

## 2. Scope and Level

| Field | Definition |
|---|---|
| Scope | S&R AI Assistant as a whole system, viewed through its interaction with the user. |
| Level | User goal. |
| Start | The user requests consultation of a document or content through conversation. |
| Successful boundary | The file or passage is identified and presented with its version, provenance, location and applicable limitations. |

Consultation provides access to or locates content. Interpreting it within the requested scope and retaining new understanding belong to [CU05](cu05-understand-document.md). Modifying a document belongs to [CU09](cu09-modify-working-document.md).

## 3. Primary Actor and Stakeholders and Interests

**Primary actor:** the user developing a study or research project.

| Stakeholder | Protected interests |
|---|---|
| User | Consult the correct document and version; locate content without mandatory prior selection in the interface; know its provenance and limitations; distinguish the original from retained representations and avoid invented content or silent substitutions. |

## 4. Preconditions

- The project is open.
- The document was previously admitted.

Prior document understanding is not required to consult the content.

Physical availability of the original is not an absolute precondition: if it was removed, retained information may be consulted according to its coverage and limitations.

## 5. Trigger

The user requests through conversation to consult a document, access its file or locate a passage.

## 6. Input Summary

| Input | Condition |
|---|---|
| Conversational request | Required. |
| Relevant context | Resolves references to the document and requested content. |
| Specified version or scope | Respected when supplied; may be resolved from context when sufficiently clear. |

The user is not required to select the document in an interface control beforehand.

## 7. Minimal Guarantees

- The requested version is respected without silently replacing it with another.
- Multiple plausible interpretations are clarified before consultation.
- Access to a removed or inaccessible original is not simulated.
- Retained representations are identified with their provenance and limitations.
- Inaccessible text is neither invented nor reconstructed as if it were original content.
- Search results limited by partial extraction are reported with that scope.
- Consultation does not modify the document, create versions or automatically generate full understanding.
- Initial incorporation does not execute this consultation automatically.

## 8. Success Guarantees and Output Summary

| Situation | Outcome |
|---|---|
| Available file | Access to the identified file, respecting the requested version. |
| Located passage | Content presented with its document, version, location and provenance. |
| Removed original with sufficient retained information | Consultation of the retained representation, identifying its nature, coverage and limitations. |

When necessary elements are missing, the system communicates that limitation. It does not report completed consultation if the available content does not support it.

## 9. Main Success Scenario

1. The user requests document consultation or content location through conversation.
2. The system identifies the document and requested content using the message and context, resolving references such as “that book” or “the proposal.” If multiple interpretations are plausible, it requests clarification before consultation.
3. The system determines the requested version. It uses the current version when context is clear and no other version is specified.
4. The system checks availability and retrieves the file or locates the passage. If the original was removed, it identifies retained representations and their limitations before using them.
5. The system presents the result with the applicable document, version, provenance and location.
6. The system communicates access, extraction or location limitations.

In Word documents, location does not depend exclusively on page numbers.

## 10. Extensions and Alternative Flows and Failures

| ID and origin | Condition and response | Continuation or outcome |
|---|---|---|
| A01 — Steps 2–4 | Document identification reveals that it has not yet been admitted or that admission remains pending. | Admission must be completed through CU01/CU03 before consultation as an incorporated document. The requested consultation can then resume. |
| A02 — Steps 3–4 | The original file was removed. The system does not silently substitute another version or simulate original access. It identifies available understanding, excerpts and extracted/OCR text. | If retained information supports the request, continue to step 5, identifying the representation and its limitations. If images, visual layout or other unretained elements are needed, request the file and communicate which part cannot be resolved. |
| A03 — Steps 4–6 | The requested passage is not found. The system checks and reports whether extraction problems limited the search. | Report that the passage could not be located and the scope of the search performed, without presenting a partial search as a check of the whole document. |
| A04 — Steps 4–6 | Necessary text is inaccessible. The system explains the limitation. | Do not invent the passage or reconstruct it as original content. Communicate what prevents completion of the consultation. |
| A05 — Step 5 | The integrated preview does not support the available file. | Offer access to the file for external opening and communicate the display limitation. |
| A06 — Steps 1–6 | The request includes interpreting or analyzing content. | Coordinate CU05 within the requested scope, without requiring the user to distinguish internal categories or submit an equivalent additional request. Consultation alone is not presented as full understanding. |

## 11. Business Rules and Related Use Cases

- Incorporation, consultation and understanding are distinct operations.
- An admitted document may be consulted before any understanding has been retained.
- The document and scope are identified through conversation.
- Unresolved ambiguity leaves identification pending; after clarification, resume step 2.
- D05 separates identity and current-version status from physical availability. Removing the current file does not promote another version.
- D06 allows consultation of actually saved extracted/OCR text, respecting provenance and limitations.
- Retaining extracted text does not mean it has been understood.
- [CU03](cu03-incorporate-document.md) incorporates or restores files; CU05 interprets content; [CU06](cu06-develop-project-through-conversation.md) uses consulted material to develop the project; [CU12](cu12-remove-file-or-version.md) removes files individually.

**UML extension points:** none have been defined for this use case. Coordination with CU05 does not automatically declare an `include` or `extend` relationship.

## 12. Special Requirements and Technology and Data Variations

Location must respect the characteristics of the format. In Word, it cannot depend exclusively on pagination.

Distinguish:

- Available original file.
- Retained excerpts.
- Digitally extracted text.
- OCR text.
- Retained understanding, identified as such.

Coverage, known errors and locations must be communicated according to the representation used.

Concrete location, retrieval and representation mechanisms remain to be defined. This specification does not prescribe a search technology or a definitive location scheme.

## 13. Acceptance Criteria

| ID | Criterion |
|---|---|
| AC04.1 | Consultation starts through conversation without mandatory prior selection in the interface. |
| AC04.2 | An admitted document can be consulted before any understanding has been recorded. |
| AC04.3 | The specified version is respected without silent substitution. |
| AC04.4 | Consultation does not modify the document, create versions or automatically generate full understanding. |
| AC04.5 | Initial upload does not trigger CU04/CU05. |
| AC04.6 | Retained extracted text can be consulted after file removal without representing it as access to the original or hiding its coverage and known errors. |

## 14. Traceability and Open Issues

| Reference | Relationship |
|---|---|
| [Shared rules, sections 2, 4 and 6](shared-baseline.md#2-incorporation-consultation-and-understanding) | Separation of operations, versions, provenance and content control. |
| [D05](shared-baseline.md#7-approved-functional-decisions-d01d08) | Identity and current-version status separate from physical availability. |
| [D06](shared-baseline.md#7-approved-functional-decisions-d01d08) | Consultation using retained extracted/OCR text. |
| [E03](shared-baseline.md#9-cross-case-consistency-scenarios) | Consultation of an admitted document without previous understanding. |
| [E11](shared-baseline.md#9-cross-case-consistency-scenarios) | Consultation of a source whose file was removed. |
| [E12](shared-baseline.md#9-cross-case-consistency-scenarios) | Respect for the current version's identity and availability after its file is removed. |
| [P05](shared-baseline.md#8-pending-definitions) | Extraction, coverage and document locations. |
| [P07](shared-baseline.md#8-pending-definitions) | Relationship between versions and locations. |

