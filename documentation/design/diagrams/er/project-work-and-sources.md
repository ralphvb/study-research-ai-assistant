# Project Work and Sources — Logical Entity–Relationship Diagram

This model describes how a project keeps its conversations, incorporated
sources, activities, and saved results. An **Activity** is work the user can
resume. A **WorkResult** is an advance that has already been saved and can be
retrieved. The three views describe the same logical model.

## 1. Projects, conversations, sources, and activities

```mermaid
erDiagram
    direction TB

    Project ||..o{ Conversation : contains
    Project ||..o{ SourceDocument : contains
    Project ||..o{ Activity : contains
    Project |o..o| Activity : "points to last saved activity"
    Conversation ||..o{ Activity : originates
    Conversation ||..o{ WorkResult : originates
    Activity |o..o{ WorkResult : produces
    SourceDocument |o..o{ Activity : "is selected for reading"

    Project {
        id project_id PK
        string name
        text academic_purpose
        ref origin_project_ref "when imported"
        id last_saved_activity_id FK "optional"
    }

    Conversation {
        id conversation_id PK
        id project_id FK
        history ordered_history "logical collection"
    }

    SourceDocument {
        id source_document_id PK
        id project_id FK
        ref file_ref
        string file_name
        string file_format
    }

    Activity {
        id activity_id PK
        id project_id FK
        id origin_conversation_id FK
        string activity_type
        string activity_status
        id reading_source_document_id FK "required for a reading"
        text requested_scope "for a reading"
        text comparison_objective "for a comparison"
        text comparison_progress "when saved"
        text open_question "when recorded"
    }

    WorkResult {
        id work_result_id PK
        id origin_conversation_id FK
        id activity_id FK "when produced by an activity"
        string result_type
        text content
        text limitations "when applicable"
    }
```

A project owns its conversations, incorporated source documents, and activities.
Each activity and each result has one originating conversation. A result belongs
to the project of its originating conversation. When an activity produces a
result, the activity and that result must belong to the same project.

`last_saved_activity_id` points to the most recently saved activity in the
project. Each activity retains its own progress, so the user can also resume an
earlier activity by selecting or requesting it. A reading activity identifies
one incorporated source document and stores the original requested scope. The
ordered conversation history appears as a logical collection in this view.

## 2. Reading steps and comparison inputs

```mermaid
erDiagram
    direction TB

    Activity ||--o{ ActivityStep : organizes
    WorkResult |o..o{ ActivityStep : "records progress for"
    Activity ||--o{ ActivityInput : selects
    WorkResult ||--o{ ActivityInput : supplies

    ActivityStep {
        id activity_id PK, FK
        int step_number PK
        text requested_location
        string step_status
        id work_result_id FK "when progress is saved"
    }

    ActivityInput {
        id activity_id PK, FK
        id work_result_id PK, FK
    }
```

For a reading, `ActivityStep` keeps the ordered chapters, sections, or page
ranges and the status of each step. A step can reference a saved result while
still containing work to finish. The first pending part is determined from the
step order and statuses. For example, if chapters 1 and 2 are complete and
chapter 3 is pending, the assistant resumes at chapter 3 and uses the results
already saved for chapters 1 and 2.

For a comparison, `ActivityInput` identifies the particular saved reading
analyses selected for use. These inputs can be recorded before the comparison
produces any result. The saved comparison progress and any recorded open
question provide the point from which to resume.

## 3. Result sources, locations, and dependencies

```mermaid
erDiagram
    direction TB

    WorkResult ||--o{ WorkResultSource : references
    SourceDocument ||--o{ WorkResultSource : supports
    WorkResultSource ||--o{ SourceLocation : "has locations"
    WorkResult ||--o{ WorkResultDependency : "records inputs"
    WorkResult ||--o{ WorkResultDependency : "is used as input"

    WorkResultSource {
        id work_result_id PK, FK
        id source_document_id PK, FK
    }

    SourceLocation {
        id work_result_id PK, FK
        id source_document_id PK, FK
        int location_number PK
        string chapter "when available"
        string section "when available"
        int first_page "when available"
        int last_page "for a page range"
    }

    WorkResultDependency {
        id work_result_id PK, FK
        id input_result_id PK, FK
    }
```

`WorkResultSource` associates a result with a supporting document. A reading
result concerns exactly one incorporated document. A comparison can draw on
several. A source association can contain multiple passage locations, depending
on how the material was consulted and what locations are available.

`WorkResultDependency` records the specific saved analyses actually used to
produce a comparison result. When the selection in `ActivityInput` changes for
later work, an earlier comparison result retains its own dependencies.

## Project integrity and recovery

The latest activity reference, originating conversations, reading sources, and
input results must resolve within the same project. A result referenced by a
reading step must come from that step's activity. A source location belongs to
the result–document pair it describes.

When a project is imported as an independent copy, the restored conversations,
sources, activities, results, and references resolve within that copy. The
origin reference records the copy's provenance.

The [reading use case](../../../requirements/use-cases/uc-03-work-through-a-reading.md)
covers resuming from the first pending part. The
[project work retrieval use case](../../../requirements/use-cases/uc-04-retrieve-and-continue-project-work.md)
covers retrieving results and unfinished activities across conversations. The
[import use case](../../../requirements/use-cases/uc-12-import-a-project.md)
covers restoring the saved work and its internal relationships.
