# CU07 — Research external sources

**Project:** Study and Research AI Assistant — S&R AI Assistant  
**Document type:** Use Case Specification  
**Functional status:** Approved; functional baseline dated 9 December 2026.  
**Editorial status:** Final English version of the Spanish specification approved during review.  
**Implementation and verification status:** Not assessed by this specification. Acceptance criteria are specified, not executed.  
**Shared rules:** [Shared functional baseline and decisions](shared-baseline.md).

## 1. Goal in Context

The user wants to substantiate, extend, verify or contrast project development through external evidence.

Research answers a concrete question and distinguishes located material from content actually consulted. Findings may support, qualify or contradict existing arguments.

The system retains evidence and its provenance and communicates a substantiated, partial or unverifiable result according to what it could establish.

## 2. Scope and Level

| Field | Definition |
|---|---|
| Scope | S&R AI Assistant as a whole system, viewed through its interaction with the user. |
| Level | User goal concerning a concrete research question. |
| Start | An explicit research request or a need for evidence within a requested task. |
| Closure boundary | Results communicated with sources, evidence, limitations and a retained record according to what was actually obtained. |

Recording a source does not automatically incorporate its file or modify an editable's bibliography. Those actions follow [CU03](cu03-incorporate-document.md) and [CU09](cu09-modify-working-document.md) when included in the request.

## 3. Primary Actor and Stakeholders and Interests

**Primary actor:** the user developing a study or research project.

| Stakeholder | Protected interests |
|---|---|
| User | Obtain relevant evidence; know contradictions, uncertainty and access limitations; distinguish initial and added sources; avoid invented attributions and indefinite searching. |

## 4. Preconditions

- The research question is related to the project purpose.
- Consultation restrictions specified by the user are identified.

The user is not required to supply specific external sources, and full text need not be accessible for every source.

## 5. Trigger

- The user explicitly requests research; or
- Within a requested task, information needs substantiation, updating, verification or contrast.

Implicit research remains within the task's scope and respects user restrictions.

## 6. Input Summary

| Input | Condition |
|---|---|
| Research question | Defines what needs to be established. |
| Purpose and context | Allow relevance evaluation and connection of findings. |
| Available materials and initial sources | Supply prior evidence and questions requiring contrast. |
| Consultation restrictions | Bound permitted sources or actions. |
| Configured operational limits | Bound searching; concrete values remain pending under P13. |

## 7. Minimal Guarantees

- Consultation restrictions are respected.
- Initial sources are not automatically replaced.
- Located references, consulted content and full text actually read remain distinct.
- Metadata and evidence are not invented.
- Contradictions and absent support are retained.
- Lack of access is distinguished from absence of evidence.
- Failure to find support does not prove that support does not exist.
- Recording a source is not presented as incorporating its file.
- Search closure and its limitations are communicated.

## 8. Closure Guarantees and Output Summary

| Outcome | Information communicated |
|---|---|
| Substantiated | Supported findings, consulted sources and limitations. |
| Partial | Established points, pending questions and missing evidence. |
| Unverifiable | Attempts, obstacles and options for continuation. |

Retain the sources used, their provenance, consultation level, evidence, contradictions and contribution to the project.

Closing the search does not imply that the question was resolved or the initial position confirmed.

## 9. Main Success Scenario

1. The system formulates the question requiring evidence.
2. It reviews what available sources establish and what requires verification or contrast.
3. It locates and evaluates relevant sources and their quality, prioritizing originals where appropriate.
4. It consults accessible content and records what was actually read.
5. It contrasts findings with project readings and arguments, retaining contradictions and limitations.
6. It presents findings with references and limitations.
7. It retains the sources used, evidence, provenance and their contribution.

## 10. Extensions and Alternative Flows, Restrictions and Search Closure

| ID and origin | Condition and response | Continuation or outcome |
|---|---|---|
| A01 — Steps 1–3 | The task requires substantiation, updating or contrast without a separate search request. | Research within the requested scope and its restrictions without requiring an equivalent additional request. |
| A02 — Steps 2–4 | The user specifies, for example: “Use only these documents.” | Respect the restriction. If materials are insufficient, communicate the limitation without searching externally beyond what is permitted. |
| A03 — Steps 3–5 | Sources complement or contradict the initial ones. | Distinguish initial and added sources; do not automatically replace earlier ones or search only for confirmation. |
| A04 — Steps 4–7 | Access or reading has different scopes. | Record located reference, consulted abstract, consulted sections or excerpts, or full text read. Availability does not equal full reading. |
| A05 — Steps 4–7 | Metadata is incomplete or consultation is partial. | Verify when possible, identify unknown data and do not attribute abstract-only knowledge to the full text. |
| A06 — Steps 6–7 | Research is retained. | Record sources and evidence without automatically incorporating files or modifying bibliography. Requested changes follow CU09. |
| A07 — Steps 3–7 | Evidence supports an answer with limits, permits only a partial answer, a restriction or limit is reached, or failures prevent continuation after permitted retries. | Close under D02 and communicate the outcome through A08, retaining what was obtained. |
| A08 — Steps 6–7 | Closure must be communicated. | Present a substantiated, partial or unverifiable result with applicable evidence, pending work, limitations and options. |
| A09 — Steps 3–7 | Sufficient support is not found or a necessary source cannot be accessed. | Distinguish these problems without inferring nonexistence or contradiction. Retain findings and allow narrowing the question, supplying materials or extending the search. |
| A10 — Steps 6–7 | A useful source whose file can be incorporated is located. | Offer individual incorporation. If a prior request already included “locate and incorporate,” clarify only missing information or ambiguity and apply CU03 with a document type and evaluation. |
| A11 — Steps 4–7 | Only a reference or abstract exists without an accessible file. | Retain the record without reporting incorporation. Later incorporation does not automatically generate full understanding either. |

## 11. Business Rules and Related Use Cases

- D02 governs closure according to evidence, access and limits.
- D03 governs incorporation of external files.
- Source claims, interpretations and proposals remain distinguishable.
- Relevance and quality are evaluated according to the question.
- [CU06](cu06-develop-project-through-conversation.md) initiates and uses research.
- CU03 incorporates files when the request includes that action.
- CU09 integrates content or bibliography into documents.
- [CU13](cu13-review-and-correct-results.md) reviews supporting evidence, attributions and results.

**UML extension points:** none have been defined. These relationships do not automatically declare `include` or `extend`.

## 12. Special Requirements and Technology and Data Variations

The use case covers bibliographic references, abstracts, excerpts, sections and full text with differing levels of access.

The record must connect findings to their evidence and identify the actual scope of consultation.

Bibliographic fields and time, query, cost and retry limits remain to be defined. No search engine, provider or integration is prescribed.

## 13. Acceptance Criteria

| ID | Criterion |
|---|---|
| AC07.1 | Research answers a concrete project question and respects restrictions. |
| AC07.2 | A located reference is not presented as a fully consulted work. |
| AC07.3 | Initial versus added provenance and source versus interpretation remain distinguishable. |
| AC07.4 | Contradictions and absent support are retained without manufacturing a favorable conclusion. |
| AC07.5 | The record identifies the evidence supporting the presented findings. |
| AC07.6 | Searching concludes with a substantiated, partial or unverifiable result and communicates limitations without indefinite research. |
| AC07.7 | Lack of access is distinguished from absence of evidence, and a located source is not incorporated without a request that includes incorporation. |

## 14. Traceability and Open Issues

| Reference | Relationship |
|---|---|
| [Shared rules, section 6](shared-baseline.md#6-research-content-control-and-authorization) | Research, provenance, content control and authorization. |
| [D02](shared-baseline.md#7-approved-functional-decisions-d01d08) | Closure and communication of results. |
| [D03](shared-baseline.md#7-approved-functional-decisions-d01d08) | Incorporation of external files. |
| [E08](shared-baseline.md#9-cross-case-consistency-scenarios) | Researching a claim during development. |
| [P12](shared-baseline.md#8-pending-definitions) | Metadata, provenance, access and verification. |
| [P13](shared-baseline.md#8-pending-definitions) | Resources, operational limits and integrations. |

