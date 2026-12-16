# UC-06. Draft Text in Conversation

## Scope and level

- **Scope** — Study and Research AI Assistant.
- **Level** — User goal.

## Actors and interests

- **Primary actor** — The user wants to draft or rephrase text and review it in conversation before deciding how to use it in their academic work.

## Trigger

The user asks the assistant to draft text or revise a draft presented in the
conversation.

## Preconditions

The request is made in a conversation within an existing project.

## Guarantees

- **Minimum guarantee** — The assistant preserves the conversation history and saved working documents. If drafting is interrupted, it reports what it managed to prepare and what remains pending.
- **Success guarantee** — The user receives proposed text in the conversation that addresses the requested scope and instructions.

## Main success scenario

1. The user asks for text for their academic work, such as an introduction based
   on ideas discussed in the conversation.
2. The assistant identifies the requested content and the applicable instructions,
   such as the passage's purpose, length, or tone. When the request calls for it,
   the assistant retrieves relevant context already available in the project.
3. The assistant prepares a draft using the relevant ideas, material, and
   instructions.
4. The assistant presents the draft in the conversation for the user to review.

## Extensions

| Step | Condition | Response and continuation |
| --- | --- | --- |
| 2a | Information essential to drafting the requested text is missing. | The assistant asks a specific question, such as which central argument the passage should develop. When the user clarifies, return to step 2. |
| 2b | It is unclear whether the user wants proposed text in the conversation or a change to a document. | The assistant asks where the result should go. Continue in UC-06 for a conversational draft, use UC-07 to create a document, or use UC-08 to apply a change to an existing document. |
| 3a | Drafting is interrupted. | The assistant preserves what is already available in the conversation and identifies what it prepared and what remains pending. |
| After step 4 | The user asks for a revision, such as “Make it shorter.” | The assistant revises the draft the user is referring to and presents the revised text in the conversation. A request to create a document from the text follows UC-07. A request to apply the text to an existing document follows UC-08. |

## References and planned checks

A clear request for help drafting is handled directly in the conversation.
UC-07 covers an explicit request to create a working document. UC-08 covers an
explicit request to apply an edit to an existing working document.

- [R6. Draft, create, edit, and save document versions](../functional-specification.md#r6-draft-create-edit-and-save-document-versions) specifies that a request for help drafting text produces a draft in the conversation.
- [Draft, edit, version, and deliver a document](../../design/components-and-interfaces.md#6-draft-edit-version-and-deliver-a-document) describes conversational drafting, document creation, and editing as distinct operations.
- [Shared failure criterion](../functional-specification.md#shared-failure-criterion) governs preservation of saved work and reporting of incomplete operations.

### Planned checks

| Requirement | Scenario | Expected observation |
| --- | --- | --- |
| R6 | Ask for an introduction based on the ideas just discussed in a project that already has a working document. | The proposal appears in the conversation and the working document retains its saved content. |
| R6 | Ask for a shorter draft after receiving the initial proposal. | The assistant presents the revised text in the conversation and the earlier draft remains available in the history. |
| R6 | Ask for a passage when the central argument is ambiguous. | The assistant asks which argument to develop and drafts the passage using the clarification. |
| R6 | Ask to “prepare the introduction” when this could mean a proposal or a change to a document. | The assistant clarifies where the result should go and follows the use case corresponding to the user's answer. |
| R6, handoff to UC-07 or UC-08 | After reviewing the draft, ask to create a document with the text or apply it to an existing section. | The request proceeds through UC-07 to create the document or through UC-08 to edit the specified section. |

The [requirements traceability matrix](../traceability.md) is the reference for
tracking verification evidence.
