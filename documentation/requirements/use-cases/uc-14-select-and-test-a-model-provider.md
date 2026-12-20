# UC-14. Select and Test a Model Provider

## Scope and level

- **Scope** — Study and Research AI Assistant.
- **Level** — User goal.

## Actors and interests

- **Primary actor** — The user wants to choose the language-model provider for
  subsequent assistant requests and inspect whether the selected configuration
  returns a usable diagnostic response.
- **Supporting service** — The selected local or remote model provider processes
  the diagnostic request.

## Trigger

The user selects a provider or activates the model test action in the sidebar
options area.

## Preconditions

- The application is open.
- The provider controls are accessible.

The interaction is available before project selection and during project work.

## Guarantees

- **Minimum guarantee** — Existing saved academic work is preserved. The
  interface identifies the selected provider and reports the observed test
  outcome, including configuration, connection, request, or response problems.
- **Success guarantee** — The selected provider is available to subsequent
  model-assisted requests. When testing succeeds, the user can inspect the
  diagnostic response, reported provider and model, latency, and available
  token counts.

A successful diagnostic establishes the observed result for that request and
configuration. Subsequent application operations report their own outcomes.

## Main success scenario

1. The user opens the provider controls in the sidebar options area.
2. The assistant displays the current selection and the available providers,
   initially OpenAI and Ollama.
3. The user selects a provider.
4. The assistant updates the general selection for subsequent model-assisted
   requests and presents a pending test state for that selection.
5. The user activates Probar modelo.
6. The application resolves the provider selected for this test, loads its
   local configuration, and constructs its client.
7. The interface presents the running state while the application sends the
   diagnostic request.
8. The provider returns a response.
9. The application validates and translates the response into the diagnostic
   result.
10. The interface presents the response, reported provider and model, latency,
    and token counts when available.
11. The user continues working with the selected provider.

## Extensions

| Step | Condition | Response and continuation |
| --- | --- | --- |
| 1a | No project is selected. | The provider controls remain available and the user can continue at step 2. |
| 3a | The user keeps the current provider and requests a test. | Continue at step 5 using that selection. |
| 4a | The user proceeds directly to an application operation. | The operation uses the selected provider and handles its configuration and execution outcomes through its own contract. |
| 6a | Provider configuration is missing or invalid. | The application returns a configuration problem. The interface identifies the provider and presents the reported issue. The user can correct local configuration and retry. |
| 7a | The local server or remote service cannot be reached, or the request times out. | The application reports the connection or timeout outcome for the tested provider. The user can retry or select another provider. |
| 8a | The provider rejects the request. | The application translates the failure into a meaningful request error and identifies the tested provider. |
| 9a | The response is empty, incomplete, or incompatible with the client contract. | The application reports a response problem and the interface presents the failed test outcome. |
| 10a | Token counts are unavailable. | The interface presents the response and other returned diagnostic information. |
| 10b | The diagnostic result includes provider or model information that differs from the configured label. | The interface identifies the reported provider and model returned by the test. |
| 11a | The user selects another provider. | The assistant updates the general selection and presents the pending test state for the new selection. |
| 11b | The user repeats the test. | A new diagnostic request is executed for the current selection and its result is identified accordingly. |

### Provider changes during a diagnostic test

The diagnostic attempt retains the identity of the provider selected when
that test began.

If the selection changes before the test finishes, the completed result
identifies its original provider. The new selection retains its corresponding
test state.

Presentation of a completed diagnostic must preserve the distinction between
the provider tested and the provider currently selected.

### Provider changes during academic work

The selection applies to subsequent model-assisted requests.

The treatment of an already running or recoverable academic request is defined
by its operation contract. That contract identifies the provider associated
with the attempt and how continuation uses saved progress.

## General provider scope

The selected provider supplies language-model capabilities required by
subsequent operations, including the following.

- Academic-purpose evaluation.
- Source-relevance evaluation.
- Reading explanation and reasoning support.
- Research-findings analysis.
- Drafting and proposed document edits.

Each operation applies its own prerequisites, input preparation, validation,
and user decisions.

Source extraction, saved-work retrieval, and other local operations use their
corresponding technical capabilities.

## Diagnostic presentation

The controls and results appear in the provider section of the sidebar
options area.

| State | Presentation |
| --- | --- |
| Pending | The current selection is awaiting a test. |
| Running | A diagnostic attempt is in progress for an identified provider. |
| Successful | A usable response and its diagnostic details are available. |
| Failed | The reported configuration, connection, request, or response problem is available. |

A compact status can remain visible while an expandable area presents the
response and metrics.

The result identifies the provider actually tested. Selecting another provider
returns the displayed test state to pending for that selection.

## Application responsibilities

| Participant | Responsibility |
| --- | --- |
| Provider UI component | Receive the selection and test action and present the associated outcome. |
| Presentation state | Associate the current selection and displayed diagnostic state with the correct provider. |
| Diagnostic operation | Capture the tested provider, prepare the diagnostic request, invoke the client, and return the observed result. |
| Client factory | Construct the selected client with its provider-specific configuration. |
| Model client | Communicate with the provider and translate responses and errors into the common client contract. |
| Dependency composition | Supply the interface with the operations required for provider selection and diagnostics. |

The UI component is located at `ui/sidebar/options/provider.py`.

Client construction and communication are implemented through
`providers/llm/factory.py` and the corresponding provider package.

Provider credentials and machine-specific settings are supplied by the local
installation.

## References and planned checks

- [R10. Select and test the general model provider](../functional-specification.md#r10-select-and-test-the-general-model-provider)
  defines selection scope and diagnostic behavior.
- [Provider-change behavior](../functional-specification.md#provider-change-behavior-to-complete)
  identifies the running and recoverable request decision.
- [User interface](../../design/user-interface.md)
  describes sidebar controls, test states, and presentation context.
- [Source-code organization](../../design/source-code-organization.md)
  defines the factory, common client, and provider-specific packages.
- [Architecture](../../design/architecture.md)
  defines dependency composition and application control.
- [Verification strategy](../../design/verification-strategy.md)
  distinguishes controlled adapter checks from provider-backed execution.

### Planned checks

| Requirement | Scenario | Expected observation |
| --- | --- | --- |
| R10 | Open provider controls before selecting a project. | Selection and testing are available. |
| R10 | Select OpenAI, then initiate an academic operation. | The operation receives the selected provider capability. |
| R10 | Select Ollama and execute the diagnostic. | The local provider is contacted and its result is identified. |
| R10 | Complete a successful test. | Response, reported provider and model, latency, and available token counts are shown. |
| R10 | Return a valid result without token counts. | Available diagnostic information is presented correctly. |
| R10 | Use missing or invalid configuration. | The provider-specific configuration problem is reported. |
| R10 | Make the provider unavailable or cause a timeout. | The connection outcome is reported and the user can retry or select another provider. |
| R10 | Return an empty or incomplete response. | The diagnostic is reported as a response failure. |
| R10 | Change provider after a successful test. | The new selection displays a pending test state. |
| R10 | Change provider while a diagnostic is running. | The completed result identifies its original provider and remains distinct from the current selection. |
| R10 | Repeat a test. | The new attempt uses the current selection and presents its own outcome. |

The [traceability matrix](../traceability.md) records links to implemented
checks and execution evidence.

## Pending operation decision

The provider-change policy for running and recoverable academic requests
requires completion in the affected contracts.

Its verification must examine retained progress, the identity of the original
attempt, and the provider used for continuation.
