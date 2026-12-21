# Study and Research AI Assistant

## Source-code organization

This document defines the target Python packages, modules, and files for
architecture version 1.0.

It follows the [architecture](architecture.md),
[components and interfaces](components-and-interfaces.md), and
[user interface](user-interface.md).

The structure supports requirements R1–R10. Files are implemented with the
increments that use their responsibilities.

Concrete recovery representations, provider-change policies, and deletion
effects are developed through their application contracts.

## 1. Organization principles

The application uses one Python package, `sr_assistant`.

The organization follows these conventions.

- Group related concepts and operations within their responsible module.
- Give model files names identifying their concepts.
- Place application coordination in services.
- Define required capabilities through consumer-oriented contracts.
- Group adapters by technology or capability.
- Centralize shared storage mechanisms and technical providers.
- Assemble concrete collaborators through explicit dependency injection.
- Organize the UI by interaction area.
- Organize tests around the responsibilities and integrations examined.

Responsibilities and dependency rules define the meaning of the directory
structure.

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
│   │   │   ├── project_creation_request.py
│   │   │   ├── purpose_evaluation.py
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
│       ├── sidebar/
│       │   ├── projects.py
│       │   └── options/
│       │       ├── navigation.py
│       │       └── provider.py
│       ├── conversation/
│       │   ├── history.py
│       │   ├── composer.py
│       │   └── decisions.py
│       └── project_files/
│           ├── view.py
│           ├── source_documents.py
│           ├── working_documents.py
│           ├── actions.py
│           └── preview.py
│
└── tests/
```

Each Python package under `sr_assistant/` contains an `__init__.py`.
The tree shows the main initializer explicitly for readability.

The `tests/` directory follows the path mappings in
[Test organization](#10-test-organization). Its directories use pytest
collection with `importlib` and do not require `__init__.py` files.

Test files and directories are introduced with the responsibilities they
verify. UI and provider checks follow the same organization when their
execution scope is defined.

Search and generation provider files are selected during their implementation
increments.

### 2.1 Repository automation and development support

The application organization above is complemented by repository
automation and development-support files.

These files belong to construction and verification.
They are separate from the `sr_assistant` application package.

```text
.github/
├── workflows/
│   ├── ci.yaml
│   ├── environment.yaml
│   ├── documentation.yaml
│   ├── semgrep.yaml
│   └── trivy.yaml
└── security/
    ├── security.py
    ├── tools.toml
    ├── exceptions.json
    ├── semgrep/
    │   ├── fetch_semgrep_rules.py
    │   ├── rules.toml
    │   └── rules/
    │       ├── LICENSE.txt
    │       ├── blocking/
    │       └── audit/
    └── trivy/
        ├── install_trivy.sh
        ├── trivy.yaml
        └── trivy-secret.yaml
```

| Location | Responsibility |
| --- | --- |
| `.github/workflows/ci.yaml` | Coordinate CI activation and verification workflows. |
| `.github/workflows/environment.yaml` | Verify Python and dependency preparation and execute unit tests. |
| `.github/workflows/documentation.yaml` | Check Markdown and internal links. |
| `.github/workflows/trivy.yaml` | Coordinate secret and dependency checks. |
| `.github/workflows/semgrep.yaml` | Coordinate blocking and audit code checks. |
| `.github/security/security.py` | Prepare indexed snapshots, coordinate scanners, and apply result policies. |
| `.github/security/tools.toml` | Record scanner versions, rule-source revision, and dependency thresholds. |
| `.github/security/exceptions.json` | Record exact, reviewed, expiring exceptions. |
| `.github/security/semgrep/rules.toml` | Declare selected blocking and audit rule sources. |
| `.github/security/semgrep/fetch_semgrep_rules.py` | Obtain and prepare the selected rule sources. |
| `.github/security/semgrep/rules/` | Retain selected rule files and their license. |
| `.github/security/trivy/install_trivy.sh` | Install the selected native Trivy release. |
| `.github/security/trivy/trivy.yaml` | Configure general Trivy output. |
| `.github/security/trivy/trivy-secret.yaml` | Configure the secret-scanning path policy. |
| `.pre-commit-config.yaml` | Select local commit-time checks. |
| `.markdownlint.jsonc` | Configure Markdown rules. |
| `.lychee.toml` | Configure local-link checks. |

The `.github/security/` location is a repository convention.
Its scripts support both local hooks and GitHub Actions.

Shared coordination and cross-tool policies remain directly under
`security/`. Tool-specific files reside under `semgrep/` or `trivy/`.

The Semgrep downloader and coordinator read the same `rules.toml`
manifest. The coordinator does not import the downloader.

The scripts are standalone development tools.
They do not introduce additional application packages or functional
modules.

Application models, services, contracts, providers, storage, and UI do not
import these scripts or depend on the scanners.

Running the assistant does not require scanner installation.
Changing a scanner does not require changing academic operations.

Reusable workflows reside directly in `.github/workflows/`.
Supporting scripts and policy files reside outside that directory.

This organization records construction and verification support while
preserving architecture version 1.0.

## 3. Entry point and composition

| File | Responsibility |
| --- | --- |
| `main.py` | Start the Streamlit application. |
| `dependencies.py` | Construct services and connect concrete collaborators. |
| `settings.py` | Define installation-level configuration. |

Services receive their required collaborators through explicit parameters
or constructors.

Provider-specific configuration resides within the provider package.

General provider selection determines the capability supplied to subsequent
model-assisted requests.

The UI receives the application operations required for selection and
diagnostics through dependency composition. Their detailed signatures and
implementation placement are finalized with R10.

## 4. Functional module conventions

### 4.1 Model files

Model filenames identify their singular concepts.

Each model represents its data and applicable invariants.
Closely related supporting types can share a file when their responsibilities
remain clear.

Models are independent of UI state, database representations, and provider
response formats.

The [logical information model](components-and-interfaces.md#2-logical-information-model)
defines the reference concepts and relationships.

Additional representations for pending requests and recovery are located
with the responsibility that administers them.

### 4.2 Services

`services.py` implements the module's application operations.

Services coordinate prerequisites, user decisions, collaborators,
confirmation, and recovery according to their contracts.

Reading coordination belongs to `activities`.
Versioning belongs to `working_documents`.
Source access and deletion belong to `source_documents`.

Cross-module operations preserve explicit ownership and consistency
boundaries.

Service files can be divided by operation as their responsibilities grow.

### 4.3 Contracts

`contracts.py` defines the capabilities consumers require.

Purpose evaluation and project persistence, for example, use separate
contracts.

Python protocols can express compatible signatures.
Contract documentation defines results, effects, errors, confirmation,
and recovery semantics.

Contracts use application data and concepts.
Adapters translate technical representations into those forms.

### 4.4 Adapters

| Directory | Responsibility |
| --- | --- |
| `sqlite/` | Implement persistence and conversion between records and application objects. |
| `llm/` | Implement model-assisted evaluation, explanation, or drafting. |
| `filesystem/` | Implement module-specific file or package handling. |
| `search/` | Translate application search needs and retrieved material. |
| `generator/` | Translate document-delivery contracts into generation capabilities. |

Within `sqlite/`, `repository.py` identifies the persistence implementation.

Other filenames identify their task, including `purpose_evaluator.py`,
`reading_analyzer.py`, and `source_files.py`.

The research search adapter is `search/external.py`.
The document-generation adapter is `generator/document.py`.

## 5. Shared storage

| Location | Responsibility |
| --- | --- |
| `storage/database/connection.py` | SQLite connection configuration and lifecycle support. |
| `storage/database/migration_runner.py` | Apply schema changes in sequence and record their application. |
| `storage/database/migrations/` | SQL defining the workspace schema and subsequent changes. |
| `storage/filesystem.py` | Shared filesystem operations used by module adapters. |

Migration names use an ordered numeric prefix and descriptive name.
`001_create_projects.sql` identifies the first planned schema increment.
Its content is developed with the corresponding models and contracts.

Repository operations participate in the coordination scope required by the
application operation.

Record and file coordination, including deletion cleanup, follows the
applicable recovery contract.

## 6. Technical providers

### 6.1 Language-model providers

| Location | Responsibility |
| --- | --- |
| `llm/client.py` | Common client contract and shared message and response types. |
| `llm/factory.py` | Construct the selected client. |
| `llm/errors.py` | Common client errors. |
| `llm/openai/client.py` | OpenAI communication and response conversion. |
| `llm/openai/settings.py` | OpenAI configuration and validation. |
| `llm/ollama/client.py` | Ollama communication and response conversion. |
| `llm/ollama/settings.py` | Ollama configuration and validation. |

Module adapters use the common client capability to implement their
application-specific contracts.

Provider diagnostics also use the configured client through their
application operation.

### 6.2 Readers, search, and generation

| Location | Responsibility |
| --- | --- |
| `readers/pdf.py` | Extract available PDF structure, material, and locations. |
| `readers/word.py` | Extract supported Word content and available locations. |
| `search/` | Implement selected search providers. |
| `generator/` | Implement selected document-generation capabilities. |

Libraries and provider-specific files are chosen and verified during the
increments that require them.

## 7. User interface

The UI is organized by interaction area.

### 7.1 Composition and presentation state

| File | Responsibility |
| --- | --- |
| `app.py` | Compose the sidebar and selected main view using supplied application operations. |
| `session.py` | Manage selected context, view, message drafts, document detail, and open controls. |

Message drafts and conversation selections remain associated with their
project and conversation.

The application persists academic work and recoverable operation state.

### 7.2 Sidebar

| File | Responsibility |
| --- | --- |
| `sidebar/projects.py` | Present project selection and creation. |
| `sidebar/options/navigation.py` | Present Conversation and the context-dependent Documents option. |
| `sidebar/options/provider.py` | Present general provider selection, the test action, and its outcome. |

Documents is visible when a project is selected.

Provider controls remain accessible before project selection.
The test result identifies the provider actually tested.

### 7.3 Conversation

| File | Responsibility |
| --- | --- |
| `conversation/history.py` | Present ordered messages, references, and operation outcomes. |
| `conversation/composer.py` | Collect messages and attachments and submit application requests. |
| `conversation/decisions.py` | Present clarifications and decisions requested by the application. |

Application services determine intent handling, prerequisites, and operation
progression.

### 7.4 Project documents

| File | Responsibility |
| --- | --- |
| `project_files/view.py` | Compose the selected project's document groups and empty states. |
| `project_files/source_documents.py` | Present source entries and connect their actions. |
| `project_files/working_documents.py` | Present working documents and connect state selection and actions. |
| `project_files/actions.py` | Present View, Download, Delete, and the deletion confirmation. |
| `project_files/preview.py` | Present document detail and the return action. |

Changing projects updates the list and clears the previous document selection.

Source download retrieves the stored file.
Working-document download requests generation under R7.

Application services determine deletion effects and verify completion.
The UI presents those effects and updates according to the returned outcome.

The [UI specification](user-interface.md) defines interaction details and
remaining decisions.

## 8. Dependency and collaboration rules

1. Models express concepts and applicable invariants.
2. Services coordinate application behavior through contracts.
3. Contract definitions remain independent of concrete adapters.
4. Adapters implement contracts using storage and providers.
5. Cross-module collaboration uses public operations or explicit capabilities.
6. The UI invokes application operations and presents outcomes.
7. Dependency composition constructs and connects implementations.

Review collaborations for cycles and conflicting ownership.

Operations with several persistent effects define their confirmation
boundary and recovery evidence before the affected writes are implemented.

## 9. Design patterns in the structure

| Pattern or technique | Realization |
| --- | --- |
| Factory function | `providers/llm/factory.py` constructs the selected client. |
| Dependency injection | `dependencies.py` supplies collaborators. |
| Adapter | Technology-specific module packages implement application capabilities. |
| Repository | Persistence contracts and their SQLite implementations. |

SOLID guides review of responsibilities, extension points, substitution,
interface scope, and dependency direction.

Singleton and Unit of Work remain candidates for specific lifecycle and
coordination problems.

## 10. Test organization

Tests are grouped first by verification level under `tests/unit/` or
`tests/integration/`.

Within each level, tests of an individual component mirror its path relative
to `sr_assistant/`. The test filename adds the `test_` prefix to the
component's module name.

The following mappings illustrate the convention. Paths under `tests/`
include the verification level.

| Component path under `sr_assistant/` | Test path under `tests/` |
| --- | --- |
| `modules/projects/project.py` | `unit/modules/projects/test_project.py` |
| `modules/projects/purpose_evaluation.py` | `unit/modules/projects/test_purpose_evaluation.py` |
| `modules/projects/adapters/llm/purpose_evaluator.py` | `unit/modules/projects/adapters/llm/test_purpose_evaluator.py` |
| `providers/llm/ollama/settings.py` | `unit/providers/llm/ollama/test_settings.py` |
| `modules/projects/services.py` | `unit/modules/projects/test_services.py` |
| `providers/llm/factory.py` | `unit/providers/llm/test_factory.py` |
| `modules/projects/adapters/sqlite/repository.py` | `integration/modules/projects/adapters/sqlite/test_repository.py` |
| `storage/database/connection.py` | `integration/storage/database/test_connection.py` |
| `storage/database/migration_runner.py` | `integration/storage/database/test_migration_runner.py` |

These mappings include planned components and checks. Files are introduced
with their implementation increments.

Unit tests examine invariants, configuration rules, and isolated component
behavior with controlled inputs and collaborators. The purpose adapter can
be examined with a stub client at this level.

Integration tests examine concrete combinations and their guarantees,
including persistence, file coordination, and provider integration.
Classification follows the boundaries and guarantees exercised.

Tests spanning several components use a scenario-oriented filename within
the scope of the module coordinating the operation. They do not require a
one-to-one correspondence with a production file.

Test directories use pytest's `importlib` import mode. This permits repeated
filenames such as `test_settings.py` in different provider directories
without requiring `__init__.py` files for collection.

Tests import application components through `sr_assistant`. Shared fixtures
are introduced in the nearest suitable `conftest.py`; test modules do not
import one another.

Directories and test files are created when they provide an actual check.
An empty test file is not required for every production module.

The [verification strategy](verification-strategy.md) defines test execution,
scenario scope, and evidence reporting.

## 11. Evolution and review

Each increment connects its files to requirements, use cases, models,
contracts, and checks.

Review the structure when implementation reveals unclear ownership,
dependency cycles, or incompatible confirmation boundaries.

The following details carry forward.

- Concrete recovery representations.
- Transactions involving several repositories and files.
- Source and working-document deletion policies.
- Provider changes during running or recoverable requests.
- Conversation selection and project-transfer control placement.
- Document-preview and version-selection details.
- Search and generation implementations.

Refinements preserve identifiable responsibilities and update the related
design and verification references.
