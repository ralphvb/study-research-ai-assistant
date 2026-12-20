# Use-Case Catalog

These use cases describe what a user can accomplish with the Study and Research
AI Assistant in a local academic workspace.

The catalog also includes provider selection and testing, which are available
before a project is selected.

Each specification describes the user's goal, expected outcome, alternative
scenarios, and planned checks.

The [functional specification](functional-specification.md) defines
requirements R1–R10.
The [traceability matrix](traceability.md) connects those requirements to the
design and verification.

The [user interface](../design/user-interface.md) describes the presentation
and navigation associated with these operations.

## Use cases

| ID | Use case | User goal and observable outcome | Requirements |
| --- | --- | --- | --- |
| UC-01 | [Create an Academic Project](use-cases/uc-01-create-an-academic-project.md) | Open a saved project with a verified academic purpose and, when applicable, an admitted initial document. | R1, R2 for the initial document. |
| UC-02 | [Incorporate a Source Document](use-cases/uc-02-incorporate-a-source-document.md) | Submit one PDF or Word document in a project conversation. Receive the relevance decision or a request for context. Access the admitted source after successful saving. | R2. |
| UC-03 | [Work Through a Reading](use-cases/uc-03-work-through-a-reading.md) | Receive an explanation of one incorporated document with references to the material examined. Resume interrupted reading from the first pending part. | R3, R4 for continuation. |
| UC-04 | [Retrieve and Continue Project Work](use-cases/uc-04-retrieve-and-continue-project-work.md) | Retrieve a result with its provenance or continue an activity from its saved point, including comparisons using saved analyses within the project. | R4. |
| UC-05 | [Investigate an Open Question](use-cases/uc-05-investigate-an-open-question.md) | Decide whether to investigate a gap, review sources and findings, and decide whether to adopt a contribution and its bibliographic reference. | R5. |
| UC-06 | [Draft Text in Conversation](use-cases/uc-06-draft-text-in-conversation.md) | Receive and review proposed text in the conversation. | R6. |
| UC-07 | [Create a Working Document](use-cases/uc-07-create-a-working-document.md) | Open a new working document with the requested content and applicable presentation settings. | R6. |
| UC-08 | [Edit a Working Document](use-cases/uc-08-edit-a-working-document.md) | Update the requested content or presentation settings while preserving work outside the selected scope. | R6, R7 for presentation changes. |
| UC-09 | [Save a Document Version](use-cases/uc-09-save-a-document-version.md) | Save a retrievable version using the content and presentation captured for the request. | R6. |
| UC-10 | [Format and Obtain a Document Copy](use-cases/uc-10-format-and-obtain-a-document-copy.md) | Obtain a file from the current working document or a saved version using the applicable presentation and delivery format. | R7. |
| UC-11 | [Export a Project](use-cases/uc-11-export-a-project.md) | Obtain one importable file containing the project's records and documents from the same saved point. | R8. |
| UC-12 | [Import a Project](use-cases/uc-12-import-a-project.md) | Open an exported project in a compatible installation and resume its saved work. Restore an independent copy when the project already exists. | R8. |
| UC-13 | [Browse and Manage Project Documents](use-cases/uc-13-browse-and-manage-project-documents.md) | Open the selected project's document list and view, download, or request deletion of an item. | R9, R7 for delivery of a working-document copy. |
| UC-14 | [Select and Test a Model Provider](use-cases/uc-14-select-and-test-a-model-provider.md) | Select the provider for subsequent model-assisted requests and inspect the result of testing that provider. | R10. |

## Requirement references

| Requirement | Specification |
| --- | --- |
| R1 | [Create an academic project](functional-specification.md#r1-create-an-academic-project). |
| R2 | [Evaluate and incorporate relevant documents](functional-specification.md#r2-evaluate-and-incorporate-relevant-documents). |
| R3 | [Help the user understand a reading](functional-specification.md#r3-help-the-user-understand-a-reading). |
| R4 | [Save and resume project work](functional-specification.md#r4-save-and-resume-project-work). |
| R5 | [Investigate an open question using external sources](functional-specification.md#r5-investigate-an-open-question-using-external-sources). |
| R6 | [Draft, create, edit, and save document versions](functional-specification.md#r6-draft-create-edit-and-save-document-versions). |
| R7 | [Format and deliver a document copy](functional-specification.md#r7-format-and-deliver-a-document-copy). |
| R8 | [Transfer a saved project through the interface](functional-specification.md#r8-transfer-a-saved-project-through-the-interface). |
| R9 | [Navigate and manage project documents](functional-specification.md#r9-navigate-and-manage-project-documents). |
| R10 | [Select and test the general model provider](functional-specification.md#r10-select-and-test-the-general-model-provider). |

## Related workflows

### Project creation, source admission, and reading

UC-01 and UC-02 apply the same relevance rules to initial and later attachments.

Successful incorporation confirms the source file and its project association.
The assistant then offers reading analysis.

A subsequent user instruction starts UC-03, including when the attachment
message originally requested analysis.

UC-04 retrieves saved reading results and resumes activities from the
appropriate saved point.

UC-13 provides access to incorporated sources through the selected project's
document list.

### Relevance search and academic research

Search in UC-01 and UC-02 gathers evidence for an admission decision under R2.

UC-05 investigates a question that arises during academic work under R5.
It obtains authorization to search and a later decision before adopting the
contribution and its bibliographic reference.

### Drafting, editing, versioning, and delivery

UC-06 presents proposed text in the conversation.
UC-07 creates a working document.
UC-08 applies changes to an existing working document.

When an edit and a version are requested together, UC-08 saves the edit before
UC-09 captures the resulting state.

UC-10 generates a copy of the current working document or the selected saved
version.

UC-13 provides document-view access to working documents and their available
states. Downloading a working-document copy follows UC-10.

Downloading an incorporated source retrieves its stored file.

### Document management and deletion

UC-13 operates within the selected project.
The documents navigation option becomes visible when that context exists.

Its deletion path requires confirmation identifying the item and the effects
of the applicable policy.

The effects on retained results, activities, snapshots, and versions are
defined in the
[deletion policies](functional-specification.md#deletion-policies-to-complete)
and the corresponding operation contracts.

The deletion path and its recovery checks are completed when those effects
are resolved.

### Project transfer

The file produced by UC-11 is the input to UC-12.

The destination reconstructs the saved work and its relationships and uses its
own installation configuration for subsequent operations.

An independent imported copy resolves its document references within that
copy.

### General provider selection

UC-14 is available before project selection and during project work.

Provider selection applies to subsequent model-assisted requests, including
purpose evaluation, relevance evaluation, reading, research, and drafting.

Testing presents the outcome of contacting the selected provider, with its
reported model, response, latency, and available usage information.

The treatment of running or recoverable requests after selection changes
follows the
[provider-change contract decision](functional-specification.md#provider-change-behavior-to-complete).

## Design and verification connections

Application responsibilities and contracts are described in
[components and interfaces](../design/components-and-interfaces.md).

Screen organization, contextual navigation, document actions, and provider
controls are described in the
[user interface](../design/user-interface.md).

The [verification strategy](../design/verification-strategy.md) defines test
levels and evidence requirements.
The [traceability matrix](traceability.md) records the requirement, use-case,
design, and verification relationships.

Each implementation increment examines the applicable main scenario,
extensions, failure behavior, and recovery conditions.
