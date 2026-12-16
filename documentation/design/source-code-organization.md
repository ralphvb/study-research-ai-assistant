# Study and Research AI Assistant

## Source-code organization

This document defines the target organization of the assistant's Python
packages, modules, and files.

It develops the [architecture](architecture.md) and the responsibilities
described in [components and interfaces](components-and-interfaces.md).

The organization was accepted as a draft during the third analysis and design
iteration. User interface refinement and detailed implementation contracts
carry forward into subsequent work.

The directory tree describes the target implementation. Files are introduced
with the increments that use their responsibilities.

## 1. Organization principles

The application uses one Python package, `sr_assistant`, with functional
modules and explicit boundaries for technical capabilities.

The following conventions guide its organization.

- Group related concepts and operations within the responsible functional
  module.
- Give domain model files names that identify their concepts.
- Place application coordination in module services.
- Define required capabilities through consumer-oriented contracts.
- Group adapters by technology or technical capability.
- Centralize shared storage mechanisms and technical providers.
- Assemble services and concrete collaborators through explicit dependency
  injection.
- Organize tests around the responsibilities and integrations they examine.

Responsibilities and dependencies determine the meaning of the structure.
Directory names provide a consistent way to locate their implementation.

## 2. Target directory structure

```text
study-research-ai-assistant/
├── main.py
├── pyproject.toml
├── uv.lock
├── .python-version
├── .env.example
├── .gitignore
├── README.md
├── documentation/
│
├── sr_assistant/
│   ├── __init__.py
│   ├── dependencies.py
│   ├── settings.py
│   │
│   ├── modules/
│   │   ├── projects/
│   │   │   ├── project.py
│   │   │   ├── services.py
│   │   │   ├── contracts.py
│   │   │   └── adapters/
│   │   │       ├── sqlite/
│   │   │       │   └── repository.py
│   │   │       └── llm/
│   │   │           └── purpose_evaluator.py
│   │   │
│   │   ├── source_documents/
│   │   │   ├── source_document.py
│   │   │   ├── services.py
│   │   │   ├── contracts.py
│   │   │   └── adapters/
│   │   │       ├── sqlite/
│   │   │       │   └── repository.py
│   │   │       ├── llm/
│   │   │       │   └── relevance_evaluator.py
│   │   │       └── filesystem/
│   │   │           └── source_files.py
│   │   │
│   │   ├── conversations/
│   │   │   ├── conversation.py
│   │   │   ├── services.py
│   │   │   ├── contracts.py
│   │   │   └── adapters/
│   │   │       └── sqlite/
│   │   │           └── repository.py
│   │   │
│   │   ├── activities/
│   │   │   ├── activity.py
│   │   │   ├── activity_step.py
│   │   │   ├── activity_input.py
│   │   │   ├── services.py
│   │   │   ├── contracts.py
│   │   │   └── adapters/
│   │   │       ├── sqlite/
│   │   │       │   └── repository.py
│   │   │       └── llm/
│   │   │           └── reading_analyzer.py
│   │   │
│   │   ├── work_results/
│   │   │   ├── work_result.py
│   │   │   ├── work_result_source.py
│   │   │   ├── source_location.py
│   │   │   ├── work_result_dependency.py
│   │   │   ├── services.py
│   │   │   ├── contracts.py
│   │   │   └── adapters/
│   │   │       └── sqlite/
│   │   │           └── repository.py
│   │   │
│   │   ├── working_documents/
│   │   │   ├── working_document.py
│   │   │   ├── version_request.py
│   │   │   ├── document_snapshot.py
│   │   │   ├── saved_version.py
│   │   │   ├── services.py
│   │   │   ├── contracts.py
│   │   │   └── adapters/
│   │   │       ├── sqlite/
│   │   │       │   └── repository.py
│   │   │       ├── llm/
│   │   │       │   └── text_drafter.py
│   │   │       └── generator/
│   │   │           └── document.py
│   │   │
│   │   ├── research/
│   │   │   ├── services.py
│   │   │   ├── contracts.py
│   │   │   └── adapters/
│   │   │       ├── search/
│   │   │       │   └── external.py
│   │   │       └── llm/
│   │   │           └── findings_analyzer.py
│   │   │
│   │   └── project_transfer/
│   │       ├── services.py
│   │       ├── contracts.py
│   │       └── adapters/
│   │           └── filesystem/
│   │               └── project_package.py
│   │
│   ├── storage/
│   │   ├── database/
│   │   │   ├── connection.py
│   │   │   ├── migration_runner.py
│   │   │   └── migrations/
│   │   │       └── 001_create_projects.sql
│   │   └── filesystem.py
│   │
│   ├── providers/
│   │   ├── llm/
│   │   │   ├── client.py
│   │   │   ├── factory.py
│   │   │   ├── errors.py
│   │   │   ├── openai/
│   │   │   │   ├── client.py
│   │   │   │   └── settings.py
│   │   │   └── ollama/
│   │   │       ├── client.py
│   │   │       └── settings.py
│   │   ├── readers/
│   │   │   ├── pdf.py
│   │   │   └── word.py
│   │   ├── search/
│   │   └── generator/
│   │
│   └── ui/
│       ├── app.py
│       ├── session.py
│       ├── projects.py
│       ├── conversation.py
│       ├── sources.py
│       ├── documents.py
│       └── transfer.py
│
└── tests/
    ├── unit/
    │   ├── modules/
    │   │   ├── projects/
    │   │   ├── source_documents/
    │   │   ├── conversations/
    │   │   ├── activities/
    │   │   ├── work_results/
    │   │   ├── working_documents/
    │   │   ├── research/
    │   │   └── project_transfer/
    │   └── providers/
    │       └── llm/
    │           └── test_factory.py
    └── integration/
        ├── modules/
        │   ├── projects/
        │   ├── source_documents/
        │   ├── conversations/
        │   ├── activities/
        │   ├── work_results/
        │   ├── working_documents/
        │   ├── research/
        │   └── project_transfer/
        └── storage/
            └── database/
                ├── test_connection.py
                └── test_migrations.py
```

Each Python package contains an `__init__.py`. The tree shows the main package
initializer explicitly for readability.

Search and document-generation provider files are defined when their
implementations are selected. Recovery record representations are added with
the operation contracts that require them.

The UI subtree is the current draft and remains subject to refinement.

## 3. Entry point and composition

| File | Responsibility |
| --- | --- |
| `main.py` | Start the Streamlit application. |
| `sr_assistant/dependencies.py` | Construct application services and connect concrete collaborators. |
| `sr_assistant/settings.py` | Define installation-level configuration. |

Dependency composition selects repositories, evaluators, clients, and other
implementations required by the application.

Services receive their collaborators through explicit parameters or
constructors. They use the application contracts needed by their operations.

Provider-specific configuration remains within the provider package.
Settings and credentials are supplied by the local installation.

## 4. Functional module conventions

### 4.1 Model files

Model filenames use the singular concept they represent, such as `project.py`,
`activity.py`, or `document_snapshot.py`.

A model defines the data and applicable invariants of its concept.
Related supporting types can share the file when that keeps their meaning
and responsibility clear.

Models remain independent of UI state, database rows, and provider response
formats.

The logical model in
[components and interfaces](components-and-interfaces.md#2-logical-information-model)
provides the reference for attributes, relationships, and integrity rules.

### 4.2 Services

`services.py` contains the application operations offered by the module.

Services coordinate prerequisites, user decisions, collaborators, and
confirmation of outcomes. They use the current project and operation context
required by the corresponding case of use.

A service can coordinate several entities and collaborate with other modules.
The responsible module is selected according to the application operation.

For example, reading coordination belongs to `activities`, while document
versioning belongs to `working_documents`.

As responsibilities grow, service files can be divided using operation-specific
names. Such changes preserve identifiable public operations and contract
boundaries.

### 4.3 Contracts

`contracts.py` defines the capabilities required by application consumers.

Distinct needs receive distinct contracts. For example, purpose evaluation
and project persistence have separate interfaces.

Python protocols can express compatible signatures. Contract documentation
defines the behavior that signatures alone cannot establish, including
confirmation, pending work, errors, and recovery.

Contracts use application concepts and results. Technical adapters perform
the conversions required by their implementations.

### 4.4 Adapters

Adapter subdirectories identify their technology or capability.

| Directory | Responsibility |
| --- | --- |
| `sqlite/` | Persistence operations and conversion between records and application objects. |
| `llm/` | Model-assisted evaluation, explanation, or drafting under an application contract. |
| `filesystem/` | Module-specific file and package handling. |
| `search/` | Translation between application research needs and search capabilities. |
| `generator/` | Translation between document-delivery contracts and file-generation capabilities. |

Within `sqlite/`, `repository.py` identifies the persistence implementation.
Other filenames describe their function, such as `purpose_evaluator.py`,
`reading_analyzer.py`, or `source_files.py`.

The research adapter uses `search/external.py`.

Adapters report outcomes according to their contracts, including the
translation of technical failures into meaningful application results.

## 5. Shared storage

`storage/` provides mechanisms used by module-specific persistence adapters.

| Location | Responsibility |
| --- | --- |
| `database/connection.py` | SQLite connection configuration and lifecycle support. |
| `database/migration_runner.py` | Apply schema changes in the defined sequence and record their application. |
| `database/migrations/` | SQL files defining the workspace schema and its subsequent evolution. |
| `filesystem.py` | Shared filesystem operations used by module adapters. |

Migration filenames use an ordered numeric prefix and a descriptive name.
`001_create_projects.sql` names the first planned schema increment.
Its SQL is defined with the corresponding models and persistence contracts.

Repository operations use the connection and coordination scope defined for
their application operation. Transactions involving several repositories
require compatible participation in that scope.

File and database coordination follows the recovery requirements documented
for the operation.

## 6. Technical providers

`providers/` groups technical capabilities used by application adapters.

### 6.1 Language-model providers

| Location | Responsibility |
| --- | --- |
| `llm/client.py` | Common client contract and shared message and response types. |
| `llm/factory.py` | Construct the selected provider client. |
| `llm/errors.py` | Common client errors exposed to consumers. |
| `llm/openai/client.py` | OpenAI API communication and response conversion. |
| `llm/openai/settings.py` | OpenAI-specific configuration and validation. |
| `llm/ollama/client.py` | Ollama API communication and response conversion. |
| `llm/ollama/settings.py` | Ollama-specific configuration and validation. |

Each provider keeps its own implementation details within its package.

Module adapters use the common client capability to implement their specific
application contracts. For example, the purpose evaluator prepares academic
input and interprets the returned content.

### 6.2 Readers, search, and generation

| Location | Responsibility |
| --- | --- |
| `readers/pdf.py` | Extract available PDF structure, text, and locations. |
| `readers/word.py` | Extract supported Word content and available locations. |
| `search/` | Implement selected search capabilities and their provider-specific handling. |
| `generator/` | Implement selected document-generation capabilities. |

The required document formats and failure behavior follow R2, R3, and R7.
Specific libraries, provider packages, and format implementations are selected
and verified during their increments.

## 7. User interface

The UI translates user actions into application operations and presents
their outcomes.

| Draft file | Responsibility |
| --- | --- |
| `app.py` | Application presentation entry and navigation. |
| `session.py` | Presentation state associated with the current interaction. |
| `projects.py` | Project creation and selection. |
| `conversation.py` | Conversational requests, clarifications, and decisions. |
| `sources.py` | Source submission, selection, and availability. |
| `documents.py` | Working-document interaction and copy delivery. |
| `transfer.py` | Project export and import interaction. |

Application services determine academic decisions, operation order, and
persistent outcomes. Durable progress and recoverable requests are preserved
through application persistence.

UI refinement will determine the final component boundaries, navigation,
and interaction-state handling.

## 8. Dependency and collaboration rules

The implementation follows these rules.

1. Domain models express their concepts and applicable invariants.
2. Services coordinate application behavior through explicit contracts.
3. Contract definitions remain independent of concrete adapters.
4. Adapters implement contracts using storage and provider capabilities.
5. Cross-module collaboration uses public operations or explicit capability
   contracts.
6. The UI invokes application operations and presents their outcomes.
7. Dependency composition constructs and connects concrete implementations.

Public operations and their consumers are identified during detailed design.
Review cross-module dependencies for cycles and conflicting ownership.

Where an operation requires several persistent effects, define the
confirmation boundary and recovery evidence before implementing the writes.

## 9. Design patterns in the structure

| Pattern or technique | Structural realization |
| --- | --- |
| Factory function | `providers/llm/factory.py` selects and constructs a client. |
| Dependency injection | `dependencies.py` supplies collaborators to services and adapters. |
| Adapter | Module adapter packages translate application contracts to technical capabilities. |
| Repository | Module persistence contracts and their SQLite implementations. |

SOLID principles guide the review of responsibilities, extension points,
contract behavior, interface scope, and dependency direction.

Singleton and Unit of Work remain candidates for specific lifecycle and
coordination requirements. Their adoption requires a defined problem,
implementation scope, and verification plan.

## 10. Test organization

`tests/unit/` contains isolated checks of model rules and application decisions.
Its structure follows the modules and technical components under examination.

`tests/integration/` checks real collaborations, including SQLite repositories,
schema changes, file operations, and provider translation where applicable.

Test filenames identify the responsibility examined.

```text
tests/
├── unit/
│   └── modules/
│       └── projects/
│           ├── test_project.py
│           └── test_services.py
└── integration/
    └── modules/
        └── projects/
            └── test_sqlite_repository.py
```

Shared fixtures are introduced in the nearest suitable `conftest.py` when
tests need common preparation.

Controlled substitutes implement the capabilities required by unit tests.
Their tested scope is recorded separately from integration guarantees such
as persistence after restart.

## 11. Evolution and review

Each implementation increment records its correspondence to requirements,
use cases, models, contracts, and checks.

Review the organization when a change reveals unclear ownership, dependency
cycles, excessive responsibility in one component, or incompatible
confirmation boundaries.

Files and packages can be refined while preserving the agreed operation
semantics and updating their documented responsibilities.

The current continuity work includes UI refinement, concrete recovery
representations, transaction coordination, and selection of search and
document-generation implementations.