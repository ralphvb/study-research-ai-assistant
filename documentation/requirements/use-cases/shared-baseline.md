# Shared functional baseline and decisions

**Project:** Study and Research AI Assistant — S&R AI Assistant.  
**Functional status:** Shared rules and decisions D01–D08 approved; functional baseline dated 9 December 2026.  
**Document status:** Approved; final English version.  
**Related use cases:** CU01–CU14, available in the [use case catalog](README.md#catalog).

This file defines the functional rules shared by the fourteen use case specifications. It brings together decisions D01–D08, pending definitions and scenarios E01–E14.

The individual specifications detail how these rules apply to each user goal. Together, they form the functional specification of the use case set and must remain consistent.

The groupings in this file organize the information; they do not create new requirement identifiers by themselves.

## 1. Project purpose and identity

- Each project has a name and a study or research purpose.
- Its purpose cannot be replaced by a different direction. Coherent expansion is allowed.
- An academic request may nevertheless belong to another project. A thesis project cannot be converted into an unrelated master's assignment.
- Objectives, arguments and sections may be refined within the existing purpose; this is not purpose replacement.
- The thesis is the first real validation case. The product and its use cases also serve other study and research projects.

## 2. Incorporation, consultation and understanding

| Operation | Trigger | Scope | Result |
|---|---|---|---|
| Incorporation, CU01/CU03 | Creation with an attachment or individual incorporation with a document type. | Obtain sufficient evidence and assess the relationship to the purpose. | Accepted and saved, rejected or pending file. |
| Consultation, CU04 | A conversational request after admission. | Access a file or locate specific content. | Identified file or passage with limitations. |
| Understanding, CU05 | A conversational request after admission. | Interpret the requested scope and integrate understanding. | Response and retained understanding. |

- Incorporating a file does not automatically produce full or section-level document understanding.
- Extraction and OCR needed for relevance evaluation do not establish full understanding. Evaluation may expand when evidence is insufficient.
- Incorporation handles one file at a time. An admitted file may have no requested understanding yet.
- Consultation and analysis begin through conversation without mandatory prior document selection in the interface.
- The interface supports incorporation, listing and individual file removal; removal requires confirmation.
- Absence of a table of contents alone does not justify rejection; other evidence may establish relevance.
- Relevance may be thematic or functional. A presentation template may be relevant without discussing the research topic.
- Retained extracted/OCR text is distinct from both an available original and completed understanding.

## 3. Document formats, development and presentation

- Planned formats for this stage are DOCX, DOC and PDF.
- DOCX is the default editable format; DOC is an editable compatibility alternative.
- Generate PDF from an identified editable version. Do not directly edit a PDF as the working document.
- A project may contain one or several documents. Do not require one file per section or one universal principal document.
- A provisional editable may begin without a specific template and may contain outlines or incomplete sections.
- APA is the presentation base. Apply explicit or institutional instructions to their specified aspects and APA to the remaining aspects. Clarify conflicts without an established priority.
- The APA edition and verifiable presentation profile remain pending under P01/P11.
- A later format or template can adapt existing work without restarting the research.

## 4. Versions and provenance

- The assistant manages versions of its own changes and user-supplied files. The user need not know or supply the next version number.
- Use the file and context to identify continuity; clarify ambiguity. Filename alone does not authorize overwriting.
- An identical known file does not generate another version merely because it is incorporated again.
- Retain prior versions until the user individually removes a particular file through CU12.
- A new version becomes current only after successful incorporation or modification and saving. Failure does not replace the prior version with an incomplete one.
- A successfully saved partial draft is valid progress, distinct from an incomplete result of a failed save. Obtaining or converting an output alone does not create a new editorial version; outputs remain linked to their source version.
- Readings and references remain linked to the version actually consulted; do not automatically attribute them to newer content.
- References to source content retain the provenance needed to relate results to consulted content, including available excerpts and locations and their limitations.
- A new document derived from another document differs from a new version of that same document. The concrete intent determines the relationship.
- File availability, version identity/current status, and the corrected or discarded state of retained contributions are distinct.
- Removing the current file does not promote an earlier version. Identical reincorporation restores the association without duplicating the version or undoing corrections or discards.

## 5. Persistence, continuity, cancellation and resumption

- Automatically retain work in progress after each completed exchange and documentary changes that were successfully saved.
- Retention does not depend on completing a section or explicitly asking to save at session end. Saved work survives local closing and restarting.
- Retaining available creation-form inputs for correction does not by itself establish recovery of an unfinished project-creation request after restart (CU01).
- Conversation retains dialogue development; the editable retains documentary text; work state retains decisions, alternatives and pending tasks.
- Project continuity information retains the decisions, alternatives, corrections and pending work needed to resume the project. It does not replace the complete history or full document content.
- Acquired document understanding is retained with its consulted version, coverage, limitations and references. This understanding is distinct from the text of the working document.
- Processing, saving and integration may reach different states. Report those differences when an operation fails or remains incomplete.
- Retrieving information does not require sending everything to the model. Context selection respects project, version, corrections and discarded contributions.
- Cancellation stops new actions and preserves validly saved results. A call returning after cancellation does not apply late changes or chain further operations.
- Before resuming, check completed effects and the current relevance of documents, instructions and knowledge.
- Cancelling the removal confirmation in CU12 makes no file or memory changes. Cancelling a task under D07 stops new actions and does not automatically undo effects already validly completed.
- Execution remains local, with independent data and configuration per computer. Real-time synchronization has not been agreed.

## 6. Research, content control and authorization

- One user request can coordinate reading, research, drafting and editing without requiring enumeration of every internal operation.
- External research can begin explicitly or when necessary to substantiate, verify or contrast requested work, respecting user restrictions.
- Distinguish initial and added sources; located and actually consulted content; source claims, interpretations and proposals.
- Earlier acceptance does not prevent correcting a subsequently discovered actual error.
- After correction, the superseded earlier interpretation is not reused as current. The corrected interpretation and any remaining doubt retain their actual state during reopening, summarization and context retrieval (CU02/CU13).
- A specific claim that cannot be verified remains pending review and is not used as a confirmed fact.
- Coherent content expansion is progressive development, not necessarily correction of an error.
- Proposals do not become approved decisions just because they were drafted or saved.
- CU12 removes files; CU13 corrects results; CU14 reversibly excludes contributions from active work. Their purposes remain separate.
- File removal requires individual confirmation. Discard requires confirmation. A clear explicit recovery request does not require a second confirmation.
- Authorization for a requested compound task covers its included operations; it does not eliminate the specific confirmations required by CU12 or the discard flow of CU14.

## 7. Approved functional decisions D01–D08

D01–D08 are approved functional decisions applicable to the indicated use cases. The table relates each decision to its resolution and acceptance criteria. They are neither pending questions nor architectural ADRs.

| ID | Cases | Approved resolution | Linked acceptance criteria |
|---|---|---|---|
| D01 | CU01/CU06 | Continue within the purpose; integrate coherent expansions and retain their contribution; clarify an ambiguous relationship; identify another objective and offer a separate project without automatic creation. | AC06.5–AC06.6 |
| D02 | CU07 | Close research with a substantiated, partial or unverifiable answer according to evidence, access and configured limits. Retain findings and continuation options; distinguish lack of access from absence of evidence. | AC07.6–AC07.7 |
| D03 | CU07/CU03 | Incorporate an external file only when included in the request, with CU03 type and evaluation. A prior explicit instruction supplies intent; a reference or abstract without a file is not incorporation. | AC03.7, AC07.7 |
| D04 | CU13/CU09 | A specifically questioned claim without sufficient evidence remains pending and unconfirmed. Apply verifiable corrections; report the actual scope when application or saving remains incomplete. | AC13.6 |
| D05 | CU12/CU03/CU04 | Separate current status and identity from physical availability. Removal does not promote another version. Identical reincorporation restores association without a new version or reversal of corrections and discards. | AC12.7 |
| D06 | CU12/CU04/CU05 | Preserve saved extraction/OCR from admitted files and allow consultation and understanding with explicit limitations. This neither requires full extraction during admission nor creates understanding automatically. | AC04.6, AC05.7, AC12.8 |
| D07 | CU02/CU05/CU06/CU08–CU11 | Cancellation stops new actions, preserves valid saves and suppresses late changes. Resumption checks completed effects and relevant changes without automatic repetition or rollback. | AC02.6, AC05.7, AC06.7 |
| D08 | CU14/CU02/CU06 | Consultation does not reactivate; explicit recovery checks compatibility with corrections and doubts. No automatic documentary modification. Failures preserve content and report the actual state. | AC14.6–AC14.7 |

## 8. Pending definitions

These areas require further definition for design, implementation or verification. Their codes identify the topics described in the table; they do not replace approved functional agreements and are not identifiers of implemented requirements.

| Area | Remaining definition | Cases |
|---|---|---|
| P01/P11 — Presentation and outputs | APA edition, verifiable editorial rules, supported elements and fidelity levels. | CU08–CU11 |
| P02/P04 — Types and relevance | Document-type list, sufficient evidence criteria and expansion evaluation. D01 already defines ambiguous-expansion interaction. | CU01/CU03/CU06 |
| P05 — Extraction | Languages, OCR, mixed documents, tables/images, coverage, Word locations and reading failures. D06 already defines retention after removal. | CU01/CU03–CU05/CU12 |
| P06 — States and recovery | Concrete states, saves, temporary cleanup, prior-effect recognition, compensation and technical recovery. D07 already defines cancellation/resumption behavior. | Cases with persistent operations |
| P07 — Versions | Recoverable version creation versus incremental saves, file identity, change comparison and reference/coverage migration or invalidation. | CU03/CU05/CU08–CU12 |
| P08 — Removal | Physical removal, temporary copies and failure recovery. Individual scope and knowledge retention are already agreed under CU12/D05/D06. | CU12 |
| P09/P10 — Persistence and context | Representation of work and project continuity information, its persistence, context selection, token budget and history access. Survival after restart is already required. | CU02/CU05/CU06/CU13/CU14 |
| P11 — Quality | Correction evidence, effect review, conversion verification and review/acceptance states. D04 already defines incomplete review/correction. | CU05/CU07/CU09–CU14 |
| P12 — Sources | Bibliographic fields, unknown data, provenance, access, verification and versioned references. D03 already defines external incorporation. | CU04/CU05/CU07/CU09/CU12/CU13 |
| P13 — Operation | Resources, costs, latency and concrete search, processing and conversion limits; later integration choices. D02 already defines closure reporting. | CU05/CU07/CU10/CU11 |
| P14 — Acceptance | Turn scenarios into executable verification when implementation exists and complete requirements traceability. | CU01–CU14 |

The conceptual model must account for versions, available/removed files, preserved provenance, active knowledge and unfinished work. This need does not approve physical classes, tables or architecture.

Concepts and their relationships must be defined and justified from documented functional needs. Class names, tables and persistence mechanisms will be decided during design; one class per use case or one table per concept is not assumed.

## 9. Cross-case consistency scenarios

E01–E14 describe the expected consistency between use cases. They are documentary scenarios, not records of executed application tests.

| ID | Scenario | Cases | Required behavior |
|---|---|---|---|
| E01 | Create without a file. | CU01/CU02/CU06 | Valid purpose, active project and conversation available. |
| E02 | Create with a rejected attachment. | CU01 | Retain the form; do not silently create without the attachment; allow explicit removal. |
| E03 | Admit a book without analysis. | CU03/CU04/CU05 | Admission evaluates relevance; consultation and understanding require subsequent conversational requests. |
| E04 | Partial OCR. | CU03/CU05 | Sufficient evidence may support admission; later understanding reports covered and inaccessible parts. |
| E05 | Resume unfinished work another day. | CU02/CU06/CU08/CU09 | Recover conversation, draft and continuation point without requiring a finished section. |
| E06 | User supplies a modified thesis. | CU03/CU09 | Identify continuity and assign a version; clarify ambiguity and preserve predecessors. |
| E07 | Institutional format arrives later. | CU08/CU09/CU10/CU11 | Adapt the provisional document, retain its prior version and export from the selected version. |
| E08 | Research a claim. | CU06/CU07/CU13 | Search within the task and restrictions; distinguish access and evidence and report contradictions. |
| E09 | Discover an accepted error later. | CU13/CU09 | Correct and review dependencies without changing purpose or silently rewriting history. |
| E10 | Remove thesis v1, then v2. | CU12/CU02 | Confirm each file individually; preserve v3/v4 and knowledge. |
| E11 | Consult a removed source. | CU12/CU04/CU05 | Identify original unavailability and retained representations without simulating current original verification. |
| E12 | Remove the current version's file. | CU12/CU04/CU03 | Preserve other versions, distinguish current status from availability and restore the association on identical reincorporation. |
| E13 | Discard and reopen. | CU14/CU02/CU06 | Preserve the contribution but exclude it from automatic current use; consultation does not reactivate it. |
| E14 | Switch from thesis to another assignment. | CU06/CU01 | Preserve purpose and project isolation; offer the appropriate separate project. |

## 10. Interpretation and documentation boundaries

- The fourteen specifications and these shared rules form the functional specification of the use case set. The indicated behaviors and decisions are approved.
- The 87 acceptance criteria and scenarios E01–E14 express required behavior, not execution results.
- No fictitious links to requirements, code or tests that have not yet been checked are assigned.
- The [public format references](README.md#format-references) are collected in the README in this directory. The documentation structure is a project adaptation and does not claim full standards conformance.
- Approval of the use cases does not complete all requirements, models or architectural decisions or initiate an implementation phase.
- Traceability will be extended through references to actual documents, code revisions and evidence as the project progresses.
