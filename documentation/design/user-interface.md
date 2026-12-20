# Study and Research AI Assistant

## User interface

This document defines the user interface associated with architecture
version 1.0.

It follows the [functional specification](../requirements/functional-specification.md),
[architecture](architecture.md), and
[components and interfaces](components-and-interfaces.md).

The interface provides a project sidebar and a main area for conversation
or project documents. The selected project determines the academic context
and the materials displayed.

The accepted mockups illustrate layout and navigation. Their example project
names, document names, and conversation content are illustrative.

## 1. Screen organization

| Area | Content |
| --- | --- |
| Application identity | Assistant name and visual identity at the top of the sidebar. |
| Projects | Project list, project selection, and access to project creation. |
| Options | Navigation between conversation and documents. |
| Provider | General language-model provider selection, model test action, and test result. |
| Main area | The selected project's conversation or document list and selected document content. |

The project list occupies the upper sidebar.
Navigation and provider controls occupy its lower area.

The main area identifies the selected project.

## 2. Project context

### 2.1 Project selection

Selecting a project establishes the context for its conversations, incorporated
sources, working documents, and saved work.

The sidebar indicates which project is selected.

When the selected project changes, the application updates the main content
and clears the previous project's selected document and open document actions.

The selected view is retained across project changes. When the documents view
is active, selecting another project displays that project's documents.

Conversation selection and message drafts remain associated with their own
project and conversation context.

### 2.2 Project creation

The projects area provides access to project creation.

The interaction collects a project name, proposed academic purpose, and an
optional initial document.

The application handles purpose verification, clarification, source relevance,
and saving according to UC-01.

The interface presents the application's decision and any pending question.
When the initial attachment is rejected or its relevance remains pending,
the user can supply context, replace it, or explicitly continue without it.

Project availability is displayed after the application verifies the requested
creation outcome.

The detailed form presentation is refined during the project-creation
implementation increment.

## 3. Navigation

The options area provides two views.

| View | Availability | Main content |
| --- | --- | --- |
| Conversation | Used within the selected project's conversation context. | History, request composer, attachments, and pending decisions. |
| Documents | Visible when a project is selected. | Incorporated sources and working documents belonging to that project. |

The active view is visually indicated.

When there is no selected project, the documents option is hidden.
Project selection and creation remain accessible, together with provider
selection and testing.

Switching between conversation and documents preserves the selected
conversation and the message being prepared.

## 4. General provider selection and model testing

### 4.1 Provider selection

The provider controls are located in the sidebar options area.

The selection applies to subsequent assistant requests that require a
language model, including academic evaluation and project work.

The initial provider choices are OpenAI and Ollama.

Provider configuration is supplied by the local installation. The interface
presents configuration or connection problems returned by the application.

The handling of an already running or recoverable request when the provider
selection changes is specified in the corresponding operation contract.

### 4.2 Model test

The model test action appears beside the provider selection within the same
sidebar section.

The user selects a provider and activates the test action.
The interface invokes the prepared diagnostic operation for that provider.

| Test outcome | Presentation |
| --- | --- |
| Pending | Indicate that the current selection has not yet been tested. |
| Running | Show that the selected provider is being contacted. |
| Successful | Show the response, reported provider and model, latency, and available token counts. |
| Failed | Present the configuration, connection, request, or response problem returned by the operation. |

The result identifies the provider that was actually tested.

Changing the selected provider returns the displayed test state to pending
for the new selection.

A compact status can remain visible while the response and metrics are
presented in an expandable detail area.

## 5. Conversation view

### 5.1 History

The main conversation area identifies the active project and presents the
selected conversation's ordered history.

Messages distinguish the user and assistant. Source references, limitations,
operation outcomes, and pending questions remain associated with the
corresponding response.

Conversation history is retrieved through application services.

### 5.2 Request composer

The composer receives the user's message and provides attachment and send
controls.

Attachments follow the document-admission rules in R1 and R2.

The interface submits the request with its project and conversation context.
Application services interpret the request, check prerequisites, and determine
which operation can proceed.

The message being prepared is retained when switching views.

### 5.3 Clarifications and decisions

The conversation presents the questions and decisions required by the
application.

| Situation | Interaction |
| --- | --- |
| Purpose or requested scope is unclear. | Ask for the specific missing information. |
| A source is admitted and saved. | Offer reading and wait for a subsequent user instruction. |
| A research question is identified. | Obtain authorization before external search. |
| A finding can contribute to the work. | Present the contribution and reference and obtain the adoption decision. |
| Presentation instructions leave aspects open. | Ask whether to apply current APA rules or leave those aspects unspecified. |
| Several records match a request. | Ask the user to identify the intended activity, result, document, or version. |

The application records recoverable decisions and operation state through
its persistence capabilities.

The interaction for creating and selecting among several conversations
remains part of the detailed UI work.

## 6. Documents view

### 6.1 Project document list

The documents view displays the selected project's name and two groups.

| Group | Content |
| --- | --- |
| Incorporated sources | Files admitted and saved as source documents. |
| Working documents | Documents developed within the project. |

Each item identifies the document clearly.
Source entries can show their filename and available format.

Working-document versions remain associated with their document.
Their selection is refined within the document-detail interaction.

A project with no documents displays an appropriate empty state.
Groups with no items can identify their own empty state.

New source admission continues through the project-creation or conversation
interaction defined by the applicable use case.

### 6.2 Document actions

Selecting a document reveals an expandable action menu.

| Action | Incorporated source | Working document |
| --- | --- | --- |
| View | Retrieve and display the available source file or extracted content. | Display the current content or the selected saved version. |
| Download | Obtain a copy of the stored source file. | Request generation from the selected document state according to R7. |
| Delete | Present confirmation and invoke the source-deletion operation. | Present confirmation and invoke the working-document deletion operation. |

The shared menu component presents the available actions.
The source and working-document components connect them to the appropriate
application operations.

### 6.3 Document detail

The view action opens the selected document's detail within the main area.
A return action restores the project document list.

The detail identifies the document and, where applicable, the selected version.

The presentation depends on the document type and available reader or viewing
capabilities. Partial access and unavailable content are reported using the
application's outcome.

The precise preview controls and version-selection presentation are refined
during implementation.

### 6.4 Downloads

For an incorporated source, downloading retrieves the stored file.

For a working document, downloading requests a generated copy of the selected
state. The application resolves content, presentation, output format, and
fallback behavior according to R7.

The interface identifies the delivered format and reports a pending or failed
generation outcome when applicable.

### 6.5 Deletion

Deletion requires an explicit confirmation identifying the selected document.

The confirmation explains the effects determined by the application contract,
including any consequences for related records.

After confirmed completion, the interface refreshes the document list and
clears the deleted document's detail and selection.

Partial outcomes identify what was removed and what remains pending.

The effects on saved results, activities, snapshots, and versions require
explicit deletion policies before the corresponding contracts are finalized.

## 7. Presentation state

Presentation state is managed by `ui/session.py`.

| State | Purpose |
| --- | --- |
| Selected project | Determines the current academic context. |
| Active view | Chooses conversation or documents. |
| Selected conversation | Identifies the history and request context. |
| Message draft | Retains the message being prepared in its conversation context. |
| Selected document | Identifies the project document opened for detail. |
| Selected version | Identifies the saved state being consulted or requested. |
| Open controls | Tracks menus, confirmations, and panels involved in the interaction. |
| Selected provider and test presentation | Associates provider selection with its displayed diagnostic state. |

Persisted histories, academic progress, saved versions, and recoverable
operations are retrieved through application services.

## 8. UI package responsibilities

| File | Responsibility |
| --- | --- |
| `ui/app.py` | Compose the sidebar and active main view using the supplied application services. |
| `ui/session.py` | Manage presentation state and context transitions. |
| `ui/sidebar/projects.py` | Present project selection and creation. |
| `ui/sidebar/options/navigation.py` | Present view navigation and contextual availability. |
| `ui/sidebar/options/provider.py` | Present general provider selection and model testing. |
| `ui/conversation/history.py` | Present the ordered conversation history and response information. |
| `ui/conversation/composer.py` | Collect messages and attachments and submit application requests. |
| `ui/conversation/decisions.py` | Present clarifications and decisions requested by the application. |
| `ui/project_files/view.py` | Compose the selected project's document groups and empty states. |
| `ui/project_files/source_documents.py` | Present source entries and connect their actions. |
| `ui/project_files/working_documents.py` | Present working documents and connect their actions and version selection. |
| `ui/project_files/actions.py` | Present the shared document menu and deletion confirmation. |
| `ui/project_files/preview.py` | Present the selected document detail and return action. |

Dependency composition supplies the operations required by these components.
Application services determine academic behavior and persistent outcomes.

## 9. Verification scenarios

The interface is examined through the following representative scenarios.

- Open the application without a selected project and verify that the documents
  option is hidden.
- Select a project and verify that its document navigation becomes available.
- Open documents and verify that every listed item belongs to the active project.
- Switch projects while viewing documents and verify updated contents and
  cleared document selection.
- Switch between views and recover the selected conversation and message draft.
- Select a provider, execute its test, and inspect the provider-specific outcome.
- Change the provider and verify that the displayed test state corresponds
  to the new selection.
- Open a source and request its stored file.
- Open a working document and request a copy of the selected state.
- Cancel deletion and verify that the document remains available.
- Confirm deletion and examine the list, selection, and reported effects.
- Exercise the offer and subsequent instruction required before reading.
- Exercise research authorization and the later adoption decision.

The [verification strategy](verification-strategy.md) defines evidence scope.
The [traceability matrix](../requirements/traceability.md) links these checks
to their requirements and contracts.

## 10. Remaining interaction decisions

The following details carry forward.

- Creation and selection controls for multiple conversations.
- Placement of project import and export controls.
- Exact document-preview and version-selection controls.
- Effects of source deletion on saved results and activities.
- Effects of working-document deletion on snapshots and saved versions.
- Treatment of running and recoverable requests after a provider change.

These decisions refine the accepted screen organization and are recorded
with their affected application contracts and checks.
