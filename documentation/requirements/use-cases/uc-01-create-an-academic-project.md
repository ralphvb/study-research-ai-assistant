# UC-01. Create an Academic Project

## Scope and level

- **Scope** — Study and Research AI Assistant.
- **Level** — User goal.

## Actors and interests

- **Primary actor** — The user wants a project with a verified academic purpose and decides whether to proceed without a submitted document.
- **Supporting service** — Internet search provides information about the submitted work when its table of contents is missing or insufficient to assess relevance.

## Trigger

The user requests a new project and provides its proposed purpose. The user may
submit one initial document with the request.

## Preconditions

The user can initiate project creation from the application.

## Guarantees

- **Minimum guarantee** — The assistant preserves existing saved work and reports what it has confirmed and what remains pending. A pending request can resume from its recorded progress.
- **Success guarantee** — The user can open the saved project with its verified academic purpose. An admitted initial document is available and its association with the project is recorded. A project can also be created without an initial document when the user submits none or explicitly chooses to continue without it.

## Main success scenario

1. The user requests a new project, describes its proposed purpose, and
   attaches one PDF or Word document.
2. The assistant verifies that the purpose is for academic study or research.
3. The assistant examines the table of contents, determines how the work
   relates to the verified purpose, and explains the evidence for its decision.
4. The assistant saves the project with its verified purpose and incorporates
   the initial document.
5. The assistant verifies the saved project, the availability of the file, and
   the recorded association between them. It confirms that the user can open the
   project and access the document.
6. The assistant offers to begin working through the saved document. A separate
   user instruction starts UC-03, even if the user requested reading analysis
   when submitting the attachment.

## Extensions

| Step | Condition | Response and continuation |
| --- | --- | --- |
| 2a | The purpose is outside academic study or research. | The assistant explains the decision and ends the attempt without creating a project. The user may submit a revised purpose. |
| 2b | The purpose requires clarification. | The assistant asks for the missing information and keeps creation pending. It returns to step 2 when the user clarifies the purpose. |
| 2c | A service failure prevents verification of the purpose. | The assistant reports that verification remains pending. A retry resumes at step 2. |
| 3a | The user submitted the purpose without a document. | At step 4, the assistant saves the project with the verified purpose. At step 5, it verifies the project record, confirms availability, and ends the case. |
| 3b | The table of contents is missing or insufficient. | The assistant searches online for information about the work and reassesses relevance at step 3. If the available evidence remains insufficient, follow 3c. |
| 3c | Relevance remains undetermined after the search or because the search could not be completed. | The assistant explains what information is missing and keeps the request open. If the user supplies context or a replacement document, return to step 3. If the user explicitly chooses to proceed without a document, follow the saving and confirmation steps in 3a. |
| 3d | The work is unrelated to the project purpose. | The assistant explains the rejection and keeps the file out of the project. If the user submits a replacement, return to step 3. If the user explicitly chooses to proceed without a document, follow the saving and confirmation steps in 3a. |
| 3e | The user submits multiple files or a format other than PDF or Word. | The assistant explains the applicable limit or supported formats. The user can submit one PDF or Word document for evaluation at step 3, or explicitly choose to proceed without a document as described in 3a. |
| 4a or 5a | Saving fails or the assistant cannot confirm the saved outcome. | The assistant reports which effects it has verified and what remains pending. On retry of the same request, it checks the existing records and files and completes the pending work without duplicating the project or the incorporation. It asks the user to attach the file again if necessary. It confirms availability at step 5 after verifying the intended outcome. |

## References and planned checks

PDF and Word follow the same relevance rules. UC-02 applies those rules to
documents submitted in a conversation within an existing project.

- [R1. Create an academic project](../functional-specification.md#r1-create-an-academic-project) governs purpose verification and project creation.
- [R2. Evaluate and incorporate relevant documents](../functional-specification.md#r2-evaluate-and-incorporate-relevant-documents) governs the evaluation and incorporation of the initial document.
- [R3. Help the user understand a reading](../functional-specification.md#r3-help-the-user-understand-a-reading) governs the handoff to UC-03.
- [Purpose and scope](../../product/purpose-and-scope.md#scope) defines the project's academic scope.
- [Logical information model](../../design/components-and-interfaces.md#2-logical-information-model) describes how a creation request can remain pending before the project exists.
- [Create a project and incorporate a document](../../design/components-and-interfaces.md#3-create-a-project-and-incorporate-a-document) describes the relevance, incorporation, and retry contracts.
- [Consistency of records and files](../../design/architecture.md#5-consistency-of-records-and-files) describes verification before confirming availability and recovery after an interrupted save.

### Planned checks

| Requirement | Scenario | Expected observation |
| --- | --- | --- |
| R1 | Submit an academic purpose without a document. | One project becomes available with the verified purpose and no initial document. |
| R1 | Submit a purpose outside academic study or research. | The assistant explains the decision and no project becomes available from the request. |
| R1, R2 | Submit a relevant document with an informative table of contents. Repeat with a document that requires online evidence. | In each case, the assistant explains the evidence for the decision and confirms availability after verifying the file and its association with the project. |
| R1, R2 | Submit a document whose relevance remains undetermined after searching. | The request remains open. The user can provide context, submit a replacement, or explicitly proceed without a document. |
| R1, R2 | Submit a document unrelated to the project's purpose. | The assistant explains the rejection. It evaluates a replacement if submitted or creates the project without an initial document if the user explicitly chooses that outcome. |
| R1, R2, shared failure criterion | Interrupt saving after writing the file and before recording its association. Retry the same request. Also interrupt and retry creation of a project with no initial document. | On retry, the assistant completes the pending save, confirms the verified outcome, and produces one project per request. In the attached-file scenario, the document is associated once. |
| R3, handoff to UC-03 | Request reading analysis when submitting the initial document. | After the document is saved, the assistant offers to begin the analysis and waits for a separate user instruction. |

The [requirements traceability matrix](../traceability.md) is the reference for
tracking verification evidence.
