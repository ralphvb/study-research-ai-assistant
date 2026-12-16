# UC-05. Investigate an Open Question

## Scope and level

- **Scope** — Study and Research AI Assistant.
- **Level** — User goal.

## Actors and interests

- **Primary actor** — The user wants to clarify an issue that arose during their academic work and decide which findings to incorporate.
- **Supporting service** — External search provides sources for investigating the question agreed with the user.

## Trigger

The assistant identifies a gap or inconsistency in the material the user is
studying or developing.

## Preconditions

The user is working in a conversation within an academic project.

## Guarantees

- **Minimum guarantee** — The assistant preserves saved work and keeps findings it has already presented available in the conversation. If an operation is incomplete, it reports what was completed and what remains pending.
- **Success guarantee** — The user receives the sources consulted, the contribution of each source, and the questions that remain open. If the user approves adoption, the assistant applies the contribution to the specified work and adds its reference to the bibliography.

## Main success scenario

1. The assistant identifies the gap or inconsistency and points to the passages
   or claims that gave rise to the question.
2. The assistant agrees with the user on what to investigate and asks for
   authorization to search external sources.
3. The user authorizes the search for the agreed question.
4. The assistant searches and presents the sources it consulted, what each source
   contributes, and which questions remain open.
5. When a finding can resolve or clarify the issue, the assistant explains how
   it could affect the work, presents the bibliographic reference, and asks
   whether the user wants to incorporate the contribution and add the reference.
6. The user approves both the contribution and its bibliographic reference.
   If the destination needs clarification, the user identifies the work that
   should receive the contribution.
7. The assistant incorporates the contribution into the specified work, adds
   the reference to the bibliography, and confirms both outcomes.

## Extensions

| Step | Condition | Response and continuation |
| --- | --- | --- |
| 2a | The user revises the question or the scope of the investigation. | The assistant updates the proposed scope and returns to step 2 to agree on the revised question and ask for authorization. |
| 3a | The user declines or postpones the search. | The assistant retains the open question in the conversation. If the user returns to it later, resume at step 2. |
| 4a | The search is interrupted or the service is unavailable. | The assistant reports what it managed to consult and what remains to be investigated. Existing saved work stays available. |
| 5a | The sources provide context, but the evidence is insufficient to propose a contribution. | The assistant explains what it could establish and what remains open. The findings stay available in the conversation for later review. |
| 6a | The user chooses to continue without incorporating the contribution. | The findings and their references stay available in the conversation for later consultation. |
| 6b | The user approves the contribution and the intended destination is ambiguous. | The assistant asks the user to identify the work that should receive the contribution. Once the user clarifies it, continue at step 7. |
| 7a | Incorporation is interrupted or completes only in part. | The assistant preserves saved work and reports the status of the contribution and the bibliographic reference separately. |

## References and planned checks

[UC-02](uc-02-incorporate-a-source-document.md) uses external search under R2
to gather evidence about a submitted work's relevance. This case uses search
under R5 to investigate a question that arises while developing the user's
work. The authorization to search and the approval to adopt a contribution
occur at separate steps.

- [R5. Investigate an open question using external sources](../functional-specification.md#r5-investigate-an-open-question-using-external-sources) governs authorization to search, reporting findings, and the decision to incorporate a contribution and its reference.
- [Investigate a gap or inconsistency](../../design/components-and-interfaces.md#5-investigate-a-gap-or-inconsistency) describes presenting the question, conducting authorized research, and applying an approved contribution.
- [Application control and model judgment](../../design/architecture.md#3-application-control-and-model-judgment) describes the application's responsibility for obtaining the user's two decisions.
- [Shared failure criterion](../functional-specification.md#shared-failure-criterion) governs reporting and preservation of work after a partial failure.

### Planned checks

| Requirement | Scenario | Expected observation |
| --- | --- | --- |
| R5 | The assistant identifies two passages that make incompatible claims, and the user postpones the search. | The assistant identifies the passages, presents the question, and waits for the user's authorization before consulting external sources. |
| R5 | The user authorizes a search and the sources clarify only part of the question. | The assistant identifies the consulted sources, explains their contributions, and reports what remains open. |
| R5 | The search yields a useful finding and the user chooses to keep it in the conversation. | The finding and its reference remain available in the conversation. Applying the contribution and adding the reference to the bibliography remain subject to the user's separate approval. |
| R5 | The user approves a contribution for an identified piece of work. | The assistant incorporates the contribution into that work, adds the corresponding reference, and confirms both outcomes. |
| R5 | The search is interrupted after some of the material has been consulted. | The assistant identifies the sources it managed to consult and reports what remains to be investigated. |
| R5, shared failure criterion | A failure occurs after the contribution is saved and before its reference is added. | The saved contribution is preserved, and the assistant reports that adding the reference remains pending. |

The [requirements traceability matrix](../traceability.md) is the reference for
tracking verification evidence.
