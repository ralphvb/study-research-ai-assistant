# Requirements Traceability

This document connects the product scope, functional requirements, use cases,
design, diagrams, and planned verification for the Study and Research AI
Assistant.

The [product purpose and scope](../product/purpose-and-scope.md) defines the
academic use and project boundaries. The
[functional specification](functional-specification.md) defines the requirements
and acceptance criteria. The [use-case catalog](use-cases-guide.md) describes the
user goals and scenarios. The [architecture](../design/architecture.md) and
[components and interfaces](../design/components-and-interfaces.md) describe
how the application supports them. The [diagram guide](../design/diagram-guide.md)
explains the related views.

## Requirement coverage

Each row connects a requirement to the use cases, contracts, and diagrams that
support it. The planned checks describe representative scenarios and their
expected results. The functional specification contains the full acceptance
criteria.

| Requirement | Use cases | Design and related views | Planned check and expected result |
| --- | --- | --- | --- |
| [R1. Create an academic project](functional-specification.md#r1-create-an-academic-project) | [UC-01](use-cases/uc-01-create-an-academic-project.md) | [Project creation contract](../design/components-and-interfaces.md#3-create-a-project-and-incorporate-a-document) · [Project work and sources ER model](../design/diagrams/entity-relationship/project-work-and-sources.md) | Submit a valid academic purpose with an unrelated initial attachment. The assistant explains the rejection and lets the user replace the file or explicitly choose to create the project without it. |
| [R2. Evaluate and incorporate relevant documents](functional-specification.md#r2-evaluate-and-incorporate-relevant-documents) | [UC-01](use-cases/uc-01-create-an-academic-project.md) for the initial attachment · [UC-02](use-cases/uc-02-incorporate-a-source-document.md) | [Relevance and storage contracts](../design/components-and-interfaces.md#3-create-a-project-and-incorporate-a-document) · [Admission sequence](../design/diagrams/sequence/document-admission-and-reading-confirmation.md) · [Project work and sources ER model](../design/diagrams/entity-relationship/project-work-and-sources.md) | Submit a document with insufficient evidence of relevance. The assistant asks for context. For a document found relevant, interrupt incorporation after saving the file and before recording its project association. Retrying the same request completes a single incorporation. |
| [R3. Help the user understand a reading](functional-specification.md#r3-help-the-user-understand-a-reading) | [UC-03](use-cases/uc-03-work-through-a-reading.md) | [Reading analysis contract](../design/components-and-interfaces.md#4-work-through-a-reading-and-recover-saved-work) · [Admission sequence](../design/diagrams/sequence/document-admission-and-reading-confirmation.md) · [Chapter analysis flow](../design/diagrams/flowchart/reading-analysis-by-chapter.md) · [Project work and sources ER model](../design/diagrams/entity-relationship/project-work-and-sources.md) | Request reading analysis in the same message as an attachment. The assistant offers to begin after saving the document and waits for a separate instruction. A request to analyze several documents is stopped before extraction. |
| [R4. Save and resume project work](functional-specification.md#r4-save-and-resume-project-work) | [UC-03](use-cases/uc-03-work-through-a-reading.md) for resuming a reading · [UC-04](use-cases/uc-04-retrieve-and-continue-project-work.md) | [Recovery contract](../design/components-and-interfaces.md#4-work-through-a-reading-and-recover-saved-work) · [Conceptual class model](../design/diagrams/class/project-work-and-sources.md) · [Project work and sources ER model](../design/diagrams/entity-relationship/project-work-and-sources.md) | Reopen a project and ask to resume a comparison from another conversation. The assistant recovers its saved point, input analyses, source references, and any recorded open question. For a reading interrupted after saving two chapters, it resumes at the first pending part and uses the saved results. |
| [R5. Investigate an open question using external sources](functional-specification.md#r5-investigate-an-open-question-using-external-sources) | [UC-05](use-cases/uc-05-investigate-an-open-question.md) | [Research contract](../design/components-and-interfaces.md#5-investigate-a-gap-or-inconsistency) · [Research and adoption flow](../design/diagrams/flowchart/external-research-and-source-adoption.md) | Authorize a search and review a finding and its bibliographic reference. The assistant obtains the decision to search before consulting external sources and the decision to adopt the finding before updating the work and bibliography. |
| [R6. Draft, create, edit, and save document versions](functional-specification.md#r6-draft-create-edit-and-save-document-versions) | [UC-06](use-cases/uc-06-draft-text-in-conversation.md) · [UC-07](use-cases/uc-07-create-a-working-document.md) · [UC-08](use-cases/uc-08-edit-a-working-document.md) · [UC-09](use-cases/uc-09-save-a-document-version.md) | [Drafting, editing, and versioning contracts](../design/components-and-interfaces.md#6-draft-edit-version-and-deliver-a-document) · [Version recovery states](../design/diagrams/state/document-version-recovery.md) · [Working documents and versions ER model](../design/diagrams/entity-relationship/working-documents-and-versions.md) | Cause a version save to fail after edit 5, then save edit 6. Retrying the original request recovers the content and presentation captured after edit 5. The working document retains edit 6. |
| [R7. Format and deliver a document copy](functional-specification.md#r7-format-and-deliver-a-document-copy) | [UC-08](use-cases/uc-08-edit-a-working-document.md) for presentation settings · [UC-10](use-cases/uc-10-format-and-obtain-a-document-copy.md) | [Presentation and delivery contract](../design/components-and-interfaces.md#6-draft-edit-version-and-deliver-a-document) · [Working documents and versions ER model](../design/diagrams/entity-relationship/working-documents-and-versions.md) | Save a version with APA, apply a different template to the working document, and request a PDF of the saved version. The PDF reflects the content and presentation of the selected version. |
| [R8. Transfer a saved project through the interface](functional-specification.md#r8-transfer-a-saved-project-through-the-interface) | [UC-11](use-cases/uc-11-export-a-project.md) · [UC-12](use-cases/uc-12-import-a-project.md) | [Project transfer contract](../design/components-and-interfaces.md#7-export-and-import-a-project) · [Import and duplicate handling](../design/diagrams/flowchart/project-import-and-duplicate-handling.md) · [Project work and sources ER model](../design/diagrams/entity-relationship/project-work-and-sources.md) · [Working documents and versions ER model](../design/diagrams/entity-relationship/working-documents-and-versions.md) | Export a project as one file from a consistent saved point and import it into a compatible installation where the project already exists. Both projects remain available and can be edited independently. The copy restores the saved work and its internal references and lets the user continue from the exported point. |

## Pending evidence

| Check | Evidence to record |
| --- | --- |
| Storage and version recovery | Tests that interrupt an incorporation and a version save. Verify that retry preserves valid work, completes a single incorporation, and recovers the originally requested version. |
| Project transfer | An export and import between two compatible installations with different workspace paths. Verify that files open, source and result references resolve within the imported project, saved versions retain their captured state, and work resumes from the saved point. |
| DOC fallback and Word template fidelity | A prototype that produces an editable DOC when DOCX generation fails, plus a comparison of the generated document against the supplied template and the selected content. |
| Diagram rendering | A documentation check showing that the ten Mermaid blocks in the eight diagram files render in GitHub and in the VS Code Markdown preview. |

For each executed check, record the repository revision, the relevant setup,
the observed result, and any limitation. Add a link to the test or its evidence
when available.

## Reference revision

Record the repository commit that incorporates the accepted scope, requirements,
use cases, design, diagrams, and updated traceability links. When a requirement
changes, use its row to identify the affected use cases, contracts, diagrams,
and checks.
# Requirements Traceability

This document connects the product scope, functional requirements, use cases,
design, target modules, diagrams, and planned verification of the Study and
Research AI Assistant.

The third analysis and design iteration extends traceability to the accepted
architectural draft, source-code organization, and verification strategy.

## Reference documents

| Reference | Purpose |
| --- | --- |
| [Purpose and scope](../product/purpose-and-scope.md) | Academic use, project context, and product boundaries. |
| [Functional specification](functional-specification.md) | Requirements R1–R8 and their acceptance criteria. |
| [Use-case catalog](use-cases-guide.md) | User goals, scenarios, and extensions. |
| [Architecture](../design/architecture.md) | Organization, dependency rules, technical boundaries, and evaluation scenarios. |
| [Components and interfaces](../design/components-and-interfaces.md) | Responsibilities, information model, and operation contracts. |
| [Source-code organization](../design/source-code-organization.md) | Target packages, modules, files, and naming conventions. |
| [Verification strategy](../design/verification-strategy.md) | Verification levels, scenarios, execution, and evidence. |
| [Diagram guide](../design/diagram-guide.md) | Diagram purposes, reading conventions, and related views. |

## Requirement coverage

Each row identifies the use cases, responsible modules, operation contracts,
and representative verification scenarios for a requirement.

The scenario identifiers refer to
[VS-01–VS-19](../design/verification-strategy.md#6-requirement-driven-scenarios).

The functional specification and use-case extensions define the full behavior
to examine. Additional checks are selected when implementing their contracts.

| Requirement | Use cases | Responsible modules | Design contracts | Planned scenarios |
| --- | --- | --- | --- | --- |
| [R1. Create an academic project](functional-specification.md#r1-create-an-academic-project) | [UC-01](use-cases/uc-01-create-an-academic-project.md) | `projects`, with `source_documents` for an initial attachment. | [Project creation](../design/components-and-interfaces.md#31-project-creation) and [operation recovery](../design/components-and-interfaces.md#23-pending-operations-and-recovery). | VS-01–VS-03, VS-05. |
| [R2. Evaluate and incorporate relevant documents](functional-specification.md#r2-evaluate-and-incorporate-relevant-documents) | [UC-01](use-cases/uc-01-create-an-academic-project.md) for the initial attachment and [UC-02](use-cases/uc-02-incorporate-a-source-document.md). | `source_documents`, collaborating with `projects` during creation. | [Relevance evaluation](../design/components-and-interfaces.md#32-relevance-evaluation) and [incorporation](../design/components-and-interfaces.md#33-incorporation-and-confirmation). | VS-03–VS-05. VS-06 examines the handoff to reading. |
| [R3. Help the user understand a reading](functional-specification.md#r3-help-the-user-understand-a-reading) | [UC-03](use-cases/uc-03-work-through-a-reading.md). | `activities`, collaborating with `source_documents`, `conversations`, and `work_results`. | [Reading analysis](../design/components-and-interfaces.md#41-reading-analysis). | VS-06–VS-08. |
| [R4. Save and resume project work](functional-specification.md#r4-save-and-resume-project-work) | [UC-03](use-cases/uc-03-work-through-a-reading.md) for reading continuation and [UC-04](use-cases/uc-04-retrieve-and-continue-project-work.md). | `activities`, `work_results`, and `conversations`, with source access as required. | [Reading analysis](../design/components-and-interfaces.md#41-reading-analysis) and [saved work and comparisons](../design/components-and-interfaces.md#42-saved-work-and-comparisons). | VS-08–VS-09. VS-16 also examines restored progress after transfer. |
| [R5. Investigate an open question using external sources](functional-specification.md#r5-investigate-an-open-question-using-external-sources) | [UC-05](use-cases/uc-05-investigate-an-open-question.md). | `research`, collaborating with `conversations` and the selected destination of an approved contribution. | [Research and adoption](../design/components-and-interfaces.md#5-investigate-a-gap-or-inconsistency). | VS-10–VS-11. |
| [R6. Draft, create, edit, and save document versions](functional-specification.md#r6-draft-create-edit-and-save-document-versions) | [UC-06](use-cases/uc-06-draft-text-in-conversation.md), [UC-07](use-cases/uc-07-create-a-working-document.md), [UC-08](use-cases/uc-08-edit-a-working-document.md), and [UC-09](use-cases/uc-09-save-a-document-version.md). | `working_documents`, collaborating with `conversations` for conversational drafts. | [Drafting, editing, and versioning](../design/components-and-interfaces.md#6-draft-edit-version-and-deliver-a-document). | VS-12–VS-13. |
| [R7. Format and deliver a document copy](functional-specification.md#r7-format-and-deliver-a-document-copy) | [UC-08](use-cases/uc-08-edit-a-working-document.md) for presentation changes and [UC-10](use-cases/uc-10-format-and-obtain-a-document-copy.md). | `working_documents`. | [Presentation and delivery](../design/components-and-interfaces.md#6-draft-edit-version-and-deliver-a-document). | VS-14–VS-15. |
| [R8. Transfer a saved project through the interface](functional-specification.md#r8-transfer-a-saved-project-through-the-interface) | [UC-11](use-cases/uc-11-export-a-project.md) and [UC-12](use-cases/uc-12-import-a-project.md). | `project_transfer`, coordinating the records and files of participating modules. | [Export](../design/components-and-interfaces.md#71-export) and [import](../design/components-and-interfaces.md#72-import). | VS-16–VS-19. |

## Diagram coverage

The [application-boundary view](../design/diagrams/component/application-boundaries.md)
supports review of responsibilities and dependency directions across R1–R8.

The following views provide requirement-specific information.

| Requirements | Related views | Contribution |
| --- | --- | --- |
| R1–R2 | [Project work and sources ER model](../design/diagrams/entity-relationship/project-work-and-sources.md) and [admission sequence](../design/diagrams/sequence/document-admission-and-reading-confirmation.md). | Project ownership, source association, successful incorporation, and the subsequent reading instruction. |
| R3 | [Admission sequence](../design/diagrams/sequence/document-admission-and-reading-confirmation.md) and [chapter analysis flow](../design/diagrams/flowchart/reading-analysis-by-chapter.md). | Reading prerequisites, requested scope, saved results, and continuation. |
| R4 | [Conceptual class model](../design/diagrams/class/project-work-and-sources.md) and [project work and sources ER model](../design/diagrams/entity-relationship/project-work-and-sources.md). | Conversations, activities, results, provenance, and comparison inputs. |
| R5 | [Research and adoption flow](../design/diagrams/flowchart/external-research-and-source-adoption.md). | Search authorization and the later adoption decision. |
| R6 | [Version recovery states](../design/diagrams/state/document-version-recovery.md) and [working documents and versions ER model](../design/diagrams/entity-relationship/working-documents-and-versions.md). | Retained capture, request identity, and version recovery. |
| R7 | [Working documents and versions ER model](../design/diagrams/entity-relationship/working-documents-and-versions.md). | Selection of current content or a saved version's captured content and presentation. |
| R8 | [Import flow](../design/diagrams/flowchart/project-import-and-duplicate-handling.md) and both [project work](../design/diagrams/entity-relationship/project-work-and-sources.md) and [document version](../design/diagrams/entity-relationship/working-documents-and-versions.md) ER models. | Independent copies and reconstruction of saved relationships. |

Each diagram covers the scope described in its accompanying text.
Operation contracts provide the applicable failure and recovery behavior.

## Architectural decision coverage

Architectural checks connect structural decisions to the behavior and
integration evidence needed to evaluate them.

| Decision | Design reference | Verification approach |
| --- | --- | --- |
| Functional modular organization | [Modules and responsibilities](../design/architecture.md#12-functional-modules). | Review ownership, public operations, cross-module collaboration, and consistency boundaries. |
| Ports and Adapters | [Architectural pattern](../design/architecture.md#11-architectural-pattern--ports-and-adapters). | Review dependency direction and exercise services with controlled implementations. |
| SOLID principles | [SOLID application](../design/architecture.md#14-solid-principles). | Review reasons for change, extension points, contract behavior, interface scope, and abstraction ownership. |
| Explicit dependency composition | [Design patterns and composition](../design/architecture.md#15-design-patterns-and-dependency-composition). | Verify construction and connection of the required collaborators. |
| Language-model factory | [Provider organization](../design/source-code-organization.md#61-language-model-providers). | Verify client selection and provider-specific configuration. |
| Repository contracts | [Contract organization](../design/components-and-interfaces.md#13-contract-organization). | Exercise persistence behavior and concrete SQLite guarantees. |
| Records and files coordination | [Consistency](../design/architecture.md#5-consistency-of-records-and-files). | Interrupt operations at defined boundaries and examine recovery evidence. |
| Source-code organization | [Target structure](../design/source-code-organization.md#2-target-directory-structure). | Compare implemented locations and dependencies with documented responsibilities. |

The verification approach is developed in
[architectural checks](../design/verification-strategy.md#5-architectural-checks).

## Shared failure and recovery coverage

The shared failure criterion applies to operations that fail or complete
partially.

| Concern | Representative scenarios | Evidence to examine |
| --- | --- | --- |
| Creation and incorporation recovery | VS-05. | Request identity, verified records and files, pending effects, and one successful result for the request. |
| Reading continuation | VS-08. | Original scope, saved results, ordered progress, and the first pending part. |
| Partial research adoption | VS-11. | Status of the contribution and bibliographic reference reported separately. |
| Version recovery | VS-13. | Original snapshot retained after later edits and recovery across restart. |
| Delivery failure | VS-15 and UC-10 extensions. | Selected state remains available and the actual output or pending outcome is identified. |
| Export failure | UC-11 extensions. | Missing contents or unresolved references are identified and the source project remains available. |
| Import recovery | VS-18–VS-19. | Verified restoration state, independent identity, and preservation of existing destination projects. |

The [common recovery contract](../design/components-and-interfaces.md#23-pending-operations-and-recovery)
defines the behavior to refine for each operation.

## Pending evidence

The following evidence is required as the refactor proceeds.

| Area | Evidence to record |
| --- | --- |
| Models and service decisions | Executed unit tests linked to the implemented rules and outcomes. |
| Contract substitution | Shared scenarios identifying which implementations and guarantees were exercised. |
| Academic-purpose evaluation | Controlled service checks and representative evaluation with the configured model provider. |
| Source incorporation | Interrupted saving and retry with inspection of files, associations, and request results. |
| Reading and continuation | Saved chapter progress, correct continuation, source locations, and coverage limitations. |
| Cross-conversation retrieval | Results, comparison inputs, provenance, and open questions recovered within the correct project. |
| Research decisions | Authorization before search and approval before applying the contribution and reference. |
| Editing and version recovery | Scoped changes, retained snapshots, and recovery after later edits and restart. |
| Presentation and generation | Current APA defaults, supplied instructions, open-aspect decisions, DOC fallback, PDF requests, and Word template fidelity. |
| Project transfer | Export and import between compatible installations with different workspace paths, including independent copies and restored references. |
| Operation interruption | Outcomes examined at defined points before, during, and after confirmation. |
| User interface | Application-level checks through the implemented interaction, including clarifications and subsequent instructions. |
| Diagram rendering | All eleven Mermaid blocks in the nine diagram files rendered in GitHub and the VS Code Markdown preview. |

Each area remains pending until its executed evidence is recorded.
Earlier implementation evidence can be referenced when its revision, behavior,
and applicability to the refactored contracts have been established.

## Evidence records

Executed checks record the information defined by the
[verification strategy](../design/verification-strategy.md#9-evidence-and-reporting).

At minimum, identify the requirement or contract, scenario, repository revision,
setup, procedure, expected result, observed result, evidence, and limitations.

Link the implemented test or recorded evidence when available.
Document any unresolved failure and its effect on the next increment.

Controlled substitutes support conclusions about their tested behavior.
Actual persistence, file coordination, generation fidelity, and restart
recovery require the corresponding integration evidence.

## Reference revisions and maintenance

Documentation changes are incorporated manually through `docs/general`.
Record the revision containing the accepted third-iteration documentation
after those changes have been incorporated.

Implementation evidence identifies the relevant revision of
`refactor/pre-phase-04` and any local changes used during execution.

When a requirement, contract, module boundary, or technical implementation
changes, review its affected use cases, diagrams, scenarios, and evidence.

Maintain the correspondence between the documented design, implemented
responsibilities, planned checks, and observed results.