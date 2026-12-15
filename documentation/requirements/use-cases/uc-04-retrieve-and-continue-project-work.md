# UC-04. Retrieve and Continue Project Work

## Scope and level

- **Scope** — Study and Research AI Assistant.
- **Level** — User goal.

## Actors and interests

- **Primary actor** — The user wants to find the relevant saved work, identify where it came from, and continue an unfinished activity after reopening the application or from another conversation in the same project.

## Trigger

In a project conversation, the user asks to retrieve a saved result or continue
a previous activity.

## Preconditions

The active conversation belongs to an existing project.

## Guarantees

- **Minimum guarantee** — The assistant preserves saved results and each conversation's history. If it can retrieve only part of the requested work, it reports what it recovered and what remains pending.
- **Success guarantee** — The user receives the requested result with its provenance or resumes the activity from its saved point with the relevant results and any open question recorded there.

## Main success scenario

1. The user reopens a project and, from another conversation in that project,
   asks to continue an unfinished comparison.
2. The assistant identifies the active project and locates the comparison
   referred to in the request.
3. The assistant retrieves the comparison's saved point and the two saved reading
   analyses that support it. It identifies their source documents and originating
   conversations.
4. The assistant shows where the comparison stopped, what had already been
   established, and any open question recorded at that point.
5. The assistant continues the comparison from that point using the retrieved
   analyses. If it needs to verify a claim, it consults the relevant passage in
   the corresponding source.

## Extensions

| Step | Condition | Response and continuation |
| --- | --- | --- |
| 1a | The user asks only to retrieve a result, such as an earlier explanation of a passage. | The assistant retrieves the relevant result and presents it with its provenance. If the request concerns one reading, it selects the saved work for that reading and ends the case after delivering the result. |
| 2a | Several saved results or activities match a request such as “Let's continue where we left off.” | The assistant asks the user which one to continue. Once the user identifies it, return to step 2. |
| 2b | The assistant finds earlier results but cannot locate a saved point for the activity. | It presents the relevant results with their provenance and reports that it could not locate a saved point for the activity. |
| 3a | A reading analysis needed for the comparison is incomplete. | The assistant identifies the pending reading and offers to work through that document separately in UC-03. It keeps the existing comparison results available so the user can resume later. |
| 3b | A failure prevents the assistant from retrieving part of the saved work. | The assistant reports what it recovered and what remains pending. On retry, it attempts to retrieve the remaining material. |
| 5a | The user is resuming an interrupted reading. | The assistant recovers the original scope and the saved results. UC-03 resumes from the first pending part and uses the saved results when integrating the explanation. |

## References and planned checks

[UC-03](uc-03-work-through-a-reading.md) saves reading results with their
source document, originating conversation, and the scope examined. This case
retrieves the relevant saved results in the active project. When the user
resumes an interrupted reading, UC-03 continues from the first pending part.

- [R4. Save and resume project work](../functional-specification.md#r4-save-and-resume-project-work) governs retrieval from other conversations in the same project, selection of relevant saved work, and resumption from a saved point.
- [Work through a reading and recover saved work](../../design/components-and-interfaces.md#4-work-through-a-reading-and-recover-saved-work) describes retrieval with provenance, clarification of ambiguous requests, and comparisons that draw on saved reading analyses.
- [Project work, conversations, and workflow state](../../design/architecture.md#2-project-work-conversations-and-workflow-state) describes how the project preserves saved work, the point at which the user can continue, and the history of each conversation.

### Planned checks

| Requirement | Scenario | Expected observation |
| --- | --- | --- |
| R4 | Retrieve a saved analysis from another conversation in the same project. | The assistant presents the result with its provenance. Each conversation retains its own history. |
| R4 | Request a saved explanation of a passage when the project contains several readings. | The response focuses on the requested reading and identifies the source of the saved explanation. |
| R4 | Close the application with a comparison unfinished, then reopen the project and ask to continue it. | The assistant recovers the two saved reading analyses, resumes the comparison from its last saved point, and recovers the open question if one was recorded. |
| R4 | Ask to continue when several saved activities match the request. | The assistant asks the user which activity to resume before continuing. |
| R4, handoff to UC-03 | Resume a comparison that requires a reading analysis that is still incomplete. | The assistant identifies the pending reading and offers to work through that document separately in UC-03. |
| R4, continuation in UC-03 | Resume an interrupted reading after the results for chapters 1 and 2 were saved. | UC-03 resumes with chapter 3 and uses the earlier results to integrate the explanation. |

The [requirements traceability matrix](../traceability.md) is the reference for
tracking verification evidence.
