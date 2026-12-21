# Study and Research AI Assistant

## Verification strategy

This document defines the verification approach for implementing requirements
R1–R10 and architecture version 1.0.

It follows the [architecture](architecture.md),
[components and interfaces](components-and-interfaces.md),
[source-code organization](source-code-organization.md), and
[user interface](user-interface.md).

The [functional specification](../requirements/functional-specification.md)
defines acceptance criteria.
The [use-case catalog](../requirements/use-cases-guide.md) describes UC-01–UC-14.
The [traceability matrix](../requirements/traceability.md) connects requirements,
design, scenarios, and executed evidence.

The strategy distinguishes planned checks, observed outcomes, and the
limitations of the evidence obtained.

## 1. Verification objectives

Verification examines whether the implementation preserves the documented
behavior and the contracts of its components.

The principal concerns are the following.

- Academic-purpose verification and source admission.
- User instructions and approvals before the corresponding actions.
- Reading coverage, references, results, and resumable progress.
- Retrieval within the correct project and conversation context.
- Scoped editing, retained version captures, and selected-state delivery.
- Consistency between records, files, and reported outcomes.
- Recovery after interruption or lost confirmation.
- Independent imported copies with valid references.
- Contextual document navigation and management.
- General provider selection and diagnostic presentation.
- Substitution through application contracts and controlled dependencies.

Each conclusion is limited to the conditions and scope actually examined.

## 2. Verification levels and scope

### 2.1 Unit tests

Unit tests exercise model invariants, configuration rules, application
decisions, and isolated component behavior with controlled inputs and
collaborators.

Purpose-adapter checks with a stub client belong at this level. Integration
checks examine concrete combinations and their promised guarantees.

| Example | Observation |
| --- | --- |
| Purpose evaluation requires clarification. | Creation remains pending and identifies the missing context. |
| A source is pending incorporation. | Reading awaits incorporation and the subsequent instruction. |
| Two reading steps are complete. | Continuation selects the first pending part. |
| A version request has a retained snapshot. | Retry uses that capture. |
| Research adoption awaits approval. | Application changes remain pending. |
| Document context changes. | Selection and actions follow the correct project. |
| Deletion is cancelled. | The removal operation is not executed. |
| A diagnostic completes for an earlier provider selection. | The result retains its tested provider identity. |

Controlled repositories, evaluators, and clients provide predictable behavior.

Tests of presentation-state decisions can use isolated state transitions
where the implementation exposes them independently of Streamlit rendering.

### 2.2 Integration tests

Integration tests exercise concrete collaborators and the guarantees required
from their combination.

| Area | Verification scope |
| --- | --- |
| SQLite | Schema application, constraints, conversion, transactions, and reopening. |
| Filesystem | File availability, associations, interrupted effects, and cleanup. |
| Model adapters | Input preparation, output validation, conversion, and errors. |
| Readers | Extracted material, locations, and limitations. |
| Search | Query translation, consulted sources, interruption, and unavailability. |
| Generation | Selected state, presentation, format, fallback, and availability. |
| Transfer | Consistent capture, restoration, independent identity, and references. |
| Document management | Target resolution, stored-source delivery, and deletion effects under the agreed policy. |
| Provider diagnostics | Selected configuration, client construction, response information, and error translation. |

Recovery checks use temporary on-disk databases and files when reopening
or process restart is part of the scenario.

Controlled transport responses can exercise provider adapters.
Checks with the configured service provide separate evidence about actual
provider execution.

### 2.3 Shared contract scenarios

Shared scenarios examine behavior required from interchangeable implementations.

| Contract | Behavior to examine |
| --- | --- |
| Model client | Shared messages, usable response conditions, metadata, and errors. |
| Purpose evaluator | Academic, rejected, clarification, and interrupted outcomes. |
| Relevance evaluator | Evidence-supported findings and explicit pending outcomes. |
| Repository | Persistence operations and promised confirmation semantics. |
| Generator | Output from the selected content, presentation, and format. |
| Document access | Correct project and target resolution with reported availability. |

Shared scenarios are located with the relevant unit or integration checks.

A substitute supports the guarantees it implements.
Durable recovery requires the persistent implementation.

### 2.4 Application-level checks

Application-level checks follow the normal Streamlit entry points.

They examine project selection, conversation, attachments, decisions,
document navigation, action menus, and provider controls.

The checks establish whether visible outcomes correspond to the application
state and operation results.

They include empty states, unavailable content, partial outcomes, and return
navigation.

## 3. Test organization and execution

Pytest is the selected test framework.

Tests reside under `tests/unit/` and `tests/integration/`. Within each level,
component tests mirror the component path relative to `sr_assistant/` and
use the `test_` filename prefix.

The [test-organization convention](source-code-organization.md#10-test-organization)
defines component mappings and placement of scenarios spanning several
components.

Examples include the following current and planned checks.

| Verification scope | Test location |
| --- | --- |
| Project model invariants. | `tests/unit/modules/projects/test_project.py` |
| Purpose-assessment model invariants. | `tests/unit/modules/projects/test_purpose_evaluation.py` |
| Purpose adapter with a stub client. | `tests/unit/modules/projects/adapters/llm/test_purpose_evaluator.py` |
| Ollama configuration with controlled inputs. | `tests/unit/providers/llm/ollama/test_settings.py` |
| Planned SQLite repository integration. | `tests/integration/modules/projects/adapters/sqlite/test_repository.py` |

The verification level follows the boundaries and guarantees exercised.
An adapter's directory does not determine the test level by itself.

Test files and directories are introduced when their checks are implemented.
UI and provider checks follow the same convention.

Pytest uses `importlib` mode so that different directories can contain
modules with the same filename, such as `test_settings.py`.
Test directories do not require `__init__.py` files for collection.

Tests import production components through `sr_assistant`.
Shared fixtures belong in the nearest suitable `conftest.py`.
Test modules do not import one another.

Pytest is included in the development dependency group. Prepare an existing
checkout from the repository root.

```bash
uv sync --locked
```

Configure discovery and imports in `pyproject.toml`.

```toml
[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = ["--import-mode=importlib"]
```

Run unit tests from the repository root.

```bash
uv run --locked python -m pytest tests/unit
```

When integration tests are implemented, run them separately with:

```bash
uv run --locked python -m pytest tests/integration
```

Run all implemented tests with:

```bash
uv run --locked python -m pytest
```

Provider credentials and machine-specific configuration remain local.

### 3.1 Continuous integration

GitHub Actions automates verification through a coordinating workflow
and reusable verification workflows.

#### Activation

Only `.github/workflows/ci.yaml` declares external activation events.

| Event | Scope | Purpose |
| --- | --- | --- |
| Pull request opened, synchronized, or reopened | Target branch `main` | Check proposed changes before integration. |
| Push | Branch `main` | Check the resulting branch state after an update. |
| Manual dispatch | Selected branch, subject to the default-branch requirement | Request an additional check. |

Development branches obtain automated checks through pull requests
targeting `main`.

#### Workflow responsibilities

| Workflow | Scope |
| --- | --- |
| `environment.yaml` | Python installation, locked dependency synchronization, runtime reporting, and unit tests. |
| `documentation.yaml` | Markdown formatting and internal links. |
| `trivy.yaml` | Secrets and dependency vulnerabilities. |
| `semgrep.yaml` | Blocking and audit Python rules. |

Reusable workflows declare `workflow_call`.
Local calls select workflows from the same commit as the coordinator.

Jobs are independent and may run concurrently.
Each job prepares its own execution environment.

Workflow references must match the committed filenames exactly.

#### Environment and documentation

The environment check uses uv 0.13.9 and `uv sync --locked`.

Documentation checks examine `README.md` and Markdown files under
`documentation/`.

Markdownlint-cli2 0.24.2 uses `.markdownlint.jsonc`.
MD013 is disabled to allow long lines. MD024 permits repeated headings
under different parent sections.

Other default rules remain active, including the requirement for a final
newline character.

Lychee 0.24.2 uses `.lychee.toml`.
It checks local file targets and heading anchors without requesting
external websites. Links inside code examples are excluded.

Paths written as inline code are documentation statements rather than
Markdown links. Their existence and semantic correctness require
separate review.

Tool installation requires network access.

Passing these checks establishes their observed scope.
Application correctness, semantic consistency, and Mermaid rendering
require separate verification.

The environment workflow executes the implemented unit tests with:

```bash
uv run --locked python -m pytest tests/unit -q
```

This command uses the discovery and import settings in `pyproject.toml`.
Integration-test automation is introduced with its implemented checks and
execution scope. Workflow configuration and a confirmed successful Actions
run provide separate evidence.

### 3.2 Security checks and local hooks

Security automation resides in `.github/security/`, outside the
`sr_assistant` application package.

The application does not import the automation scripts or require scanners
during normal execution.

#### Shared configuration and tool-specific files

The following files remain directly under `.github/security/`:

- `tools.toml`: tool versions, Semgrep rule-source revision, and dependency
  blocking severities.
- `exceptions.json`: exact, reviewed, time-limited exceptions.
- `security.py`: indexed snapshots, scanner coordination, and result
  policies.

Semgrep-specific files reside under `.github/security/semgrep/`:

- `rules.toml`: selected sources grouped by blocking and audit profiles.
- `fetch_semgrep_rules.py`: source retrieval and preparation.
- `rules/`: committed rule files and their upstream license.

Trivy-specific files reside under `.github/security/trivy/`:

- `install_trivy.sh`: installation of the selected native release.
- `trivy.yaml`: general scanner output settings.
- `trivy-secret.yaml`: secret-scanning path policy.

The downloader and coordinator read the same Semgrep rule manifest.
The coordinator does not import the downloader.

CI uses committed rule files rather than a changing registry ruleset.
Rule retrieval is a preparation or maintenance operation.

#### Indexed inputs

`security.py` prepares temporary snapshots of regular files from Git-index
blobs.

Local hooks select files supplied by pre-commit.
CI selects all applicable indexed files.

When files under `.github/security/` change, local Semgrep checks examine
all indexed Python files.

Unstaged content, untracked files, symlinks, submodules, and historical
commits are outside the snapshot scope.

#### Selected rules

| Semgrep rule | Initial policy |
| --- | --- |
| eval-detected | Block |
| exec-detected | Block |
| subprocess-shell-true | Block |
| avoid-pyyaml-load | Block |
| formatted-sql-query | Audit |
| dangerous-system-call-audit | Audit |
| avoid-pickle | Audit |

The local `rules/audit/pickle.yaml` retains only `avoid-pickle` from
the upstream file.

The downloader omits `avoid-cPickle`, `avoid-dill`, and `avoid-shelve`,
which are outside the initial selected scope.

The remaining selected rule files are copied unchanged from the pinned
revision. The upstream license is retained as `rules/LICENSE.txt`
under the Semgrep directory.

The downloader refuses to overwrite existing files with different
contents. A rule-source update requires explicit review and replacement
of the affected files.

These policies apply to the selected patterns.
A match does not independently prove exploitability.
The selected rules do not cover every unsafe use of the relevant APIs.

Blocking behavior follows the selected profile rather than the rule's
severity label alone.

#### Blocking policy

| Result | Local commit | CI |
| --- | --- | --- |
| Unresolved secret finding | Block | Fail |
| Unexcepted blocking Semgrep finding | Block | Fail |
| Semgrep audit finding | Report | Report |
| HIGH or CRITICAL dependency vulnerability | Manual check available | Fail |
| Other dependency severity | Manual check available | Report |
| Scanner failure or incomplete required analysis | Block | Fail |

Trivy dependency checks include development dependencies and
vulnerabilities without an available fix.

The coordinator rejects Semgrep-reported errors and missing expected
nonempty Python-file coverage.

Dependency checks require Trivy to report uv.lock package coverage.

These checks do not establish exhaustive vulnerability or secret detection.

A hook with no applicable files may be skipped.
This differs from a required scan that fails or cannot examine its
expected inputs.

#### Exceptions

`exceptions.json` starts empty.

An exception matches the exact reported profile, identifier, path, line,
package, version, and severity.

It also records a reason, reviewer, and UTC expiration date.
Expired exceptions fail validation.

Existing findings are not automatically accepted.
They require correction or an explicit, reviewed exception.

Real exposed credentials require removal and revocation or rotation.
Confirmed risks from audit findings require a documented resolution even
when the automated job remains successful.

#### Evidence and acceptance

Verify the following before declaring the increment complete:

- Coordinator calls resolve to the committed reusable workflow files.
- Tool-specific paths resolve after repository reorganization.
- Rule preparation reproduces the selected committed rule files.
- Recognized synthetic secret findings block commits and fail CI.
- Indexed Markdown and example files are included in secret checking.
- Partially staged files are examined using their indexed contents.
- Untracked local configuration is not copied into snapshots.
- Blocking Semgrep findings fail the check.
- Audit findings are visible without automatically failing the check.
- Scanner failures and incomplete analysis fail the check.
- Missing rule files and expired exceptions fail validation.
- HIGH and CRITICAL dependency findings fail regardless of fix availability.
- CI detects blocking findings independently of local hook installation.

Record the implementation revision, tested revision, event, indexed scope,
tool versions, rule-source revision, Trivy database information, commands,
execution duration, observed results, limitations, and follow-up.

For pull-request runs, distinguish the provisional merge revision examined
from the source revision.

Dependency findings depend on the vulnerability information available at
scan time. New findings can appear without a code change.

#### Merge enforcement

Executing checks and requiring them before integration are separate
decisions.

Repository rules must require the intended checks for `main`.
Verify their effective names and behavior using a real pull request.

Post-integration checks examine the resulting branch state.
They cannot prevent an integration that already occurred.

## 4. Test data and controlled collaborators

Each check specifies its initial state, inputs, and relevant collaborators.

| Material | Purpose |
| --- | --- |
| Purpose descriptions with controlled decisions | Creation, rejection, clarification, and interruption. |
| Sources with informative or insufficient contents | Relevance assessment and additional-evidence handling. |
| Known passages and locations | Extraction and textual citation checks. |
| Partially accessible documents | Coverage and limitation reporting. |
| Saved analyses and an unfinished comparison | Cross-conversation continuation. |
| Distinct working-document states | Capture, version retrieval, and selected-state generation. |
| Complete and incomplete packages | Restoration and preservation of destination projects. |
| Several projects with different document lists | Context isolation and selection changes. |
| Sources and working documents with related records | Deletion scope, integrity, and recovery under the agreed policy. |
| Controlled diagnostic responses | Metadata, missing usage information, errors, and provider-result association. |

Verification documents have known content and suitable usage rights.

Deletion data sets are prepared after the applicable relationship policies
are defined.

## 5. Architectural checks

### 5.1 Responsibilities and dependency direction

Review the implemented dependencies against the accepted organization.

- Models express concepts and invariants.
- Services use application models and capability contracts.
- Contracts express consumer needs.
- Adapters translate technical representations.
- The UI invokes application operations.
- Dependency composition constructs and connects collaborators.

Review module collaborations for cycles, conflicting ownership, and implicit
consistency assumptions.

### 5.2 Extension and substitution

Exercise services with controlled implementations of their required contracts.

Verify that provider construction uses the selected configuration and that
academic services preserve their contract-based interactions.

Different providers can produce different wording.
Examine the promised structure and behavior together with academic-task quality.

### 5.3 Confirmation and recovery boundaries

Identify the effects establishing completion and the evidence retained
for recovery.

Useful interruption points include the following.

- After request registration and before evaluation completes.
- After writing a source file and before confirming its association.
- After saving a result and before confirming activity progress.
- After saving an edit and before completing its version.
- After restoration and before import confirmation.
- Between deletion effects identified by the applicable policy.

Retry with the same request identity and inspect records, files, references,
and reported outcomes.

The interruption technique matches the property examined.
An injected exception exercises its handling path.
A restart scenario reopens resources or restarts the process.

Exercise overlapping attempts where concurrency could invalidate the
operation's promised result.

### 5.4 Presentation context and provider identity

Verify that visible controls and displayed data follow the selected context.

Document operations resolve the project and document associated with the
action, including confirmation after a context change.

Conversation drafts remain associated with their project and conversation.

A diagnostic retains the provider selected when it began.
Its completion remains distinguishable from the current provider selection.

## 6. Requirement-driven scenarios

The following scenarios guide incremental verification.

### R1–R8

| ID | Requirements and use cases | Scenario | Expected observation |
| --- | --- | --- | --- |
| VS-01 | R1, UC-01 | Create with a verified purpose and no attachment. | One project becomes available and can be reopened. |
| VS-02 | R1, UC-01 | Clarify an unclear purpose. | The pending request continues with the additional context. |
| VS-03 | R1–R2, UC-01 | Submit an unrelated initial attachment. | Replacement or explicit creation without it is available. |
| VS-04 | R2, UC-02 | Submit insufficient relevance evidence. | Additional evidence is sought and missing context requested. |
| VS-05 | R1–R2, UC-01–UC-02 | Interrupt creation or incorporation and retry. | Verified effects are recovered with one successful result for the request. |
| VS-06 | R3, UC-03 | Request reading with an attachment. | Incorporation completes and reading awaits a subsequent instruction. |
| VS-07 | R3, UC-03 | Request new analysis of several documents. | The request is stopped before extraction. |
| VS-08 | R3–R4, UC-03–UC-04 | Reopen after two completed chapters. | Continuation selects the first pending part and uses saved results. |
| VS-09 | R4, UC-04 | Resume a comparison from another conversation. | Inputs, progress, provenance, and any recorded open question are recovered. |
| VS-10 | R5, UC-05 | Investigate and review a finding. | Search and adoption decisions precede their respective actions. |
| VS-11 | R5, UC-05 | Interrupt reference addition after saving a contribution. | The contribution is preserved and the reference remains pending. |
| VS-12 | R6, UC-06–UC-08 | Draft, create, and edit one section. | Each request reaches its intended destination and preserves unaffected content. |
| VS-13 | R6, UC-08–UC-09 | Fail version saving after edit 5, save edit 6, and retry. | The version uses edit 5's capture and the current document retains edit 6. |
| VS-14 | R7, UC-10 | Deliver an older version after a template change. | The copy uses the selected content and presentation. |
| VS-15 | R7, UC-10 | Exercise DOC fallback and an explicit PDF request. | Actual formats are identified and generated from the selected state. |
| VS-16 | R8, UC-11–UC-12 | Transfer between compatible installations. | Files, histories, results, versions, and progress retain valid relationships. |
| VS-17 | R8, UC-12 | Import a project already present. | An independent copy receives its own identity and available copy name. |
| VS-18 | R8, UC-12 | Interrupt after restoration and retry. | The verified restoration is recovered or pending work completed. |
| VS-19 | R8, UC-12 | Import an incomplete or incompatible package. | The issue is reported and existing projects remain available. |

### R9–R10

| ID | Requirements and use cases | Scenario | Expected observation |
| --- | --- | --- | --- |
| VS-20 | R9, UC-13 | Open the application and then select a project. | Documents is initially hidden and becomes available after selection. |
| VS-21 | R9, UC-13 | Open populated and empty document groups. | Sources and working documents belong to the active project and empty states are identified. |
| VS-22 | R9, UC-13 | Change projects with document detail or actions open. | The previous selection is cleared and the active view displays the new project's contents. |
| VS-23 | R9, UC-13 | Switch between conversation and documents. | The selected conversation and its message draft retain their context. |
| VS-24 | R9, UC-13 | View a source or selected document version, including partial access. | The target, available content, limitations, and return action are presented. |
| VS-25 | R7, R9, UC-10, UC-13 | Download a source and a selected working-document state. | The stored source file or correctly generated copy is delivered. |
| VS-26 | R9, UC-13 | Cancel deletion. | The document remains available. |
| VS-27 | R9, UC-13 | Confirm deletion under the agreed policy. | Verified effects match the confirmation and the list and selection are updated. |
| VS-28 | R9, UC-13 | Interrupt deletion or its presentation refresh. | Verified effects and pending cleanup or refresh are distinguished. |
| VS-29 | R10, UC-14 | Select a provider before project selection and initiate model-assisted work. | Controls are available and the subsequent operation receives the selected capability. |
| VS-30 | R10, UC-14 | Complete a diagnostic with and without token counts. | Tested provider, reported model, response, latency, and available usage information are presented. |
| VS-31 | R10, UC-14 | Exercise configuration, connection, request, and response failures. | The corresponding outcome identifies the tested provider. |
| VS-32 | R10, UC-14 | Change provider after testing. | The new selection displays a pending test state. |
| VS-33 | R10, UC-14 | Change provider while a diagnostic is running. | The completed result identifies its original provider and remains distinct from the current selection. |

The functional specification and use-case extensions supply the complete
behavior to examine.

Deletion verification is completed against the agreed relationship and
recovery policies.

Running and recoverable academic requests require additional provider-change
checks once their continuation policy is defined.

## 7. Model-assisted behavior

Software checks and academic-task evaluation provide complementary evidence.

Software checks examine request preparation, output structure, allowed
outcomes, references, metadata, and errors.

Academic evaluation examines whether the result is supported by the material
and addresses the user's purpose.

| Concern | Evaluation |
| --- | --- |
| Purpose | Review expected decisions and ambiguous examples. |
| Relevance | Examine consulted evidence and its connection to the project purpose. |
| Explanation | Review support, requested scope, locations, and limitations. |
| Quotation | Check that the excerpt occurs in the cited material. |
| Interpretation | Assess whether the passage supports the proposed explanation or application. |
| Research | Review source contribution, uncertainty, and relevance to the agreed question. |

Textual correspondence and support for an interpretation receive separate
assessment.

Provider-backed checks record the provider, reported model, relevant settings,
input material, and observed result.

A successful diagnostic establishes its observed response and metadata.
Academic operations require their own task-specific evaluation.

## 8. Verification during each increment

1. Identify the requirement, use case, and operation contract.
2. Select model rules, service decisions, and integration guarantees.
3. Prepare representative data and controlled collaborators.
4. Implement the change and relevant tests.
5. Execute applicable automated checks.
6. Exercise the available user entry point.
7. Review outcomes and limitations.
8. Record evidence and update traceability.

Code and checks are presented for the developer to apply and execute manually.

Test-first development can be used when it helps clarify a contract.

## 9. Evidence and reporting

| Field | Content |
| --- | --- |
| Reference | Requirement, use case, contract, and scenario. |
| Revision | Repository revision and relevant local changes. |
| Setup | Environment, dependencies, workspace, provider, and relevant settings. |
| Procedure | Commands or user actions actually executed. |
| Expected result | Agreed observation. |
| Observed result | Actual outcome. |
| Evidence | Test result, inspected state, or generated artifact. |
| Limitations | Properties and conditions still unverified. |
| Follow-up | Correction or further examination needed. |

A planned scenario remains pending until execution is recorded.

Controlled substitutes support their tested scope.
Durability, file coordination, generation fidelity, and restart recovery
require corresponding integration evidence.

## 10. Continuity

Initial implementation checks focus on R1.
Subsequent increments extend verification to admission, resumable work,
documents, research, transfer, and the associated UI.

Further evidence includes the following areas.

- SQLite and filesystem coordination.
- Restart and concurrent-request behavior.
- Export consistency and reconstructed references.
- DOC fallback and template fidelity.
- Actual provider behavior on representative academic requests.
- General provider selection and diagnostic state.
- Document navigation, delivery, and deletion.
- Rendering of every Mermaid block listed in the diagram guide.

The following decisions condition additional checks.

- Effects of deletion on related work, captures, and versions.
- Provider changes during running and recoverable academic requests.
- Detailed conversation selection, preview, and transfer interactions.

Changes to requirements, contracts, module boundaries, or technologies trigger
review of the affected verification.

## 11. Tool references

- [Pytest integration practices](https://docs.pytest.org/en/stable/explanation/goodpractices.html)
- [Pytest fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html)
- [Uv development dependencies](https://docs.astral.sh/uv/concepts/projects/dependencies/#development-dependencies)
- [GitHub reusable workflows](https://docs.github.com/en/actions/how-tos/reuse-automations/reuse-workflows)
- [Pre-commit documentation](https://pre-commit.com/)
- [Semgrep CLI reference](https://docs.semgrep.dev/cli-reference)
- [Semgrep rule sources](https://github.com/semgrep/semgrep-rules)
- [Semgrep ignore behavior](https://docs.semgrep.dev/semgrepignore-v2-reference)
- [Trivy Python coverage](https://trivy.dev/docs/latest/guide/coverage/language/python/)
- [Trivy secret scanning](https://trivy.dev/docs/latest/scanner/secret/)
- [Trivy filtering](https://trivy.dev/docs/latest/configuration/filtering/)
- [Markdownlint rules](https://github.com/DavidAnson/markdownlint/blob/main/doc/Rules.md)
- [Lychee configuration](https://lychee.cli.rs/guides/config/)
