# Use Case Specifications — S&R AI Assistant

**Project:** Study and Research AI Assistant — S&R AI Assistant  
**Functional baseline:** Dated 9 December 2026; CU01–CU14 and D01–D08 approved.  
**Individual specifications:** Final English versions, individually reviewed and approved.  
**Index and shared companion:** Final English versions, reviewed and approved.  
**Editorial review date:** 10 December 2026, Mexico City.  
**Implementation and verification:** Not assessed; no product tests executed in this documentation review.

## Purpose and specification authority

This directory documents required behavior for manual repository incorporation. Each use case has been reviewed in Spanish and prepared in English. Functional approval, editorial review and implementation evidence are separate states.

The fourteen specifications and their shared functional baseline define the approved behavior of this use case set. Editorial revisions clarify that behavior without introducing new functional requirements. Any future functional change must be explicitly agreed and traced.

[Shared rules and decisions](shared-baseline.md) apply wherever relevant. They preserve D01–D08, pending definitions and the documentary consistency scenarios E01–E14.

## Catalog

| ID | Specification | Acceptance criteria |
|---|---|---|
| CU01 | [Create a project](cu01-create-project.md) | 6 |
| CU02 | [Open and resume a project](cu02-open-and-resume-project.md) | 6 |
| CU03 | [Incorporate a document](cu03-incorporate-document.md) | 7 |
| CU04 | [Consult document content through conversation](cu04-consult-document-content.md) | 6 |
| CU05 | [Request document understanding](cu05-understand-document.md) | 7 |
| CU06 | [Develop the project through conversation](cu06-develop-project-through-conversation.md) | 7 |
| CU07 | [Research external sources](cu07-research-external-sources.md) | 7 |
| CU08 | [Create a working document](cu08-create-working-document.md) | 5 |
| CU09 | [Modify a working document](cu09-modify-working-document.md) | 5 |
| CU10 | [Apply presentation instructions](cu10-apply-presentation-instructions.md) | 5 |
| CU11 | [Obtain document outputs](cu11-obtain-document-outputs.md) | 5 |
| CU12 | [Remove a file or a specific version](cu12-remove-file-or-version.md) | 8 |
| CU13 | [Review and correct results](cu13-review-and-correct-results.md) | 6 |
| CU14 | [Discard and recover project contributions](cu14-discard-and-recover-contributions.md) | 7 |
| **Total** | **14 use cases** | **87** |

## Common specification format

The specifications adapt Cockburn's detailed use-case approach with complementary IBM fields. The following arrangement is specific to this project; it is not an official combined template or a claim of ISO/IEEE conformance.

1. Goal in Context.
2. Scope and Level.
3. Primary Actor and Stakeholders and Interests.
4. Preconditions.
5. Trigger.
6. Input Summary.
7. Minimal Guarantees.
8. Success or Closure Guarantees and Output Summary.
9. Main Success Scenario or Scenarios.
10. Extensions and Alternative Flows, including applicable failures, restrictions or distinctions.
11. Business Rules and Related Use Cases.
12. Special Requirements and Technology and Data Variations.
13. Acceptance Criteria.
14. Traceability and Open Issues.

CU07 and CU13 explicitly describe closure outcomes that may remain partial or unresolved. CU14 has separate discard, consultation and recovery flows. These variations preserve the same documentary structure.

Metadata identifies the project, functional status, document status and implementation/verification limits. CU, AC, D and E identifiers are preserved. Alternative-flow IDs such as A01 are local navigation within a case, not new requirement identifiers.

Extensions describe alternative behavior. UML extension points and `include`/`extend` relationships have not been inferred merely from cross-references between cases.

## Reading and traceability

Start with this catalog, consult the shared companion, and then read the relevant case. Each specification identifies its decisions, acceptance criteria and open definitions.

The shared companion is the package's common reference. Case-specific rules and references explain their application; future edits must keep both consistent. D01–D08 remain functional decisions, not architectural ADRs.

The 87 acceptance criteria and E01–E14 specify behavior. They are not executed product tests. The pending areas defined in shared-baseline.md that remain open are retained rather than filled with invented parameters or implementation choices.

## Format references

- Alistair Cockburn, [Writing Effective Use Cases](https://www.informit.com/store/writing-effective-use-cases-9780201702255). Addison-Wesley Professional. Guidance for goals, actors, scope, scenarios, extensions and guarantees.
- IBM, [Use case specification outline](https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/doors-next/7.1.0?topic=cases-use-case-specification-outline).
- IBM, [Use-case template](https://www.ibm.com/docs/en/imdm/11.6.0?topic=cases-use-case-template).
