# UC-03. Work Through a Reading

## Scope and level

- **Scope** — Study and Research AI Assistant.
- **Level** — User goal.

## Actors and interests

- **Primary actor** — The user wants to understand selected material, locate the passages that support the explanation, and develop their own interpretation.

## Trigger

After the document has been incorporated into the project, the user asks in
their own words to work through it or accepts the assistant's offer to begin.

## Preconditions

The interaction takes place in a conversation within an existing project.

## Guarantees

- **Minimum guarantee** — The assistant preserves the results already saved. If reading is interrupted or part of the material is inaccessible, it reports what it examined, what it saved, and what remains pending.
- **Success guarantee** — The user receives an explanation of the requested material with references to the source document and the available passage locations. The assistant saves the result in the project with its source document, originating conversation, and the scope actually examined.

## Main success scenario

1. The user asks to work through an incorporated document. The request may
   cover the whole document, selected chapters, or a range of pages.
2. The assistant identifies the document in the project and determines the scope
   of the request.
3. The assistant organizes the reading by chapter and obtains the material
   within the requested scope, retaining the locations of the passages it
   examines. If a page range crosses chapters, it retains the locations in
   each chapter.
4. The assistant explains the material in response to the request. When the
   user proposes an interpretation or application, it identifies what the source
   supports and asks a concrete question to help the user substantiate their
   reasoning.
5. The assistant saves the chapter results as it completes them and associates
   them with the source document and the originating conversation. When the
   request covers several chapters, it integrates their results into the
   response and identifies what it examined and what remains to be verified.

## Extensions

| Step | Condition | Response and continuation |
| --- | --- | --- |
| Before step 1 | The user asks to work through the document in the same message in which they attach it. | UC-01 or UC-02 completes incorporation and offers to begin the reading. This case starts when the user gives a separate instruction to proceed. If the user gives a different instruction, the assistant follows it and the document remains available for a later reading request. |
| 2a | A single request asks for a new analysis of multiple documents. | The assistant stops before extracting reading material and explains that it can work through one document at a time. The user can choose a document and submit a new request. |
| 2b | The document or the requested scope is ambiguous. | The assistant asks for the specific information needed to identify the document or passage, then returns to step 2 with the user's clarification. |
| 2c | The document is still pending incorporation or saving. | The assistant reports the document's status. The user can start reading with a follow-up instruction after incorporation is confirmed. |
| 3a | The document has no identifiable chapters. | The assistant organizes the reading by section or page range and retains the available passage locations. |
| 4a | Only part of the requested material is accessible. | The assistant explains the available material, identifies the pages, sections, or chapters it examined, and states what remains to be verified. |
| 4b or 5a | Reading is interrupted before the requested scope is complete. | The assistant preserves the saved results. When the same request resumes, it starts with the first pending part and uses the earlier results to integrate the explanation. |

## References and planned checks

[UC-01](uc-01-create-an-academic-project.md) can incorporate an initial document
during project creation, and
[UC-02](uc-02-incorporate-a-source-document.md) incorporates documents submitted
in an existing project. In both cases, the assistant offers to begin reading
after confirming that the source document has been saved. UC-04 covers retrieval
of saved results from other conversations and comparisons that draw on saved
analyses of multiple documents.

- [R3. Help the user understand a reading](../functional-specification.md#r3-help-the-user-understand-a-reading) governs when reading starts, its scope, and how the assistant explains and locates the material.
- [R4. Save and resume project work](../functional-specification.md#r4-save-and-resume-project-work) supports retaining completed results and resuming a reading from saved progress.
- [Work through a reading and recover saved work](../../design/components-and-interfaces.md#4-work-through-a-reading-and-recover-saved-work) describes source and scope selection, progress by chapter, and recovery of saved results.

### Planned checks

| Requirement | Scenario | Expected observation |
| --- | --- | --- |
| R3 | Request reading analysis when attaching the file, then accept the offer in a later message. | Reading begins after incorporation is confirmed and the user gives the separate instruction. |
| R3 | Request a new analysis of two documents. | The assistant asks the user to choose one document before extracting material. |
| R3 | Request selected chapters or a page range that crosses chapters. | The explanation follows the requested scope and retains the locations of the passages examined. |
| R3 | Work through a document with no identifiable chapters or with partially accessible material. | The assistant uses sections or pages when chapters are unavailable. It identifies the material it examined and the parts that remain to be verified when access is partial. |
| R3, R4 | Interrupt an analysis after saving chapters 1 and 2, then reopen the project and resume the same request. | Reading resumes with chapter 3. The integrated explanation uses the two saved results. |
| R3 | Propose an interpretation or application of a passage. | The assistant identifies the passage, explains what the source supports, and asks a concrete question to help the user substantiate the interpretation. |

The [requirements traceability matrix](../traceability.md) is the reference for
tracking verification evidence.
