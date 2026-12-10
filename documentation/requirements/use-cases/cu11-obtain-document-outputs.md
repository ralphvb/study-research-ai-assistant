# CU11 — Obtain document outputs

**Project:** Study and Research AI Assistant — S&R AI Assistant  
**Document type:** Use Case Specification  
**Functional status:** Approved; functional baseline dated 9 December 2026.  
**Editorial status:** Final English version of the Spanish specification approved during review.  
**Implementation and verification status:** Not assessed by this specification. Acceptance criteria are specified, not executed.  
**Shared rules:** [Shared functional baseline and decisions](shared-baseline.md).

## 1. Goal in Context

The user wants to obtain an editable or PDF file corresponding to an identified saved document version.

The system determines the version and format, retrieves the editable or performs the necessary conversion, checks verifiable elements and delivers the file with its provenance and limitations.

An incomplete draft may be obtained. Delivery does not declare the research complete.

## 2. Scope and Level

| Field | Definition |
|---|---|
| Scope | S&R AI Assistant as a whole system, viewed through its interaction with the user. |
| Level | User goal. |
| Start | A request to obtain, download or export a document. |
| Successful boundary | The requested file is available to the user, associated with its source version and with detected limitations communicated. |

Obtaining or converting a copy does not by itself generate a new editorial version.

If the request requires content or presentation changes, they follow [CU09](cu09-modify-working-document.md)/[CU10](cu10-apply-presentation-instructions.md) within the requested scope.

## 3. Primary Actor and Stakeholders and Interests

**Primary actor:** the user developing a study or research project.

| Stakeholder | Protected interests |
|---|---|
| User | Obtain the correct version and format; know its provenance and limitations; download drafts; preserve the editable after failures and distinguish an earlier output from the current version. |

## 4. Preconditions

- An identifiable saved document version exists.

Completed content and finished research are not required.

If the request admits multiple document or version interpretations, clarify before obtaining the output.

## 5. Trigger

The user requests to obtain, download or export a document.

## 6. Input Summary

| Input | Condition |
|---|---|
| Document | Identified through the request and context. |
| Version | Respect the specified version; the current version may be used when context is clear and no other version is requested. |
| Format | Respect the requested format. DOCX is the default when no other format is specified. |

Formats retain these roles:

| Format | Role |
|---|---|
| DOCX | Default editable. |
| DOC | Editable compatibility alternative. |
| PDF | Output generated from an identified editable version. |

## 7. Minimal Guarantees

- The requested version is respected without silent substitution.
- The output retains its relationship to its source version.
- An earlier output is not presented as current after the editable changes.
- Obtaining a draft does not turn it into a final document.
- Failed conversion neither removes nor modifies the working document.
- An alternative format is not presented as the requested one.
- Detected limitations are communicated without claiming unverified fidelity.
- Cancellation preserves validly saved results and prevents new actions or late changes.

## 8. Success Guarantees and Output Summary

On successful completion:

- The requested file is available to the user.
- Its document and source version are identified.
- Opening and presentation checks that can be verified have been performed.
- Detected limitations are communicated.

| Situation | Outcome |
|---|---|
| Editable requested | File from the identified version in the applicable format. |
| PDF requested | Output linked to the editable version used to generate it. |
| Draft requested | File delivered with its incomplete status, without declaring the work finished. |

## 9. Main Success Scenario

1. The system identifies the document and requested version; it uses the current version when context is clear and no other version is specified.
2. It determines the requested format and uses DOCX when no other format is specified.
3. It retrieves the editable for delivery or converts it to DOC/PDF as requested.
4. It checks opening and verifiable presentation elements.
5. It delivers the file and communicates detected limitations.

## 10. Extensions and Alternative Flows and Failures

| ID and origin | Condition and response | Continuation or outcome |
|---|---|---|
| A01 — Steps 1–5 | The document is a draft or contains incomplete sections. | Allow it to be obtained and communicate its status. Export does not declare research complete. |
| A02 — Step 3 | The operation obtains or converts a copy without editorial changes. | Preserve the source version; do not generate a new editorial version merely by delivering or converting the file. |
| A03 — Steps 1–5 | An earlier output exists and the editable has advanced to another version. | Keep the output linked to its origin. A PDF from v4 still corresponds to v4 even when an editable v5 exists; generate another output when requested without presenting the earlier one as updated. |
| A04 — Steps 3–4 | Export requires content or presentation changes. | Coordinate CU09/CU10 within the requested scope and obtain the output from the identified resulting version. |
| A05 — Steps 3–5 | Conversion fails. | Preserve the editable, explain the failure and offer available alternatives. Do not report successful delivery or present another format as the requested one. |
| A06 — Steps 3–5 | The user cancels the task. | Stop new actions and prevent late changes or subsequent operations belonging to that task. Preserve validly saved results and check effects and relevant changes before resumption, under D07. |

## 11. Business Rules and Related Use Cases

- DOCX, DOC and PDF retain their agreed roles.
- PDF is generated from an identified editable version.
- Obtaining an output does not declare content complete.
- Format conversion is distinct from editorial modification.
- Outputs do not automatically change provenance when the editable advances.
- [CU08](cu08-create-working-document.md) creates the working document.
- CU09 modifies its content.
- CU10 applies presentation instructions.
- [CU12](cu12-remove-file-or-version.md) removes a specific output through individual identification and confirmation.
- D07 governs cancellation and resumption.

**UML extension points:** none have been defined for this use case. The relationships above do not automatically declare `include` or `extend`.

## 12. Special Requirements and Technology and Data Variations

The use case covers editable delivery and conversion to DOC or PDF, including incomplete versions.

Opening and presentation checks must correspond to what can be verified. This specification does not guarantee exact visual equivalence between formats without evidence.

Conversion compatibility, supported elements, fidelity levels and concrete integrations remain pending.

## 13. Acceptance Criteria

| ID | Criterion |
|---|---|
| AC11.1 | DOCX, DOC and PDF are supported in their agreed roles. |
| AC11.2 | An output retains its source-version provenance. |
| AC11.3 | Drafts can be obtained without declaring the research finished. |
| AC11.4 | Conversion failure neither removes nor modifies the working document. |
| AC11.5 | An earlier output is not presented as current after the editable changes. |

## 14. Traceability and Open Issues

| Reference | Relationship |
|---|---|
| [Shared rules, sections 3–5](shared-baseline.md#3-document-formats-development-and-presentation) | Formats, version provenance and continuity. |
| [D07](shared-baseline.md#7-approved-functional-decisions-d01d08) | Cancellation and resumption. |
| [E07](shared-baseline.md#9-cross-case-consistency-scenarios) | Obtaining an output from the version adapted for presentation. |
| [P11](shared-baseline.md#8-pending-definitions) | Verifiable elements and conversion fidelity. |
| [P13](shared-baseline.md#8-pending-definitions) | Compatibility and conversion integrations. |

