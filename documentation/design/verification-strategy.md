# Study and Research AI Assistant

## Verification strategy

This document defines the verification approach for implementing the assistant's
requirements and architectural draft.

It follows the [architecture](architecture.md),
[components and interfaces](components-and-interfaces.md), and
[source-code organization](source-code-organization.md).

The [functional specification](../requirements/functional-specification.md)
defines the acceptance criteria. The
[traceability matrix](../requirements/traceability.md) connects requirements,
use cases, design, and verification evidence.

The third analysis and design iteration establishes this strategy.
Implementation checks are recorded as the corresponding increments are built
and exercised.

## 1. Verification objectives

Verification examines whether the implementation preserves the documented
behavior and the contracts of its participating components.

The principal objectives are to establish evidence for the following concerns.

- Academic-purpose verification and source-admission decisions.
- Required user instructions and approvals before application actions.
- Reading coverage, source references, saved results, and resumable progress.
- Retrieval and continuation within the correct project.
- Scoped editing, version capture, and delivery of the selected state.
- Consistency between records, files, and operation outcomes.
- Recovery of the same request after interruption or lost confirmation.
- Independent project copies with valid restored references.
- Substitution of technical implementations through application contracts.

Evidence is interpreted within the conditions and scope of the executed check.

## 2. Verification levels and scope

### 2.1 Unit tests

Unit tests exercise model invariants and application decisions with controlled
inputs and collaborators.

They cover responsibilities such as purpose-decision handling, prerequisite
checks, selection of the next pending reading step, and preservation of a
version request's selected capture.

Controlled evaluators and repositories provide predictable outcomes.
These substitutes expose the behavior needed by the service under test.

| Example | Observation |
| --- | --- |
| Purpose evaluation requires clarification. | Creation remains pending and the missing context is reported. |
| Purpose evaluation rejects the request. | The service reports the reason and completes the attempt with the documented rejection outcome. |
| A source is still pending incorporation. | Reading remains pending until incorporation and the subsequent instruction are confirmed. |
| Reading has two completed steps. | Continuation selects the first pending part and includes the saved results. |
| A version request has an existing snapshot. | Retry continues with that snapshot. |
| A research finding awaits adoption. | The contribution remains pending until the user's decision. |

Unit checks provide evidence about the tested rules and service decisions.
Their persistence substitutes have a defined, limited scope.

### 2.2 Integration tests

Integration tests exercise concrete collaborators and the guarantees required
from their combination.

| Area | Verification scope |
| --- | --- |
| SQLite | Schema application, constraints, record conversion, transaction behavior, and recovery after reopening. |
| Filesystem | File availability, record associations, interrupted writes, and recoverable partial outcomes. |
| Model adapters | Request preparation, response conversion, output validation, and translation of provider errors. |
| Document readers | Extracted material, available locations, and reported extraction gaps. |
| Search adapters | Query translation, source information, interrupted results, and unavailable-service handling. |
| Document generation | Selected content and presentation, requested format, fallback behavior, and file availability. |
| Project transfer | Consistent capture, compatibility checks, restoration, identity assignment, and reconstructed references. |

SQLite recovery tests use temporary on-disk databases when the scenario
requires reopening connections or restarting a process.

Network-bound adapters can be exercised against controlled transport responses.
Separate checks establish behavior with the actual configured service when
that evidence is needed.

### 2.3 Shared contract scenarios

Shared scenarios examine the behavior required from interchangeable
implementations.

A contract scenario identifies the applicable input, expected outcome,
effects, and error semantics.

| Contract | Common behavior to examine |
| --- | --- |
| Language-model client | Shared message and response representation, usable output conditions, and meaningful errors. |
| Purpose evaluator | Academic, rejected, clarification, and interrupted-evaluation outcomes. |
| Relevance evaluator | Findings supported by supplied evidence and explicit pending outcomes. |
| Repository | The persistence operations and confirmation semantics promised to its consumer. |
| Document generator | Generation from the selected state and accurate reporting of format and availability. |

Shared scenarios are placed with the relevant unit or integration checks.

Substitutes implement the contract scope they claim to support.
A memory-backed substitute can exercise service decisions, while durable
recovery requires the persistent implementation.

### 2.4 Application-level checks

Application-level checks follow the normal user entry points through Streamlit.

They examine how requests, attachments, clarifications, confirmations, and
saved outcomes are connected to the application services.

The user interface is refined separately. These checks follow the documented
user goals and observable outcomes as the interface evolves.

## 3. Test organization and execution

Pytest is the selected test framework.

Tests reside under `tests/unit/` and `tests/integration/`, following the
responsibilities defined in the source-code organization.

A first project increment can contain the following files.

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

Shared preparation is introduced in the nearest suitable `conftest.py`
when tests require it.

The development environment adds pytest through uv.

```bash
uv add --dev pytest
```

The project configures test discovery in `pyproject.toml`.

```toml
[tool.pytest.ini_options]
testpaths = ["tests"]
```

Run commands from the repository root.

```bash
uv run --locked python -m pytest tests/unit
```

```bash
uv run --locked python -m pytest tests/integration
```

```bash
uv run --locked python -m pytest
```

Provider credentials and machine-specific configuration remain local to the
installation.

## 4. Test data and controlled collaborators

Each check defines the initial state and the data needed to interpret its
outcome.

Unit tests use deterministic decisions and controlled collaborators.
Integration tests create isolated databases and workspace files appropriate
to their scenarios.

Useful verification material includes the following examples.

| Material | Purpose |
| --- | --- |
| Purpose descriptions with controlled evaluator decisions | Exercise creation, rejection, clarification, and interrupted evaluation. |
| Documents with informative and insufficient tables of contents | Exercise relevance-evidence selection and additional-context handling. |
| Documents with known passages and locations | Verify extraction, citation locations, and quoted text. |
| Partially accessible documents | Verify coverage and limitation reporting. |
| Saved reading results and an unfinished comparison | Verify cross-conversation continuation. |
| A working document with distinct edit states | Verify capture and retrieval of requested versions. |
| Complete and incomplete project packages | Verify restoration, rejection, and preservation of destination projects. |

Verification documents must have known content and suitable usage rights.

## 5. Architectural checks

### 5.1 Responsibilities and dependency direction

Review the implemented dependencies against the accepted organization.

- Models express their concepts and applicable invariants.
- Services depend on application models and capability contracts.
- Contracts express consumer needs.
- Adapters translate technical representations and failures.
- The UI invokes application operations and presents their outcomes.
- Dependency composition constructs and connects concrete implementations.

Review cross-module collaboration for cycles, conflicting ownership, and
implicit consistency assumptions.

### 5.2 Extension and substitution

Exercise a service with a controlled implementation of its required contract.
Check that the service's academic decisions remain independent of the
implementation's technical details.

For language-model selection, verify that the factory constructs the requested
client using its configuration.

Changing a provider may change generated wording. Verification examines the
promised response structure and behavior, together with the academic task's
evaluation criteria.

### 5.3 Confirmation and recovery boundaries

For each operation, identify the effects that establish completion and the
evidence retained for recovery.

Interrupt execution at meaningful boundaries, such as the following points.

- After registering a request and before completing its evaluation.
- After writing a source file and before confirming its association.
- After saving an edit and before completing its requested version.
- After saving a result and before confirming associated progress.
- After restoration and before delivering import confirmation.

Retry with the same request identity and inspect the resulting records,
files, references, and reported outcome.

The interruption technique must match the property being examined.
An injected exception can exercise rollback handling. A restart scenario
requires closing and reopening the relevant resources or terminating and
restarting the process.

Concurrent execution is exercised where overlapping attempts or writes could
invalidate the operation's promised result.

## 6. Requirement-driven scenarios

The following scenarios guide incremental verification.

| ID | Requirements and use cases | Scenario | Expected observation |
| --- | --- | --- | --- |
| VS-01 | R1, UC-01 | Create a project with a verified academic purpose and no attachment. | One project becomes available and can be reopened. |
| VS-02 | R1, UC-01 | Submit an unclear purpose, then provide clarification. | The pending request continues with the additional context. |
| VS-03 | R1–R2, UC-01 | Submit an unrelated initial attachment. | The user can replace it or explicitly continue without it. |
| VS-04 | R2, UC-02 | Submit a document whose table of contents is insufficient. | Additional evidence is sought and missing context is requested when needed. |
| VS-05 | R1–R2, UC-01–UC-02 | Interrupt creation or incorporation and retry the same request. | Verified effects are recovered and the request completes without duplicating its successful result. |
| VS-06 | R3, UC-03 | Request reading when attaching a document. | The application confirms incorporation, offers reading, and awaits a subsequent instruction. |
| VS-07 | R3, UC-03 | Request new analysis of several documents. | The request is stopped before extraction and the one-document rule is explained. |
| VS-08 | R3–R4, UC-03–UC-04 | Stop after two completed chapters and reopen the project. | Continuation selects the first pending part and uses saved results. |
| VS-09 | R4, UC-04 | Resume an unfinished comparison from another conversation. | Inputs, saved progress, sources, and any recorded open question are recovered within the project. |
| VS-10 | R5, UC-05 | Investigate a gap and review a finding. | Search authorization and adoption approval precede their respective actions. |
| VS-11 | R5, UC-05 | Save a contribution and interrupt addition of its reference. | The contribution is preserved and the reference is reported as pending. |
| VS-12 | R6, UC-06–UC-08 | Request a conversational draft, create a document, and edit one section. | Each request reaches its intended destination and the scoped edit preserves the remaining content. |
| VS-13 | R6, UC-08–UC-09 | Fail version saving after edit 5, save edit 6, and retry the original request. | The saved version uses the capture after edit 5 and the working document retains edit 6. |
| VS-14 | R7, UC-10 | Deliver an older version after changing the current document's template. | The copy uses the selected version's content and presentation. |
| VS-15 | R7, UC-10 | Fail DOCX generation with DOC output available, then exercise an explicit PDF request. | The fallback is disclosed and PDF generation uses the requested state. |
| VS-16 | R8, UC-11–UC-12 | Export and import a saved project between compatible installations. | Sources, histories, results, versions, and activity progress are restored with valid references. |
| VS-17 | R8, UC-12 | Import where the same project already exists. | The copy has an independent identity, the next available copy name, and references within that copy. |
| VS-18 | R8, UC-12 | Interrupt import after restoration and retry. | The existing verified restoration is recovered or its remaining work is completed. |
| VS-19 | R8, UC-12 | Import an incomplete or incompatible package. | The issue is reported and existing destination projects remain available. |

These scenarios provide traceable verification targets.
The functional specification and use-case extensions supply the full behavior
to examine for each increment.

## 7. Model-assisted behavior

Model integration requires both software checks and academic-task evaluation.

Software checks examine request preparation, response structure, allowed
outcomes, location references, and error handling.

Academic-task evaluation examines whether the result is supported by the
material and addresses the user's purpose.

| Concern | Evaluation |
| --- | --- |
| Purpose classification | Use agreed examples with expected scope decisions and examine ambiguous cases. |
| Relevance | Review the evidence actually consulted and the explanation connecting it to the project purpose. |
| Reading explanation | Examine factual support, requested scope, available locations, and reported limitations. |
| Quoted text | Verify that the excerpt occurs in the cited material. |
| Interpretation | Review whether the cited passage supports the explanation or proposed application. |
| Research findings | Review source contribution, uncertainty, and the relationship to the agreed question. |

A verified quotation establishes textual correspondence.
Support for the interpretation requires its own assessment.

Provider-backed checks record the provider, reported model, relevant
configuration, supplied material, and observed outcome.

## 8. Verification during each increment

Each increment follows a bounded verification cycle.

1. Identify the requirement, use case, and operation contract.
2. Select model rules, service decisions, and integration guarantees to check.
3. Prepare controlled collaborators and representative data.
4. Implement the application change and its relevant tests.
5. Execute the applicable automated checks.
6. Exercise the available user entry point.
7. Review results, limitations, and unresolved behavior.
8. Update traceability with the executed evidence.

The manual refactor presents code and checks for the developer to apply
and execute.

Test-first development can be used when it helps clarify a contract.
The ordering of test creation is selected for the increment being implemented.

## 9. Evidence and reporting

Each executed verification record identifies the following information.

| Field | Content |
| --- | --- |
| Reference | Requirement, use case, contract, and scenario examined. |
| Revision | Repository revision and relevant local changes. |
| Setup | Python environment, dependencies, workspace, provider, and other relevant configuration. |
| Procedure | Command or user actions actually executed. |
| Expected result | The agreed observation for the scenario. |
| Observed result | What the execution produced. |
| Evidence | Test result, inspected state, generated output, or other relevant artifact. |
| Limitations | Conditions and properties that remain unverified. |
| Follow-up | Required correction or additional examination. |

A planned scenario remains pending until execution evidence is recorded.
A passing unit test supports its defined scope.

The traceability matrix links executed evidence to the corresponding
requirements and design decisions.

## 10. Continuity

Initial verification focuses on R1, including model rules, service decisions,
SQLite persistence, and recovery of a creation request.

Subsequent increments extend coverage to source incorporation, resumable
reading, document versioning, research, and transfer.

The following areas require explicit integration or application-level evidence.

- Coordination between SQLite records and workspace files.
- Recovery after application restart.
- Consistent export and reconstruction of project relationships.
- DOC fallback and fidelity to supplied Word templates.
- Actual provider behavior under representative academic requests.
- UI interactions as their design is refined.
- Rendering of the documentation's Mermaid diagrams.

Revisit the affected tests and scenarios when a requirement, contract,
module boundary, provider, or persistence mechanism changes.

## 11. Tool references

Pytest provides test discovery, fixtures, and execution support.
Uv manages the project's development dependencies and locked environment.

- [Pytest integration practices](https://docs.pytest.org/en/stable/explanation/goodpractices.html)
- [Pytest fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html)
- [Uv development dependencies](https://docs.astral.sh/uv/concepts/projects/dependencies/#development-dependencies)