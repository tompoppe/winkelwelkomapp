# Domain model, ontology and taxonomy

**Status:** Draft for discussion  
**Scope:** Winkel Welkom volunteer planning — first release

## Domain model

### Purpose

A single conceptual model supports all configured activity types, including shop opening, goods transport and shop maintenance.

The model covers:

- Configuration of activity and task types.
- Scheduled activities and their staffing requirements.
- Volunteers, eligibility, availability and assignments.
- Current planning and downloadable reports.
- User accounts, roles and permissions.

This is a conceptual model, not a physical database schema. Detailed validation is specified in the [business rules](../04%20Business%20rules/business-rules.md).

### Entity-relationship diagram

```mermaid
---
config:
  er:
    useMaxWidth: false
    fontSize: 18
---

erDiagram
    Volunteer ||--|| VolunteerAvailabilityList : has
    Volunteer }o--o{ ActivityTaskDefinition : is_eligible_for
    ActivityDefinition }o--|{ ActivityTaskDefinition : includes
    ActivityDefinition |o--o{ Activity : is_original_basis_for
    Activity ||--|{ MannedActivityTask : contains
    ActivityTaskDefinition |o--o{ MannedActivityTask : is_original_basis_for
    MannedActivityTask }o--o{ Volunteer : has_assigned
    PlanningPublication }o--o{ Activity : reports_current_planning_for
    UserAccount ||--o| Volunteer : represents
    UserAccount ||--o| Coordinator : represents
    UserAccount ||--o| Administrator : represents
    UserAccount }o--o{ Role : has

    UserAccount {
        string Email "mandatory; unique across users; login identifier; owner-only"
    }
    Volunteer {
        id Id PK
        string Name
        string Email "same logical value as UserAccount.Email"
    }
    VolunteerAvailabilityList {
        id Id PK
        date[] CalendarDates "unique; initially empty"
        MonthLimit[] MaxPerMonth
    }
    ActivityDefinition {
        id Id PK
        string Name
        string Description
    }
    ActivityTaskDefinition {
        id Id PK
        string Name
        string Definition
        integer NumberOfVolunteers "positive; default 1"
    }
    Activity {
        id Id PK
        string Name "copied"
        string Description "copied"
        datetime StartDateTime "Belgian local time; determines availability date and commitment month"
        datetime EndDateTime "strictly after start"
    }
    MannedActivityTask {
        id Id PK
        string Name "copied"
        string Definition "copied"
        integer NumberOfVolunteers "positive; copied initial default"
    }
    PlanningPublication {
        date StartDate "selected at report generation"
        date EndDate "selected at report generation"
    }
    Coordinator {
        id Id PK
        string Name
        string Email "same logical value as UserAccount.Email"
    }
    Administrator {
        id Id PK
        string Name
        string Email "same logical value as UserAccount.Email"
    }
```

#### How to read the diagram

- IDs identify the entities for which an identifier has been specified; formats and physical storage are deferred.
- Relationship properties (such as BasedOn and Volunteers) are represented by links rather than scalar attributes.
- Optional BasedOn targets indicate that an original reference may no longer resolve, not that activities may be created without configuration.
- Broad cardinalities represent unspecified bounds where applicable; they do not establish additional database constraints.
- No mandatory physical foreign keys or database-level cascading deletion mechanism is implied. Logical Activity deletion removes its dependent tasks and assignments (BR-014).

## Configuration

### ActivityDefinition

Defines a configurable activity type (P, D4, D5, D7, D15).

| Attribute / relationship | Meaning |
| --- | --- |
| Id | Activity type identifier |
| Name | Unique name among activity definitions |
| Description | Description of the activity type |
| ActivityTaskDefinitions | One or more associated task definitions |

- Administrators configure these associations.
- A task definition may be reused by multiple activity definitions, or may not yet be associated with any activity type.
- Configuration used to create a new activity must reference existing task definitions.

### ActivityTaskDefinition

Defines a reusable task type (P, R, D4, D6, D15).

| Attribute | Meaning |
| --- | --- |
| Id | Task type identifier |
| Name | Unique name among task definitions |
| Definition | Description of the work involved |
| NumberOfVolunteers | Shared default required staffing; positive integer, default 1 |

- The default is stored on the task definition, not on its association with an activity type.
- The same default applies wherever the task definition is used.

### First-release administration

- Administrators maintain activity types, task types, their associations and defaults directly in the database.
- No dedicated configuration GUI is included.
- New activities are created from the stored configuration.

## Scheduled activities

### Activity

A scheduled occurrence of an ActivityDefinition (P, V, D5, D7, D8, D17).

| Attribute / relationship | Meaning |
| --- | --- |
| Id | Scheduled activity identifier |
| Name | Copied from the activity definition |
| Description | Copied from the activity definition |
| StartDateTime | Scheduled start in Belgian local time |
| EndDateTime | Scheduled end in Belgian local time |
| BasedOn | Retained original ActivityDefinition identity |
| MannedActivityTasks | One specific task per associated task definition at creation |

- One definition may be the source of many scheduled activities.
- The combination of BasedOn (original ActivityDefinition identity), StartDateTime and EndDateTime must be unique across existing scheduled activities (D16, BR-002); Id remains the activity identifier. Deleted activities no longer participate in uniqueness checks (D17, BR-014).
- Each activity has one original definition identity, even if its source is later removed.
- Every activity contains at least one task.
- Associated tasks cannot be omitted, individually removed, duplicated or supplemented with unassociated tasks in an existing Activity.
- A Coordinator can delete any Activity, including past, assigned and previously reported activities. Deletion removes all its associated MannedActivityTasks and their assignments together (D17, BR-014).

### MannedActivityTask

An individually identified task within one Activity (P, R, D5, D6, D7).

| Attribute / relationship | Meaning |
| --- | --- |
| Id | Specific task identifier |
| Name | Copied from the task definition |
| Definition | Copied from the task definition |
| NumberOfVolunteers | Required staffing for this specific task |
| BasedOn | Retained original ActivityTaskDefinition identity |
| Volunteers | References to the assigned Volunteer entities |

- Each specific task belongs to exactly one Activity and is deleted when that Activity is deleted.
- The same task definition may be the source of specific tasks in many activities.
- Required staffing is initially copied from the definition's shared default.
- A Coordinator can adjust required staffing at any time, including after publication, subject to the prohibition on overstaffing.

### Configuration versus operational data

| Configuration | Operational data |
| --- | --- |
| ActivityDefinition: reusable activity type | Activity: scheduled occurrence |
| ActivityTaskDefinition: reusable task type | MannedActivityTask: specific scheduled task |
| Shared default staffing per task type | Required staffing for a specific task |
| Maintained by Administrator | Maintained by Coordinator |

### Configuration lifecycle

At creation:

- Copy the activity name and description.
- Instantiate exactly one specific task per associated task definition.
- Copy each task name, definition and initial required staffing.
- Retain the original definition identities in BasedOn.

After creation:

- Later configuration changes, retirement or removal must not rewrite or invalidate existing activities, tasks, assignments, eligibility references or published data.
- The original task set remains intact, including individually adjusted staffing.
- BasedOn and eligibility references may become unresolved but retain the source identities.
- Operational records and reports remain usable using their copied data, without requiring the source definition to exist.
- Configuration removal must not cascade into operational data.

### Operational activity deletion

- Only the Coordinator role may delete a scheduled Activity, regardless of its date, assigned Volunteers or inclusion in a planning report.
- Deletion removes the Activity, its tasks and their assignments together; Volunteers, availability, eligibility, monthly commitments, configuration and other Activities remain unchanged.
- Current planning, validation, monthly assignment counts and future reports use remaining activities and assignments. Previously generated reports remain snapshots.
- The physical deletion implementation is deferred to technical design (BR-014).

### Calendar and time

- All dates and activity times use Europe/Brussels, including seasonal time offsets.
- EndDateTime must be strictly later than StartDateTime; equal or reversed times are invalid.
- Activities may overlap and span midnight or month boundaries, provided they are not duplicates.
- Reject creation or rescheduling if another Activity has the same original definition identity and identical start and end date/time. Exclude the Activity being edited; the check uses the retained identity even if the source no longer resolves.
- Only the local start date determines daily assignment attribution, availability and the month/year for counting working days.

**Example:** An activity starting on 31 January and ending on 1 February requires availability on 31 January and counts as one working day in January.

## Volunteer information

### Volunteer

A person who performs tasks in scheduled activities (P, D, D3, D7, D12, D15).

| Attribute / relationship | Meaning |
| --- | --- |
| Id | Volunteer identifier |
| Name | Shared plain-text person name |
| Email | Same logical email as UserAccount.Email |
| UserAccount | Exactly one account, even if not personally used |
| Tasks | Current eligible ActivityTaskDefinition identities |
| Availability | Exactly one VolunteerAvailabilityList |

### Task eligibility

- A volunteer may have zero or more eligible tasks; several volunteers may be eligible for the same task type.
- Eligibility means both willingness and capability, not a ranked preference.
- Volunteers maintain their own eligibility; Coordinators may maintain it for any volunteer.
- A new or changed assignment must match current eligibility.
- A volunteer with no eligible tasks cannot receive a new assignment.
- Later eligibility changes do not invalidate or remove existing assignments.
- Match the original task definition identity, even when the source definition has been removed. No live configuration reference is required.

### VolunteerAvailabilityList

Stores current availability and monthly maximums (P, V, D2, D8, D10, D12).

| Attribute | Meaning |
| --- | --- |
| Id | Availability list identifier |
| CalendarDates | Unique available calendar dates, initially empty |
| MaxPerMonth | Pairs of calendar month/year and maximum working days |

- Each Volunteer has one list, logically present from creation; each list belongs to exactly one Volunteer.
- Each registered date indicates willingness to accept one assignment starting that day across all activity types.
- A date not registered is unavailable.
- The current dates and monthly limits are maintained by the Volunteer or a Coordinator.
- No change history of availability dates or monthly limits is retained.

MonthLimit in the diagram describes a month/year and number of days pair, not a separate domain entity.

### Monthly commitment

- MaxPerMonth is a maximum, not a minimum or target.
- An absent entry means no limit for that month/year; an explicit zero means no working days.
- Count distinct Belgian-local Activity start dates for each Volunteer in the selected month/year.
- Multiple assignments starting on one date count as one working day, even when they violate an assignment limit.
- Cross-day activities count in their start month/year only.

### Monthly assignment comparison

Volunteers and Coordinators can consult the following for a selected Volunteer and calendar month/year (D14):

- Current assigned working days.
- Current MaxPerMonth, or no limit if absent.
- Difference between assigned days and the maximum when defined.

No new stored entity, attendance record, fairness constraint, score or mandatory distribution algorithm is introduced. Detailed presentation is deferred to user stories.

## Assignments and validation

### Assignment

An assignment is the relationship between a Volunteer and a MannedActivityTask. No separate Assignment entity, fields or identifier are specified.

- A task may have zero assigned Volunteers.
- A Volunteer may be referenced in multiple tasks or activities, subject to planning rules.
- Coordinators allocate Volunteers to specific tasks and adjust planning.

### Staffing

| Concept | Meaning |
| --- | --- |
| Default staffing | Shared positive integer on ActivityTaskDefinition, default 1 |
| Required staffing | Positive integer on MannedActivityTask, initially copied |
| Actual staffing | Count of distinct assigned Volunteers; may be zero |
| Staffing shortage | Required staffing minus actual staffing when underfilled |
| Overstaffing | Actual staffing exceeds required staffing (prohibited) |

Both default and required staffing values have minimum 1. Duplicate references to a Volunteer within the same task do not increase actual staffing.

### Blocking constraints

- Each new or changed assignment must satisfy task eligibility.
- Overstaffing is prohibited, including when a Coordinator lowers required staffing.
- Duplicate Activity creation or rescheduling is prohibited (D16, BR-002).

Configuration consistency and other data constraints remain mandatory as described in the relevant sections.

### Non-blocking warnings

Validation detects every applicable violation (D6, D9, D10):

| Warning | Trigger |
| --- | --- |
| Multiple tasks | One Volunteer assigned to more than one task in the same Activity |
| Multiple daily assignments | More than one assignment for a Volunteer on the same Belgian-local start date |
| Overlapping assignments | Distinct activities assigned to one Volunteer whose time intervals overlap, even with different start dates |
| Unavailable date | Activity start date absent from the Volunteer’s CalendarDates |
| Monthly maximum exceeded | Distinct assigned start dates exceed the current MaxPerMonth |
| Duplicate volunteer reference | Same Volunteer referenced more than once in a specific task |

- Release-one GUI design guides compliant choices.
- The Coordinator reviews and resolves warnings; warnings do not block or automatically remove assignments.
- Revalidation uses current availability and monthly limits after edits.
- All staffing shortages, including unfilled tasks, must be visible.
- Neither warnings nor shortages prevent report generation.

Detailed validation rules are maintained in the [business rules](../04%20Business%20rules/business-rules.md).

## Planning and publication

### Planning

The current operational schedule of activities, their tasks and volunteer assignments.

- Coordinators maintain and may adjust it at any time.
- Volunteers and Coordinators can view the full current planning, including all assignments.
- Volunteer planning access is read-only and independent of report generation.

### PlanningPublication

A read-only, downloadable report representing current planning at generation time (P, D7, D11, D12).

| Attribute / relationship | Meaning |
| --- | --- |
| StartDate | Coordinator-selected start date of the report period |
| EndDate | Coordinator-selected end date of the report period |
| Activities | Current planning for the selected period, using copied operational data |

- A Coordinator generates the report even if shortages or warnings exist.
- Report generation does not change planning or create a separate publication status.
- A later report reflects the then-current planning, excluding deleted activities; previously generated reports remain unchanged.
- No separate Volunteer report-access feature is required.
- Report content and format are deferred to development; precise date-range boundaries and report retention are unspecified.

## User access

### UserAccount

Mandatory conceptual account of one person (D, D12, D15).

| Attribute / relationship | Meaning |
| --- | --- |
| Email | Mandatory, unique, format-validated email address used for login; owner-only |
| Roles | zero or more independent roles |
| User-type profiles | Applicable Volunteer, Coordinator and/or Administrator profiles |

- Every person has exactly one UserAccount, even if they do not use the application.
- Each account has zero or more roles and one corresponding user-type profile per assigned role.
- New accounts start without a role. An Administrator may remove the last assigned role without deleting the account. While no role is assigned, the application treats the user as blocked for login. Even with valid credentials, it rejects login and displays “Je hebt nog geen profiel. Neem contact op met de beheerder.” Assigning a role lifts this restriction.
- Each role can be assigned to multiple accounts.
- A person may hold multiple roles on the same account; none is a prerequisite for another.

### Coordinator and Administrator

| Attribute / relationship | Meaning (both profiles) |
| --- | --- |
| Id | Identifier of the applicable domain profile |
| Name | Shared plain-text person name |
| Email | Same logical email as UserAccount.Email |
| UserAccount | Exactly one account of the person |

- An account with the applicable role represents one corresponding profile.
- A Coordinator can assign Volunteers without personal Volunteer status.
- A person with both roles participates as a Volunteer through the same account and under the same planning constraints.
- An Administrator manages user accounts, access rights and configuration.

### Identity and privacy

- Name is a unique plain-text user name shared logically across the person's profiles, with no additional name constraints specified.
- Email is mandatory and unique across persons, including unused accounts.
- Names may be visible in authorised profile and planning views.
- Email is visible only to its owner. No Coordinator or Administrator access, including via profiles, planning, reports, delegated functions or account administration.
- Shared logical values do not require physical duplication.

### Roles and permissions

A Role grants Permissions — allowed application actions.

- Permissions accumulate when a person holds multiple roles.
- Mandatory planning constraints and email privacy apply regardless of role.
- A Coordinator performs volunteer functions on behalf of any Volunteer using the Coordinator's own account, not the Volunteer’s identity.
- Volunteers maintain their own eligibility, availability and monthly maximum, and may view other Volunteers’ profiles for eligibility and monthly maximum.
- Blank permission cells mean No: the permission is not granted by that role. Access is denied unless at least one assigned role grants the requested permission, subject to mandatory constraints. No additional profile fields are specified.
- Other account provisioning, activation/deactivation and handling unused accounts are out of scope for now.

See [users and roles](../02%20Users%20and%20roles/users-and-roles.md) for the detailed permission model.

### User access semantics

```mermaid
---
config:
  flowchart:
    useMaxWidth: false
    fontSize: 18
---

flowchart TD
    UA["UserAccount — one per person"] -->|"has zero or more"| ROLE["Role"]
    ROLE -->|"grants"| PERM["Permission"]
    ROLE -->|"may be"| VR["Volunteer role"]
    ROLE -->|"may be"| CR["Coordinator role"]
    ROLE -->|"may be"| AR["Administrator role"]
    UA -->|"represents if Volunteer role"| V["Volunteer"]
    UA -->|"represents if Coordinator role"| C["Coordinator"]
    UA -->|"represents if Administrator role"| A["Administrator"]
    C -->|"acts on behalf of any"| V
    A -->|"manages"| UA
```

## Ontology

### Semantic relationships

The ontology defines the meaning and relationships of domain concepts independently of implementation.

```mermaid
---
config:
  flowchart:
    useMaxWidth: false
    fontSize: 18
---

flowchart TD
    ADM["Administrator"] -->|"configures"| AD["ActivityDefinition"]
    ADM -->|"configures"| ATD["ActivityTaskDefinition"]
    AD -->|"includes at least one reusable"| ATD
    ATD -->|"copies name, definition and initial required staffing at creation"| MAT["MannedActivityTask"]
    CO["Coordinator"] -->|"schedules"| ACT["Activity"]
    ACT -.->|"BasedOn: original source, possibly unresolved"| AD
    AD -->|"copies activity name and description at creation"| ACT
    ACT -->|"contains"| MAT
    MAT -.->|"BasedOn: original source, possibly unresolved"| ATD
    CO -->|"allocates volunteers to"| MAT
    CO -->|"may adjust required staffing at any time"| MAT
    MAT -->|"has assigned"| VOL["Volunteer"]
    VOL -->|"is eligible for"| ATD
    VOL -->|"maintains own"| EL["Task eligibility"]
    CO -->|"maintains for any volunteer"| EL
    EL -.->|"retains eligible task identity; source may be unresolved"| ATD
    VOL -->|"has"| AV["VolunteerAvailabilityList"]
    AV -->|"specifies unique dates, one assignment per date"| DATE["Available calendar dates"]
    AV -->|"specifies"| MAX["Monthly maximum working days"]
    CO -->|"can maintain on behalf of any volunteer"| AV
    CO -->|"executes volunteer functions on behalf of"| VOL
    VOL -->|"can maintain own"| AV
    PLN["Planning"] -->|"organises"| ACT
    CO -->|"maintains"| PLN
    PUB["PlanningPublication (planning report)"] -->|"represents current planning for selected dates"| ACT
    CO -->|"generates report"| PUB
    VOL -->|"views full current planning, including all assignments"| PLN
```

### Key vocabulary

The model sections above define the entities, properties and rules. The following terms clarify how they are used:

| Term | Meaning |
| --- | --- |
| Activity type | Configured ActivityDefinition, not a code-level subtype |
| Task type | Reusable ActivityTaskDefinition |
| Session | Scheduled Activity |
| Assignment | Allocation of a Volunteer to a specific task |
| Eligible task | Task type a Volunteer is willing and capable of performing |
| Available day | Registered local calendar date on which a Volunteer is willing to accept one assignment |
| Working day | Distinct Belgian-local start date of at least one assigned Activity |
| Monthly commitment | Maximum working days for a calendar month/year |
| Monthly assignment comparison | Current assigned working days versus monthly maximum, when defined |
| Cross-day activity | Activity ending on a later local calendar date |
| BasedOn | Retained original source definition identity |
| Unresolved reference | Original identity whose source no longer exists; does not invalidate copied data |
| Acting on behalf | Coordinator executes volunteer functions using their own account |
| User type | Person's domain classification; Volunteer, Coordinator or Administrator |
| Role | Access classification granting permissions |
| Permission | Allowed application action |
| Published planning | Read-only planning report; distinct from current operational planning |

The ontology uses English terminology. Dutch (Belgium) UI labels and English aliases are maintained in the [domain glossary](domain-glossary.md) (G), which supersedes opening-session-specific terminology where applicable.

## Taxonomy

### Domain concept classification

```mermaid
---
config:
  flowchart:
    useMaxWidth: false
    fontSize: 18
---

flowchart TD
    ROOT["Winkel Welkom domain"]
    ROOT --> CFG["Configuration"]
    ROOT --> OPS["Operational planning"]
    ROOT --> PUB["Publication"]
    ROOT --> ACC["User access"]
    CFG --> AD["ActivityDefinition"]
    CFG --> ATD["ActivityTaskDefinition"]
    OPS --> V["Volunteer"]
    OPS --> AVL["VolunteerAvailabilityList"]
    OPS --> A["Activity"]
    OPS --> MAT["MannedActivityTask"]
    OPS --> AS["Assignment (relationship)"]
    OPS --> C["Coordinator"]
    PUB --> PP["PlanningPublication (planning report)"]
    ACC --> ADM["Administrator"]
    ACC --> UA["UserAccount"]
    ACC --> R["Role"]
    ACC --> P["Permission"]
```

### Configurable activity and task types

```mermaid
---
config:
  flowchart:
    useMaxWidth: false
    fontSize: 18
---

flowchart TD
    AD["ActivityDefinition: activity type"]
    AD --> O["Shop opening"]
    AD --> T["Goods transport"]
    AD --> M["Shop maintenance"]

    ATD["ActivityTaskDefinition: task type"]
    ATD --> R["Reception"]
    ATD --> G["Grocery handling"]
    ATD --> D["Driving"]
    ATD --> L["Loading"]
    ATD --> U["Unloading"]
    ATD --> F["Cleaning floors"]
    ATD --> S["Cleaning shelves"]
    O -. "example task" .-> R
    O -. "example task" .-> G
    T -. "example task" .-> D
    T -. "example task" .-> L
    T -. "example task" .-> U
    M -. "example task" .-> F
    M -. "example task" .-> S
```

- These examples are configured instances, not fixed enumerations or entity subclasses.
- Additional activity and task types use the same domain model.
- Task types can be reused across multiple activity types.
- Goods transport and maintenance can be scheduled independently of shop openings.

### User role classification

```mermaid
flowchart TD
    R["Role"]
    R --> V["Volunteer"]
    R --> C["Coordinator"]
    R --> A["Administrator"]
```

Roles can be combined on one account. The taxonomy does not imply any additional permissions.

## Open items

No remaining open domain-model items. The following details are explicitly deferred:

- **Technical design:** Identifier formats, physical data representation (including authentication and logically shared identity values), exact validation/comparison implementation, and general archive/deletion handling. Confirmed non-retroactive configuration removal rules remain in effect.
- **Development:** Report content and format. Date-range inclusion/boundary details and retention remain unspecified.
- **User stories:** Detailed interaction and presentation of monthly assignment comparisons; create/reschedule Activity acceptance criteria for duplicate prevention; delete Activity interaction and acceptance criteria (BR-014).
- **Release scope:** Other account provisioning, activation/deactivation and unused-account handling; dedicated configuration GUI.

## Sources and decision history

### Companion sources

| Ref. | Source |
| --- | --- |
| P | [Domain model prompt.md](https://docs.google.com/document/d/129H9jZo2WLoGn5XMOmV0AVf1Z7LUFxme/edit) — original concepts, attributes and relationships |
| V | [Product vision](../01%20Product%20vision/product-vision.md) |
| R | [Users and roles](../02%20Users%20and%20roles/users-and-roles.md) |
| G | [Domain glossary](domain-glossary.md) |
| — | [Business rules](../04%20Business%20rules/business-rules.md) |

Naming normalisations from P: CalendarDates, MannedActivityTasks, ActivityDefinition and ActivityTaskDefinition. No semantic change is implied.

### Resolved items

Decision references used throughout this document are retained for traceability. The detailed semantics are consolidated in the sections above.

| Ref. | Decision | Date | Resolution |
| --- | --- | --- | --- |
| D | DM-O01 | 17 Dec 2026 | Mandatory account per person, multiple roles, delegated volunteer functions. Mandatory Volunteer role for Coordinators superseded by D12. |
| D2 | DM-O02 | 17 Dec 2026 | Initially empty availability, unique dates, one assignment per available date; no change history for dates or limits. |
| D3 | DM-O03 | 17 Dec 2026 | Assignment-time eligibility; later changes do not invalidate assignments. |
| D4 | DM-O04 | 17 Dec 2026 | Reusable task definitions; minimum one task per activity type; shared staffing default. |
| D5 | DM-O05 | 17 Dec 2026 | Specific task Id; exactly one task per associated definition, no extra tasks. |
| D6 | DM-O06 | 17 Dec 2026 | Positive staffing counts, no overstaffing, adjustable specific staffing, duplicate-reference warning. |
| D7 | DM-O07 | 17 Dec 2026 | Copy data at creation; preserve source identities and existing data despite configuration changes/removal. |
| D8 | DM-O08 | 17 Dec 2026 | Belgian local time; valid intervals; start-based date/month attribution. |
| D9 | DM-O09 | 18 Dec 2026 | Assignment-limit violations warn, not block; GUI guides compliance. Eligibility and overstaffing remain blocking. |
| D10 | DM-O10 | 18 Dec 2026 | Unavailable dates and monthly exceedances warn; absent versus zero maximum; count distinct start dates; revalidate current values. |
| D11 | DM-O11 | 18 Dec 2026 | Current-state downloadable report for selected dates; warnings and shortages do not block generation. |
| D12 | DM-O12 | 18 Dec 2026 | Independent roles; full current planning and permitted volunteer-profile access; planning editable after reports; no separate Volunteer report access; account lifecycle deferred. |
| G | DM-O13 | — | Glossary aligned with the generic activity model, including earlier MonthlyCommitment terminology. |
| D14 | DM-O14 | 18 Dec 2026 | Fairness is an objective, not a strict constraint; monthly assignment comparison. |
| D15 | DM-O15 | 18 Dec 2026 | Unique plain-text names, unique mandatory owner-only login email, definition-name uniqueness; technical details deferred. |
| D16 | DM-O16 | 20 Dec 2026 | Original ActivityDefinition identity, StartDateTime and EndDateTime form a unique combination; block duplicate creation or rescheduling, allow non-duplicate activities on the same day or at overlapping times. |
| D17 | DM-O17 | 20 Dec 2026 | Coordinator may delete any Activity, including past, assigned and previously reported activities; delete all dependent tasks and assignments together while preserving unrelated data. |
