# Study and Research AI Assistant

## Requirements

These requirements describe the behavior of the assistant for academic study
and research. The acceptance criteria define observable results for
implementation and verification.

Requirements R9 and R10 capture the project-document interaction and general
provider controls agreed for architecture version 1.0.

The [user interface](../design/user-interface.md) describes their presentation.
Detailed deletion effects and treatment of active requests after a provider
change remain explicit decisions to resolve.

## R1. Create an academic project

The assistant must verify that the proposed purpose is for academic study or
research before creating the project. The user may submit one initial document
to provide context.

### Acceptance criteria

- With a verified academic purpose and no initial document, the user can create
  a project.
- When an initial document is attached, the assistant applies the relevance
  evaluation in R2. A relevant document can be saved with the new project.
- If the initial document is found unrelated to the purpose, the assistant
  explains the rejection, keeps the file out of the project, and lets the user
  submit a replacement or choose to create the project without an initial
  document.
- If the relevance of the initial document remains undetermined, the creation
  request stays open. The user can provide more context, submit a replacement,
  or choose to create the project without the initial document.

## R2. Evaluate and incorporate relevant documents

The assistant must evaluate each PDF or Word document against the project
purpose before incorporating it. This applies to the initial attachment and
to documents submitted individually through a project conversation.

### Acceptance criteria

- When the document has an informative table of contents, the assistant uses
  it to assess relevance and explains the basis for the decision.
- When the table of contents is absent or too general to support a decision,
  the assistant searches online for information about the submitted work and
  uses the findings to assess its relevance.
- When the available information is insufficient after the search, the
  assistant asks for additional context and keeps the evaluation pending.
  It can continue the evaluation when the user supplies the context.
- When the assistant establishes a relationship to the project purpose, it
  communicates the basis for the decision and can incorporate the document.
  When it determines that the work is unrelated, it explains the rejection
  and keeps the file out of the project.

## R3. Help the user understand a reading

The assistant must help the user work through one incorporated document at a
time in conversation. It starts the requested reading analysis after the
document is evaluated and successfully saved and the user gives a follow-up
instruction to proceed.

### Acceptance criteria

- After the document is admitted and saved, the assistant offers to begin
  working through it. The offer is followed by a separate user instruction,
  even if the user asked for help understanding the document when attaching it.
- If the user confirms the offer or requests reading analysis in their own
  words, the assistant begins. If the user gives another instruction, the
  assistant follows it and the reading remains available for a later request.
- If the user requests reading analysis of multiple documents, the assistant
  rejects the request before extraction and explains that it can work through
  one document at a time. The user can submit a new request for the chosen
  document.
- The assistant organizes extraction by chapter and follows the requested
  scope for a whole document, selected chapters, or a page range. If chapters
  cannot be identified, it uses sections or page ranges.
- If analysis stops after chapter results have been saved, resuming the same
  request starts with the first pending part and uses the saved results when
  integrating the document's analysis.
- When explaining a passage, the assistant identifies the document and the
  available location, such as a page, chapter, or section. When access is
  partial, it indicates which material it examined and what remains to be
  verified.
- When the user proposes an interpretation or application, the assistant
  identifies what the source supports and asks a concrete question that helps
  the user explain or substantiate their reasoning.

## R4. Save and resume project work

The assistant must retain completed reading analyses with their source
documents and make relevant saved work available from any conversation in the
project. When the user reopens the project, they must be able to pick up the
activity they left in progress.

### Acceptance criteria

- Each conversation retains its own history. From another conversation in the
  same project, the user can retrieve a saved result, and the assistant
  identifies the conversation or source from which it came.
- The assistant selects saved project work according to the current request.
  A request to explain a single passage can stay focused on that reading.
  A request to resume a comparison can retrieve relevant work from another
  conversation.
- After closing and reopening the assistant, the user can recover two reading
  analyses and continue an unfinished comparison from its last saved state,
  including an open question if one was recorded.

## R5. Investigate an open question using external sources

When the assistant identifies an inconsistency or a gap during study or
research, it must discuss the issue with the user and ask whether to conduct
an external search.

### Acceptance criteria

- Before searching, the assistant identifies the gap or inconsistency, points
  to the relevant material, and agrees with the user on whether to investigate.
- After an authorized search, the assistant presents the consulted sources,
  what they contribute, and any issues that remain open.
- When a source can resolve or clarify the issue, the assistant explains how
  the finding could affect the work and asks whether the user wants to
  incorporate it and add the source to the bibliography.

The relevance search in R2 serves document admission. The authorization and
bibliography decisions in R5 concern research conducted while developing
the work.

## R6. Draft, create, edit, and save document versions

The assistant must support drafting text in conversation, creating a project
document with the requested content, and applying requested edits to an
existing document.

### Acceptance criteria

- A request for help drafting a passage produces a draft in the conversation.
  A request to create a document makes the requested content available in a
  project document.
- A request to change a specific section updates that section and preserves
  the rest of the document.
- Edits update the working document. A versioned copy is created on explicit
  request. A request to apply an edit and then save a version captures the
  document after that edit.
- If a version request fails and later edits change the working document,
  retrying the original request uses the content and presentation captured
  for that request. A new version request captures the selected state at the
  time of the new request.
- After 17 edits with versions requested at edits 5, 9, and 15, the user can
  retrieve the three saved versions and the working document that includes
  edit 17.

## R7. Format and deliver a document copy

The assistant must allow the user to obtain a copy of the current working
document or a selected saved version, using the requested file format and
applicable presentation rules.

### Acceptance criteria

- The default output is an editable DOCX file. If DOCX generation fails and
  DOC output is available, the assistant delivers a DOC file and identifies
  the format used.
- An explicit PDF request produces a PDF of the current document or selected
  version according to the user's request.
- The assistant applies the latest valid edition of APA at the time of
  formatting when the user has supplied no specific presentation instructions.
- When the user provides specific instructions or a template, the assistant
  applies those instructions. When they cover only some aspects, it identifies
  the open aspects and asks whether to apply current APA rules or leave them
  open.
- When specific instructions arrive after drafting has begun, the assistant
  can adapt the current document while preserving the content already
  developed.

## R8. Transfer a saved project through the interface

The assistant must allow users to export a saved project as one importable
file and open it on another compatible installation through the application
interface.

### Acceptance criteria

- The user can select a project and obtain a single export file containing
  the materials needed to continue the saved work.
- After importing the file into another compatible installation, the user can
  open source documents, view conversations, recover saved reading analyses
  and document versions, and continue from the saved point.
- If the same project already exists at the destination, the existing project
  keeps its name and the imported project is added as an independent copy.
  For example, an existing project named `research` is preserved and the import
  appears as `research_copia`. If that name is already in use, the assistant
  selects the next available copy name, such as `research_copia_2`.
- If an import is incomplete or incompatible, the assistant reports the issue
  and preserves the projects already present in the installation.

## R9. Navigate and manage project documents

The assistant must provide access to the selected project's incorporated
sources and working documents, with actions to view, download, or request
deletion of a selected document.

### Acceptance criteria

- The documents navigation option is hidden while no project is selected.
  Selecting a project makes the option available.
- Opening the documents view identifies the selected project and groups its
  incorporated sources and working documents.
- When a project or document group has no items, the interface presents the
  corresponding empty state.
- Changing projects updates the document list and clears the previous
  project's document selection and open document actions.
- Switching between conversation and documents preserves the selected
  conversation and its message in preparation.
- Selecting a document reveals an expandable menu offering View, Download,
  and Delete.
- View opens the selected document's available content in the main area,
  identifies the document and selected version when applicable, and provides
  a return action to the list.
- Partial or unavailable content is reported according to the application
  outcome.
- Downloading an incorporated source provides its stored file.
- Downloading a working document or selected saved version follows R7.
- Deletion requires explicit confirmation identifying the document and
  describing its effects under the applicable deletion policy.
- Cancelling deletion preserves the document.
- After confirmed deletion completes, the list is refreshed and the deleted
  document's detail and selection are cleared.
- If deletion completes partially, the assistant identifies the verified
  effects and pending work according to the shared failure criterion.

### Deletion policies to complete

The deletion operation requires explicit policies for the following
relationships.

- Source documents referenced by saved results and activities.
- Working documents associated with snapshots and saved versions.
- References needed to preserve the meaning and recoverability of retained
  project work.

These policies must be reconciled with R4, R6, and R8 and documented in the
corresponding operation contracts.

## R10. Select and test the general model provider

The assistant must allow the user to select the language-model provider used
for subsequent model-assisted requests and test that provider from the same
sidebar options area.

### Acceptance criteria

- Provider selection and testing are accessible before a project is selected.
- The initial provider choices are OpenAI and Ollama.
- The selected provider applies to subsequent model-assisted operations,
  including academic-purpose evaluation, source evaluation, and project work.
- The test action uses the provider selected when the test is initiated.
- The interface presents a pending state before testing the current selection
  and a running state while the test is in progress.
- A successful test presents the response, reported provider and model,
  latency, and token counts when available.
- A failed test identifies the configuration, connection, request, or response
  problem returned by the application.
- The displayed result identifies the provider that was actually tested.
- Changing the provider returns the displayed test state to pending for the
  new selection.

### Provider-change behavior to complete

The treatment of already running and recoverable requests after a provider
change must be specified in their operation contracts.

The contract must identify the provider associated with the attempt and how
continuation uses the retained progress.

## Operating condition

The assistant runs on the user's computer after the repository is obtained,
dependencies are installed, and local configuration is completed.

Each installation keeps its own documents, conversations, and saved work.
External searches require Internet access when used. Work already saved
locally remains available if a search cannot proceed.

Provider credentials and machine-specific settings are supplied by the local
installation.

## Shared failure criterion

When an operation fails or completes only in part, the assistant preserves
work already saved successfully and reports what completed and what remains
pending.

For example, if an edit is saved and the requested versioned copy fails, the
working document retains the edit and the assistant reports that the copy
is still pending.

Deletion reports the outcome of the explicitly confirmed removal and any
pending cleanup under its applicable policy.
