# Requirements Traceability

This document connects requirements, use cases, architecture, contracts,
target modules, diagrams, and verification for documentation version 1.0.

It supports the fifth analysis and design iteration and the implementation
of architecture version 1.0.

Planned verification and executed evidence are recorded separately.

## Reference documents

| Reference | Purpose |
| --- | --- |
| [Purpose and scope](../product/purpose-and-scope.md) | Academic use and product boundaries. |
| [Functional specification](functional-specification.md) | Requirements R1–R10 and acceptance criteria. |
| [Use-case catalog](use-cases-guide.md) | UC-01–UC-14 and related workflows. |
| [Architecture](../design/architecture.md) | Organization, dependencies, and evaluation scenarios. |
| [Components and interfaces](../design/components-and-interfaces.md) | Responsibilities, information model, and contracts. |
| [Source-code organization](../design/source-code-organization.md) | Target packages, files, and naming conventions. |
| [User interface](../design/user-interface.md) | Views, navigation, document actions, and provider controls. |
| [Verification strategy](../design/verification-strategy.md) | Verification levels, scenarios, and evidence reporting. |
| [Diagram guide](../design/diagram-guide.md) | Diagram catalog and scope. |

## Requirement coverage

Scenario identifiers refer to
[VS-01–VS-33](../design/verification-strategy.md#6-requirement-driven-scenarios).

The functional specification and use-case extensions define the full behavior
to examine. The scenarios below provide representative verification targets.

| Requirement | Use cases | Responsible components | Contract reference | Scenarios |
| --- | --- | --- | --- | --- |
| [R1. Create an academic project](functional-specification.md#r1-create-an-academic-project) | [UC-01](use-cases/uc-01-create-an-academic-project.md) | `projects`, collaborating with source admission for an initial attachment. | [Project creation](../design/components-and-interfaces.md#31-project-creation). | VS-01–VS-03, VS-05. |
| [R2. Evaluate and incorporate relevant documents](functional-specification.md#r2-evaluate-and-incorporate-relevant-documents) | [UC-01](use-cases/uc-01-create-an-academic-project.md), [UC-02](use-cases/uc-02-incorporate-a-source-document.md) | `source_documents`, collaborating with `projects` during creation. | [Relevance evaluation](../design/components-and-interfaces.md#32-relevance-evaluation) and [incorporation](../design/components-and-interfaces.md#33-incorporation-and-confirmation). | VS-03–VS-05. VS-06 examines the handoff to reading. |
| [R3. Help the user understand a reading](functional-specification.md#r3-help-the-user-understand-a-reading) | [UC-03](use-cases/uc-03-work-through-a-reading.md) | `activities`, with source access, conversations, and saved results. | [Reading analysis](../design/components-and-interfaces.md#41-reading-analysis). | VS-06–VS-08. |
| [R4. Save and resume project work](functional-specification.md#r4-save-and-resume-project-work) | [UC-03](use-cases/uc-03-work-through-a-reading.md), [UC-04](use-cases/uc-04-retrieve-and-continue-project-work.md) | `activities`, `work_results`, and `conversations`. | [Saved work and comparisons](../design/components-and-interfaces.md#42-saved-work-and-comparisons). | VS-08–VS-09. VS-16 also examines restored progress. |
| [R5. Investigate an open question using external sources](functional-specification.md#r5-investigate-an-open-question-using-external-sources) | [UC-05](use-cases/uc-05-investigate-an-open-question.md) | `research`, conversations, and the selected contribution destination. | [Research and adoption](../design/components-and-interfaces.md#5-investigate-a-gap-or-inconsistency). | VS-10–VS-11. |
| [R6. Draft, create, edit, and save document versions](functional-specification.md#r6-draft-create-edit-and-save-document-versions) | [UC-06](use-cases/uc-06-draft-text-in-conversation.md), [UC-07](use-cases/uc-07-create-a-working-document.md), [UC-08](use-cases/uc-08-edit-a-working-document.md), [UC-09](use-cases/uc-09-save-a-document-version.md) | `working_documents`, collaborating with conversations for drafts. | [Drafting, editing, and versioning](../design/components-and-interfaces.md#6-draft-edit-version-and-deliver-a-document). | VS-12–VS-13. |
| [R7. Format and deliver a document copy](functional-specification.md#r7-format-and-deliver-a-document-copy) | [UC-08](use-cases/uc-08-edit-a-working-document.md), [UC-10](use-cases/uc-10-format-and-obtain-a-document-copy.md), [UC-13](use-cases/uc-13-browse-and-manage-project-documents.md) for document-view delivery | `working_documents` and its generation capability. | [Document delivery](../design/components-and-interfaces.md#6-draft-edit-version-and-deliver-a-document). | VS-14–VS-15, VS-25. |
| [R8. Transfer a saved project through the interface](functional-specification.md#r8-transfer-a-saved-project-through-the-interface) | [UC-11](use-cases/uc-11-export-a-project.md), [UC-12](use-cases/uc-12-import-a-project.md) | `project_transfer` and participating modules. | [Export](../design/components-and-interfaces.md#71-export) and [import](../design/components-and-interfaces.md#72-import). | VS-16–VS-19. |
| [R9. Navigate and manage project documents](functional-specification.md#r9-navigate-and-manage-project-documents) | [UC-13](use-cases/uc-13-browse-and-manage-project-documents.md), with UC-10 for generated copies | Source and working-document services, document UI, navigation, and presentation state. | [Document management](../design/components-and-interfaces.md#8-browse-and-manage-project-documents). | VS-20–VS-28. |
| [R10. Select and test the general model provider](functional-specification.md#r10-select-and-test-the-general-model-provider) | [UC-14](use-cases/uc-14-select-and-test-a-model-provider.md) | Provider-selection and diagnostic operations, composition, factory, clients, and provider UI. | [Provider operations](../design/components-and-interfaces.md#9-select-and-test-the-general-model-provider). | VS-29–VS-33. |

## User interface coverage

The [UI specification](../design/user-interface.md) defines the interaction.

| Interaction | Requirement or contract | Target UI responsibility | Scenarios |
| --- | --- | --- | --- |
| Project selection and creation | R1 and the project context required by R9. | `sidebar/projects.py` and application composition. | VS-01–VS-03, VS-20–VS-22. |
| Conversation and attachments | R2–R6. | `conversation/history.py`, `composer.py`, and `decisions.py`. | VS-04–VS-13. |
| Contextual Documents option | R9. | `sidebar/options/navigation.py`. | VS-20. |
| Document groups and empty states | R9. | `project_files/view.py` and document-group components. | VS-21. |
| View and project transitions | R9. | `app.py` and `session.py`. | VS-22–VS-23. |
| Document detail | R9. | `project_files/preview.py`. | VS-24. |
| Document download | R7, R9. | Source and working-document components and their application operations. | VS-25. |
| Deletion menu and confirmation | R9. | `project_files/actions.py` and responsible document operations. | VS-26–VS-28. |
| General provider selection | R10. | `sidebar/options/provider.py` and supplied selection operation. | VS-29, VS-32. |
| Provider diagnostic presentation | R10. | Provider UI, diagnostic operation, and clients. | VS-30–VS-33. |

The target locations are defined in
[source-code organization](../design/source-code-organization.md#7-user-interface).

Conversation-selection controls and project-transfer control placement remain
detailed interaction decisions.

## Diagram coverage

The [application-boundary view](../design/diagrams/components/application-boundaries.md)
supports review of responsibilities and dependencies across R1–R10.

| Requirements | Related views | Contribution |
| --- | --- | --- |
| R1–R2 | [Project work and sources ER model](../design/diagrams/entity-relationship/project-work-and-sources.md) and [admission sequence](../design/diagrams/sequence/document-admission-and-reading-confirmation.md). | Project ownership, source association, incorporation, and reading handoff. |
| R3 | [Admission sequence](../design/diagrams/sequence/document-admission-and-reading-confirmation.md) and [chapter flow](../design/diagrams/flowchart/reading-analysis-by-chapter.md). | Prerequisites, scope, saved results, and continuation. |
| R4 | [Conceptual class model](../design/diagrams/class/project-work-and-sources.md) and [project work ER model](../design/diagrams/entity-relationship/project-work-and-sources.md). | Conversations, activities, provenance, and comparison inputs. |
| R5 | [Research flow](../design/diagrams/flowchart/external-research-and-source-adoption.md). | Search and adoption decisions. |
| R6 | [Version recovery states](../design/diagrams/state/document-version-recovery.md) and [document-version ER model](../design/diagrams/entity-relationship/working-documents-and-versions.md). | Request identity, retained capture, and recovery. |
| R7 | [Document-version ER model](../design/diagrams/entity-relationship/working-documents-and-versions.md) and [document actions](../design/diagrams/flowchart/project-document-navigation-and-actions.md). | Selected-state delivery from conversation or document navigation. |
| R8 | [Import flow](../design/diagrams/flowchart/project-import-and-duplicate-handling.md) and both ER models. | Independent copies and reconstructed relationships. |
| R9 | [Document navigation and actions](../design/diagrams/flowchart/project-document-navigation-and-actions.md). | Contextual access, viewing, downloading, and confirmed deletion. |
| R10 | [Application boundaries](../design/diagrams/components/application-boundaries.md). | UI access to provider operations through application capabilities. |

UC-14 and its contracts specify diagnostic states and provider-result
association.

Each diagram covers its declared scope. Operation contracts define the
applicable failure and recovery behavior.

## Architectural decision coverage

| Decision | Design reference | Verification |
| --- | --- | --- |
| Functional modules | [Module responsibilities](../design/architecture.md#12-functional-modules). | Review ownership, public operations, and collaboration. |
| Ports and Adapters | [Architectural pattern](../design/architecture.md#11-architectural-pattern--ports-and-adapters). | Review dependency direction and controlled substitution. |
| SOLID | [Principles](../design/architecture.md#14-solid-principles). | Examine reasons for change, extension points, contract behavior, and consumer needs. |
| Explicit composition | [Patterns and composition](../design/architecture.md#15-design-patterns-and-dependency-composition). | Verify collaborator construction and connection. |
| Client factory | [Provider organization](../design/source-code-organization.md#61-language-model-providers). | Verify selection and configuration. |
| Repository contracts | [Contract organization](../design/components-and-interfaces.md#13-contract-organization). | Exercise persistence semantics and SQLite guarantees. |
| Record and file consistency | [Consistency](../design/architecture.md#5-consistency-of-records-and-files). | Interrupt operations and inspect recovery evidence. |
| Contextual UI | [UI organization](../design/architecture.md#7-user-interface-organization). | Exercise selected context, state transitions, and application outcomes. |
| Source-code organization | [Target structure](../design/source-code-organization.md#2-target-directory-structure). | Compare implemented responsibilities and dependencies with the design. |

The [architectural checks](../design/verification-strategy.md#5-architectural-checks)
define the corresponding review approach.

## Shared failure and recovery coverage

| Concern | Representative coverage | Evidence |
| --- | --- | --- |
| Creation and incorporation | VS-05. | Request identity, records, files, and recovery of one successful result. |
| Reading continuation | VS-08. | Original scope, results, progress, and first pending part. |
| Research adoption | VS-11. | Contribution and reference outcomes reported separately. |
| Version recovery | VS-13. | Original capture retained after later edits and restart. |
| Delivery | VS-15, VS-25, and UC-10 extensions. | Selected state, output format, availability, and pending work. |
| Export | UC-11 extensions. | Consistent saved point, missing content, and unresolved references. |
| Import | VS-18–VS-19. | Restoration state, copy identity, and existing-project preservation. |
| Deletion | VS-26–VS-28. | Confirmation scope, verified removal, pending cleanup, and presentation refresh. |
| Provider diagnostics | VS-30–VS-33. | Tested provider identity, translated errors, and current-selection state. |

The [recovery contract](../design/components-and-interfaces.md#23-pending-operations-and-recovery)
defines the behavior to refine for each operation.

## Decisions affecting verification completeness

| Decision | Affected requirements | Work needed |
| --- | --- | --- |
| Source-deletion policy | R4, R8, R9. | Define effects on results, activities, provenance, and physical files. |
| Working-document deletion policy | R6, R8, R9. | Define lifecycle of captures and saved versions. |
| Provider changes during academic operations | R3–R6, R10 as applicable. | Define provider association and continuation of running or recoverable requests. |
| Conversation selection | R4 and project interaction. | Complete controls for creating and selecting conversations. |
| Transfer controls | R8. | Complete their placement and application-level interaction. |
| Recovery and transactions | Relevant persistent operations. | Define representations, confirmation boundaries, and concrete recovery mechanisms. |

VS-27–VS-28 will be finalized and executed after the deletion policies
and their recovery behavior have been defined.

Provider-change checks for academic operations are added when their
continuation semantics are defined. VS-33 examines a diagnostic attempt.

## Pending evidence

| Area | Evidence to record |
| --- | --- |
| Models and services | Executed checks of invariants and application decisions. |
| Contract substitution | Implementations and guarantees exercised by shared scenarios. |
| Academic evaluation | Controlled checks and representative model-backed evaluation. |
| Source incorporation | Interrupted saving and recovery with file and association inspection. |
| Reading and retrieval | Coverage, progress, provenance, and correct project context. |
| Research decisions | Search authorization and adoption approval before their effects. |
| Editing and versioning | Scoped changes, retained captures, and restart recovery. |
| Generation | Selected state, APA defaults, supplied instructions, fallback, and fidelity. |
| Transfer | Compatible installations, independent copies, and restored references. |
| Document UI | Contextual visibility, groups, state transitions, and actions. |
| Deletion | Defined effects, cancellation, partial outcomes, and cleanup recovery. |
| Provider controls | General selection, diagnostics, errors, and provider-result association. |
| Diagram rendering | All twelve Mermaid blocks in the ten diagram files rendered in GitHub and the VS Code Markdown preview. |

Each area remains pending until its execution evidence is recorded.

Earlier implementation evidence can be referenced when its revision,
behavior, and applicability to the current contracts have been established.

## Evidence records

Executed checks follow the
[evidence-reporting specification](../design/verification-strategy.md#9-evidence-and-reporting).

Record the requirement or contract, scenario, revision, setup, procedure,
expected result, observed result, evidence, limitations, and follow-up.

Link implemented tests or recorded results when available.

Controlled substitutes support conclusions within their tested scope.
Durability, file coordination, generation fidelity, and restart recovery
require corresponding integration evidence.

### CI bootstrap status

The independent CI increment is based on `main`.

`.github/workflows/ci.yaml` calls the environment, documentation, Trivy,
and Semgrep reusable workflows.

Shared security coordination and cross-tool policies reside directly
under `.github/security/`.

Semgrep-specific files reside in `.github/security/semgrep/`.
Trivy-specific files reside in `.github/security/trivy/`.

These construction and verification files remain outside the application
package and preserve architecture version 1.0.

The Semgrep downloader and coordinator share the rule inventory through
`semgrep/rules.toml`.

The local pickle rule file retains only `avoid-pickle`.
The remaining selected rule files and the retained upstream license
follow the pinned source revision.

| Area | Configured scope | Execution evidence |
| --- | --- | --- |
| Repository organization | Shared files and tool-specific directories have explicit responsibilities. | Pending review of the reorganized revision. |
| Workflow coordination | Exact references to four reusable workflow files. | Pending validation in a real PR run. |
| Environment | Python and locked dependency preparation. | Pending real execution. |
| Documentation | Markdown formatting, final newlines, and internal links. | Pending real execution. |
| Local hooks | Markdown, indexed secret checks, and selected Python rules. | Pending execution in each relevant environment. |
| Trivy secrets | Regular indexed files and configured secret rules. | Pending synthetic cases and baseline examination. |
| Trivy dependencies | uv.lock, including development dependencies. | Pending coverage and threshold verification. |
| Semgrep rule preparation | Pinned sources, shared manifest, selected pickle rule, and retained license. | Pending reproduction after reorganization. |
| Semgrep scanning | Blocking and audit rules on indexed Python files. | Pending positive, negative, and incomplete-scan cases. |
| Exceptions | Exact matching, review information, and expiration. | Pending verification. |
| Merge enforcement | Required repository checks. | Pending settings inspection and a real PR check. |

Record the implementation revision, tested revision, event, indexed scope,
tool and rule versions, Trivy database information, procedure, execution
URL when applicable, observed result, duration, limitations, and follow-up.

For pull-request runs, distinguish the provisional merge revision examined
from the source revision.

Existing findings require examination and correction or an explicit
exception. They are not automatically accepted as a baseline.

Passing security checks establishes only the observations obtained with
the configured rules, available vulnerability information, and scanned
inputs.

Application correctness, academic-task quality, semantic documentation
consistency, unit tests, integration tests, and Mermaid rendering require
their corresponding evidence.
