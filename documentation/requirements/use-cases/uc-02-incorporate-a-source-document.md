# UC-02. Incorporate a Source Document

## Scope and level

- **Scope** — Study and Research AI Assistant.
- **Level** — User goal.

## Actors and interests

- **Primary actor** — The user wants to add a relevant source to an existing project and understand the basis for the relevance decision.
- **Supporting service** — Internet search provides information about the submitted work when its table of contents is missing or insufficient to assess relevance.

## Trigger

The user submits a document in a project conversation.

## Preconditions

The conversation belongs to an existing project with a saved academic purpose.

## Guarantees

- **Minimum guarantee** — The assistant preserves existing saved work. If the evidence is insufficient, the assessment remains pending and can resume when the user provides additional context. If saving fails, the assistant reports what it has confirmed and what remains pending.
- **Success guarantee** — The user knows why the work is relevant and can access the saved file as a source document associated with the project.

## Main success scenario

1. The user attaches one PDF or Word document in a project conversation.
2. The assistant identifies the project to which the conversation belongs and
   retrieves its saved academic purpose.
3. The assistant examines the table of contents, determines how the work
   relates to the project purpose, and explains the evidence for its decision.
4. The assistant registers the incorporation request, saves the file, and records
   its association with the project.
5. The assistant verifies that the file is available and that its association
   with the project is recorded. It confirms that the user can access the document.
6. The assistant offers to begin working through the saved document. A separate
   user instruction starts UC-03, even if the user requested reading analysis
   when submitting the attachment.

## Extensions

| Step | Condition | Response and continuation |
| --- | --- | --- |
| 1a | The user attaches multiple files in the same submission. | The assistant explains the limit of one document per submission and asks the user to submit a single file. The assessment begins with that new submission. |
| 1b | The file uses a format other than PDF or Word. | The assistant states the supported formats and asks the user to submit a compatible file. |
| 3a | The table of contents is missing or insufficient. | The assistant searches online for information about the work and reassesses relevance. If the work is relevant, the assistant explains the evidence and continues at step 4. If the work is unrelated, follow 3c. If the evidence remains insufficient, follow 3b. |
| 3b | Relevance remains undetermined after the search or because the search could not be completed. | The assistant explains what information is missing and asks for specific context, such as which chapter or topic connects the work to the project. It keeps the assessment pending and returns to step 3 for the same document when the user provides the context. |
| 3c | The evidence shows that the work is unrelated to the project purpose. | The assistant explains the rejection and closes the request without incorporating the file. The user may submit another document in a new request. |
| 4a or 5a | Saving fails or the assistant cannot confirm incorporation. | The assistant reports what it has verified and what remains pending. On retry of the same request, it returns the existing result if the file and its association are already saved. If a valid file exists and the association is pending, it completes the association. It asks the user to attach the file again if needed. It confirms incorporation once both the file and its association are verified. |

## References and planned checks

PDF and Word follow the same relevance rules. This case uses the academic
purpose already saved for the project. [UC-01](uc-01-create-an-academic-project.md)
applies the same relevance rules to the optional attachment submitted during
project creation.

- [R2. Evaluate and incorporate relevant documents](../functional-specification.md#r2-evaluate-and-incorporate-relevant-documents) governs the relevance assessment and incorporation.
- [R3. Help the user understand a reading](../functional-specification.md#r3-help-the-user-understand-a-reading) governs the handoff to UC-03.
- [Create a project and incorporate a document](../../design/components-and-interfaces.md#3-create-a-project-and-incorporate-a-document) describes the relevance, incorporation, and retry contracts.
- [Consistency of records and files](../../design/architecture.md#5-consistency-of-records-and-files) describes verification before confirming availability and recovery after an interrupted save.

### Planned checks

| Requirement | Scenario | Expected observation |
| --- | --- | --- |
| R2 | Submit a relevant document with an informative table of contents. | The assistant explains how the work relates to the saved project purpose and confirms incorporation after verifying the file and its association. |
| R2 | Submit a document with a missing or insufficient table of contents. | The assistant searches for information about the work and explains how the findings support its decision when the evidence is sufficient. |
| R2 | Provide context after the assessment remains pending. | The assistant resumes the assessment of the same document using the additional context. |
| R2 | Submit a work unrelated to the project purpose. | The assistant explains the rejection and the file stays out of the project's incorporated documents. |
| R2 | Attach two files in one submission. | The assistant asks for a single file before starting the assessment. |
| R2, shared failure criterion | Interrupt saving after writing the file and before recording its association, then retry the same request. Also retry after the file and association are already saved. | The assistant completes the missing association once. When saving has already completed, it returns the existing result. |
| R3, handoff to UC-03 | Request reading analysis in the same message as the attachment. | After confirming incorporation, the assistant offers to begin the analysis and waits for a separate user instruction. |

The [requirements traceability matrix](../traceability.md) is the reference for
tracking verification evidence.
