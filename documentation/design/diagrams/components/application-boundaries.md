# Application Boundaries — Component View

This view describes the responsibilities and dependency boundaries of the
assistant's modular application.

It follows the [architecture](../../architecture.md) and
[components and interfaces](../../components-and-interfaces.md).
The package locations are defined in
[source-code organization](../../source-code-organization.md).

The view supports R1–R8 by showing how application operations use contracts
and technical implementations.

## Dependency boundaries

```mermaid
flowchart TD
    UI["User interface"]
    S["Application services"]
    M["Domain models"]
    C["Application capability contracts"]
    A["Module adapters"]
    T["Storage and technical providers"]

    UI --> S
    S --> M
    S --> C
    C --> M
    A -. implements .-> C
    A --> T
```

Solid arrows represent permitted dependency directions between the displayed
responsibilities. The dashed arrow represents implementation of an application
contract.

The contract-to-model dependency applies when a capability exchanges domain
objects. Individual contracts define the data required by their consumers.

## Responsibilities and locations

| Participant | Responsibility | Target location |
| --- | --- | --- |
| User interface | Translate user actions into application operations and present their outcomes. | `sr_assistant/ui/` |
| Application services | Apply rules, coordinate collaborators, and determine whether an operation can proceed or be confirmed. | `sr_assistant/modules/<module>/services.py` |
| Domain models | Represent concepts and protect their applicable invariants. | Named model files within each module. |
| Application capability contracts | Define the inputs, results, effects, and recovery behavior required from collaborators. | `sr_assistant/modules/<module>/contracts.py` |
| Module adapters | Translate between application contracts and concrete technologies. | `sr_assistant/modules/<module>/adapters/` |
| Storage and technical providers | Supply database, filesystem, model, reading, search, and generation mechanisms. | `sr_assistant/storage/` and `sr_assistant/providers/` |

## Composition

`sr_assistant/dependencies.py` constructs the services and their concrete
collaborators.

A service receives the capabilities it needs. For example, project creation
receives a purpose evaluator and persistence operations through application
contracts.

At runtime, the service invokes the supplied adapter. The service's source
dependencies remain expressed through its application contracts.

The language-model factory constructs the selected provider client.
Dependency composition connects that client to the relevant module adapters.

## Example mapping

| Application need | Contract responsibility | Concrete implementation |
| --- | --- | --- |
| Evaluate an academic purpose. | Return an academic decision, rejection, clarification, or interrupted outcome. | `projects/adapters/llm/purpose_evaluator.py` |
| Persist project creation. | Save and recover the project and its creation outcome according to the confirmation contract. | `projects/adapters/sqlite/repository.py` |
| Generate a document copy. | Produce a file from the selected content, presentation, and format. | `working_documents/adapters/generator/document.py` |
| Execute a research query. | Return consulted material and sources under the research contract. | `research/adapters/search/external.py` |

## Scope and verification

The diagram groups responsibilities across the application. Functional modules
can contain several models, services, contracts, and adapters.

Cross-module collaboration, runtime sequences, transaction boundaries, and
recovery mechanisms are developed in their corresponding operation contracts
and interaction views.

Review this view against the implemented dependencies. Exercise services with
controlled collaborators, then verify the concrete adapters and their required
integration guarantees.

The draft UI structure and detailed recovery mechanisms carry forward into
implementation refinement.

[Diagram guide](../../diagram-guide.md)