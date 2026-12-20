# Application Boundaries — Component View

This view describes the responsibilities and dependency boundaries of
architecture version 1.0.

It follows the [architecture](../../architecture.md),
[components and interfaces](../../components-and-interfaces.md), and
[user interface](../../user-interface.md).

The package locations are defined in
[source-code organization](../../source-code-organization.md).

The view supports R1–R10.

## Dependency boundaries

```mermaid
flowchart TD
    UI["User interface"]
    S["Application operations and services"]
    M["Domain models"]
    C["Capability contracts"]
    A["Technical adapters"]
    T["Storage and providers"]

    UI --> S
    S --> M
    S --> C
    C --> M
    A -. implements .-> C
    A --> T
```

Solid arrows represent permitted dependency directions between the displayed
responsibilities. The dashed arrow represents implementation of a capability
contract.

The contract-to-model dependency applies when a capability exchanges domain
objects. Each contract defines the data its consumers require.

## Responsibilities and locations

| Participant | Responsibility | Target location |
| --- | --- | --- |
| User interface | Receive requests, selections, attachments, and decisions and present their outcomes. | `sr_assistant/ui/` |
| Application operations and services | Apply rules, coordinate collaborators, and determine operation progression and confirmation. | Functional module services and application-level provider operations. |
| Domain models | Represent concepts and protect applicable invariants. | Named model files within functional modules. |
| Capability contracts | Define inputs, outcomes, effects, and required recovery behavior. | Module contracts and shared capability interfaces. |
| Technical adapters | Translate application capabilities into concrete technical interactions. | Module adapter packages and provider client implementations. |
| Storage and providers | Supply database, filesystem, model, reader, search, and generation mechanisms. | `sr_assistant/storage/` and `sr_assistant/providers/` |

Functional modules own their related concepts and operations.
Cross-module collaboration uses public application operations or explicit
capability contracts.

## Composition

`sr_assistant/dependencies.py` constructs services and connects their concrete
collaborators.

The language-model factory constructs the selected client using its local
configuration.

At runtime, application operations invoke supplied implementations through
their capability contracts.

Composition also supplies the UI with the operations needed for general
provider selection and diagnostics.

## Interaction areas

| UI area | Application responsibility |
| --- | --- |
| Project selection and creation | Establish project context and coordinate purpose verification and creation. |
| Conversation | Handle academic requests, attachments, clarifications, and decisions. |
| Project documents | Retrieve the selected project's sources and working documents and execute their actions. |
| Provider controls | Select the capability for subsequent model-assisted requests and execute an identified diagnostic. |

Document navigation becomes visible when a project is selected.

Provider controls remain available before project selection.

The UI presents state and outcomes returned by application operations.
Services determine prerequisites and persistent effects.

## Example mappings

| Need | Contract responsibility | Implementation |
| --- | --- | --- |
| Evaluate an academic purpose. | Return an academic decision, rejection, clarification, or interrupted outcome. | `projects/adapters/llm/purpose_evaluator.py` |
| Persist creation. | Save and recover the project and creation outcome under the confirmation contract. | `projects/adapters/sqlite/repository.py` |
| Access a source file. | Resolve the selected source within its project and report file availability. | `source_documents/adapters/filesystem/source_files.py` |
| Generate a document copy. | Produce a file from the selected content, presentation, and format. | `working_documents/adapters/generator/document.py` |
| Execute a research query. | Return consulted material and sources. | `research/adapters/search/external.py` |

Deletion combines the responsible module's operation, confirmation,
persistence, and file capabilities according to its policy.

Provider diagnostics use the selected client's common interface and preserve
the identity of the provider tested.

## Scope and verification

The diagram groups responsibilities across the application.
A participant can be realized through several packages, classes, and
functions.

Runtime sequences, transaction boundaries, deletion policies, and recovery
mechanisms are defined in the corresponding contracts and interaction views.

Review the implemented dependencies and exercise services with controlled
collaborators.

Verify concrete adapters for the persistence, file, provider, and generation
guarantees required by their operations.

[Diagram guide](../../diagram-guide.md)
