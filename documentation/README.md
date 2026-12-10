# Documentation — S&R AI Assistant

This directory contains documentation for the product, its requirements, analysis, design, decisions, verification and local operation.

Its purpose is to explain what S&R AI Assistant must provide, how its decisions are justified and what evidence exists about its implementation.

## Getting started

The available entry point is the [use case catalog](requirements/use-cases/README.md). It contains the fourteen reviewed specifications and links to their [shared rules and functional decisions](requirements/use-cases/shared-baseline.md).

Recommended reading order:

1. Consult the catalog to identify the user's goal.
2. Review the applicable shared rules.
3. Read the corresponding specification, alternatives and acceptance criteria.
4. Consult its dependencies and pending definitions.
5. Follow links to requirements, models, design and verification as those documents are incorporated.

## Documentation organization

The structure will grow as content is prepared and reviewed.

| Location | Responsibility |
|---|---|
| `process/` | Documentation conventions and maintenance. |
| `product/` | Product purpose, users, scope and boundaries. |
| `requirements/` | Requirements, rules, functional decisions and traceability. |
| `requirements/use-cases/` | Interaction specifications, catalog and shared baseline. |
| `analysis/` | Domain concepts, relationships, activities and states. |
| `design/` | Architecture, data, components and interfaces. |
| `decisions/` | Architecture decision records — ADRs. |
| `verification/` | Plans, scenarios, AI evaluation and verification results. |
| `operations/` | Local operation, diagnosis and recovery. |
| `planning/` | Project phases, priorities and evolution. |
| `references.md` | Methodological and technical references and their level of adoption. |

These paths define the organization map. They do not imply that every directory or document is already present.

## Prepared documentation

| Material | Content status |
|---|---|
| CU01–CU14 | Approved behavior; specifications individually reviewed and prepared in English. |
| Use case catalog | Reviewed and approved. |
| Shared rules | Reviewed and approved; retain D01–D08 and related pending definitions. |
| Acceptance criteria | 87 specified criteria. |
| Scenarios E01–E14 | Documentary consistency scenarios; they do not represent executed tests. |

The fourteen specifications and the shared rules form the functional specification of the use case set. They must be interpreted together and kept consistent.

Use case approval describes required behavior. Its implementation and verification must be identified through independent evidence.

## Status and level of evidence

Each document must indicate its status where applicable:

| Status | Meaning |
|---|---|
| Draft | Content being developed or reviewed. |
| Proposed | An alternative or formulation submitted for evaluation. |
| Approved | Content accepted within the indicated scope. |
| Superseded | Replaced content, with a reference to its successor. |

These document statuses are distinct from implementation and verification status.

An approved requirement may await implementation. A prepared scenario may await execution. A proposed design must not be presented as an implemented architecture.

Verification results must identify the code revision, environment, conditions and supporting evidence.

## Relationships between documents

- Product scope establishes capabilities and boundaries.
- Requirements specify verifiable obligations.
- Use cases describe goals, interaction, alternatives and guarantees.
- Analysis models represent information and behavior.
- Design distributes responsibilities and specifies the solution.
- Functional decisions record agreements about behavior.
- ADRs justify significant architectural decisions.
- Verification relates expected conditions to obtained evidence.

Traceability will be completed progressively as the project advances.

## Methodological references

The use cases adapt Alistair Cockburn's detailed approach with complementary IBM fields.

- Alistair Cockburn. [Writing Effective Use Cases](https://www.informit.com/store/writing-effective-use-cases-9780201702255). Addison-Wesley Professional. Guidance for goals, actors, scope, scenarios, extensions and guarantees.
- IBM. [Use case specification outline](https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/doors-next/7.1.0?topic=cases-use-case-specification-outline).
- IBM. [Use-case template](https://www.ibm.com/docs/en/imdm/11.6.0?topic=cases-use-case-template).

These sources guide the documentation format. The product's particular behavior is defined in its own specifications.

References for other documents will be incorporated as they are developed, identifying what they contribute and how they are used.
