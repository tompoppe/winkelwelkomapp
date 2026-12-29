# Business rules

**Status:** Draft for discussion  
**Scope:** First-release volunteer planning  
**Related user stories:** TBD (no story IDs established)

Companion specifications: [domain model](../03%20Domain%20model%2C%20ontology%20and%20taxonomy/domain-model.md), [product vision (V)](../01%20Product%20vision/product-vision.md), [users and roles (R)](../02%20Users%20and%20roles/users-and-roles.md) and [domain model prompt (P)](https://docs.google.com/document/d/129H9jZo2WLoGn5XMOmV0AVf1Z7LUFxme/edit).

## 1. Validation policy

All rules apply across configured activity types. Diagrams describe business validation, not a prescribed implementation sequence or physical schema.

### Blocking constraints

- Reject new or changed assignments that do not meet current task eligibility (BR-005).
- Prevent overstaffing, including when specific staffing requirements change (BR-003, BR-004).
- Reject duplicate activities on creation or rescheduling (BR-002).
- Enforce mandatory configuration, data, time and access constraints described in the relevant rules.

### Non-blocking warnings

| Warning | Rule |
| --- | --- |
| Multiple tasks in one activity | BR-006 |
| Multiple assignments on the same Belgian-local start date | BR-006 |
| Overlapping assignments, even with different start dates | BR-006 |
| Duplicate volunteer references within one task | BR-006 |
| Unavailable start date | BR-007 |
| Monthly maximum exceeded | BR-008 |

- Guide compliant assignment choices through the first-release GUI.
- Identify all applicable warnings independently; the Coordinator reviews and resolves them.
- Warnings do not prevent assignment or automatically remove existing assignments.
- Staffing shortages must be visible but do not prevent planning or report generation. Warnings do not prevent report generation either (BR-011).
- Warning policies and granted permissions never override blocking constraints.

### Rule index

| Chapter | Rules |
| --- | --- |
| Activity and task configuration and lifecycle | BR-001 – BR-002, BR-014 |
| Staffing and assignments | BR-003 – BR-006 |
| Availability and commitments | BR-007 – BR-008 |
| Accounts and permissions | BR-009, BR-010, BR-013 |
| Planning and reporting | BR-011 – BR-012 |

## 2. Activity and task configuration and lifecycle

### BR-001 — Activities and tasks use stored, extensible configuration

**Applies to:** ActivityDefinition, ActivityTaskDefinition and associations.  
**Sources:** P, V, R; DM-O04, DM-O07, DM-O15.

#### Configuration

- Store configurable activity types, task types, their associations and staffing defaults in the database.
- New activities use stored configuration rather than a hard-coded list.
- Administrators maintain configuration directly in the database in the first release; no dedicated configuration GUI.
- Each activity definition references at least one existing task definition.
- Reuse task definitions across activity types without duplicating them or defining separate staffing defaults per association (BR-003).
- Require unique definition names within each definition type, on creation or rename, including direct database configuration. Copied operational names need not be unique.

#### Configuration lifecycle

- Shop opening, goods transport and maintenance use the same domain model; transport and maintenance can be scheduled independently.
- Copy configuration into operational records at creation (BR-002).
- Later configuration changes, retirement or removal must not rewrite or cascade into existing activities, tasks, assignments, eligibility references or publications.
- Retirement/removal is supported without prescribing a retirement status or physical deletion implementation.

```mermaid
flowchart TD
    A["Configure an activity or task type"] --> B{"Administrator?"}
    B -->|Yes| C["Maintain stored definitions and reusable task associations"]
    B -->|No| D["No configuration permission from this role"]
    C --> N{"Definition name unique within its definition type?"}
    N -->|No| X["Reject duplicate configuration name"]
    N -->|Yes| F{"Each activity definition has at least one task definition?"}
    F -->|No| G["Configuration does not satisfy minimum"]
    F -->|Yes| E["Coordinator uses stored configuration in planning"]
```

#### Examples and boundary cases

| Case | Expected outcome |
| --- | --- |
| Administrator defines a new activity type with valid task associations | Usable without code changes |
| Activity type has no associated task definitions | Minimum requirement not met |
| Create or rename an activity or task definition to a name already used within its definition type | Reject duplicate name |
| Several scheduled activities share a copied name | Allowed |
| Existing task type is associated with another activity type | Reuse the same definition |
| Maintenance scheduled without shop opening | Allowed |
| Coordinator without Administrator role edits a definition | Denied |
| Configuration association or definition is changed or removed | New activities use current configuration; existing tasks/assignments remain intact, original reference may be unresolved |

### BR-002 — Scheduled activity and task definition consistency

**Applies to:** Activity, ActivityDefinition, MannedActivityTask, ActivityTaskDefinition.  
**Sources:** P, V, R; DM-O04, DM-O05, DM-O07, DM-O08, DM-O09, DM-O16.

#### Activity creation

- Schedule an Activity from one existing, valid ActivityDefinition.
- Copy its Name and Description.
- Create exactly one MannedActivityTask, with its own Id, per associated ActivityTaskDefinition.
- Copy each task Name, Definition and NumberOfVolunteers.
- Retain the original definition identities in BasedOn.
- Require at least one specific task. No omitted, individually removed, duplicated or unassociated tasks in an existing Activity. Deletion of the entire Activity and its dependent tasks is covered by BR-014.

#### Existing activities

- The copied task set and data remain intact when configuration changes, including names, definitions, associations and staffing defaults, or is retired or removed.
- An unresolved BasedOn link is not itself a validation failure.
- Existing activities and tasks must remain readable, editable within operational permissions, validatable and publishable using copied data and original identities.
- Staffing adjustments and assignments are distinct from changing the task set.

#### Calendar and time

- Use Belgian local time (Europe/Brussels), including seasonal time offsets.
- EndDateTime must be strictly later than StartDateTime.
- Activities may overlap, span midnight or cross month boundaries, provided they are not duplicates.
- Only the local start date determines availability, daily assignment attribution and the month/year for counting working days (BR-006–BR-008).
- Assigning the same Volunteer to overlapping activities triggers a warning (BR-006).

#### Activity uniqueness

- The combination of the original ActivityDefinition identity (BasedOn), StartDateTime and EndDateTime must be unique across existing scheduled activities. Deleted activities no longer participate in this check (BR-014).
- Reject creation or rescheduling if another Activity has the same combination; exclude the Activity being edited from the comparison. This is a blocking constraint with no Coordinator override. A rejected operation must not leave new tasks or partially changed activity data.
- Use the retained original definition identity, not its copied Name, even if the source definition is renamed, retired or removed. Different staffing requirements or volunteer assignments do not distinguish duplicate activities.
- Multiple activities of the same type on one day, or at overlapping times, remain allowed when at least one of the three values differs.
- Enforce this constraint even when Coordinators make simultaneous changes; use database-level enforcement where supported. The physical implementation is deferred to technical design.

```mermaid
flowchart TD
    A["Coordinator schedules a new activity"] --> B{"Existing valid ActivityDefinition and associated task definitions?"}
    B -->|No| C["Does not satisfy creation rules"]
    B -->|Yes| D["Copy activity name and description"]
    D --> E["Create one specific task with Id per associated definition; copy task properties"]
    E --> F{"Exactly one specific task for every associated definition and no others?"}
    F -->|No| C
    F -->|Yes| G["Retain original BasedOn identities; apply remaining rules"]
    V["Validate or use an existing activity"] --> H{"Original definition reference resolves?"}
    H -->|Yes| I["Use copied operational data and retained original identities"]
    H -->|No| I
    I --> J["Apply operational validation without requiring current configuration match"]
    G --> K["Validate Belgian local start and end date/time"]
    J --> K
    K --> L{"EndDateTime strictly later than StartDateTime?"}
    L -->|No| M["Invalid activity time range"]
    L -->|Yes| N["Valid ordering; midnight and month crossing permitted"]
    N --> Q{"Another Activity with the same original BasedOn identity and start and end date/time?"}
    Q -->|Yes| R["Reject duplicate Activity"]
    Q -->|No| O["Activities may overlap; apply remaining validation rules"]
```

#### Examples and boundary cases

| Case | Expected outcome |
| --- | --- |
| New activity without an existing valid definition | Reject creation |
| Existing activity or task with removed source definition | Remains usable, editable and publishable subject to other rules; retain original identity |
| Activity contains zero tasks | Invalid task structure; draft handling TBD |
| End time equals or precedes start | Invalid |
| Start 31 Jan 2027, 22:00; end 1 Feb, 02:00 | Valid; check availability on 31 Jan and count one January working day |
| Distinct, non-duplicate activities overlap | Allowed; check volunteer overlap separately |
| Same activity definition and identical start and end date/time, even with different staffing | Reject creation or rescheduling |
| Same activity definition, same day, but different start or end date/time | Allowed, subject to other rules |
| Different activity definitions, identical start and end date/time | Allowed, subject to other rules |
| Edit an Activity without changing its own start and end date/time | Not a duplicate of itself |
| Reschedule to another Activity’s interval with the same original definition identity, even after source definition removal | Reject |
| Unassociated task, duplicated task type (even with different Id), missing task Id, omitted or removed associated task | Invalid |
| Same task type used once in each of two activities | Allowed |
| Three associated task definitions; exactly one specific task per definition | Valid structure |
| Administrator adds a fourth associated task definition | Existing activity retains three tasks; new activities contain four |
| Source task renamed, changed or removed | Copied task name, definition, requirement and assignments remain unchanged |

### BR-014 — Deletion of scheduled activities

**Applies to:** Activity, MannedActivityTask, assignments, Coordinator, Planning, PlanningPublication.  
**Sources:** User decision, R; DM-O17.

#### Authorisation and scope

- Only a user holding the Coordinator role may delete a scheduled Activity. Volunteer and Administrator roles alone do not grant this permission (BR-010).
- Any past, present or future Activity may be deleted, including one with assigned Volunteers and one included in a previously generated planning report.
- No prior unassignment or withdrawal of a planning report is required.

#### Deletion consequences

- Delete the Activity, all its associated MannedActivityTasks and all assignments to those tasks as one logical operation. No partial deletion or orphaned tasks or assignments may remain.
- Do not delete the Volunteers, their availability, eligibility or monthly commitments, the source configuration or any other Activity.
- The deleted Activity and its assignments no longer appear in current operational planning, validation, monthly assignment counts or newly generated planning reports.
- Recalculate affected Volunteers' monthly assigned working days using the remaining distinct Activity start dates (BR-008).
- Previously generated reports are snapshots and are not changed by deletion (BR-011).
- The physical deletion or archival mechanism remains a technical design decision. The activity must be logically absent from current planning.

```mermaid
flowchart TD
    A["Request to delete Activity"] --> B{"Coordinator role?"}
    B -->|No| C["Deny deletion"]
    B -->|Yes| D["Delete Activity, its tasks and their assignments together"]
    D --> E["Recalculate current planning and affected monthly counts"]
    E --> F["New reports reflect current planning; existing reports unchanged"]
```

#### Examples and boundary cases

| Case | Expected outcome |
| --- | --- |
| Coordinator deletes a future Activity without assignments | Delete Activity and all its specific tasks |
| Coordinator deletes an Activity with assigned Volunteers | Delete Activity, all its tasks and their assignments; preserve Volunteer records and preferences |
| Coordinator deletes a past Activity | Allowed; update affected monthly counts |
| Coordinator deletes an Activity included in a generated report | Allowed; new reports exclude it, previous downloaded reports are unchanged |
| Volunteer or Administrator without Coordinator role deletes an Activity | Denied |
| Same Volunteer has another assignment starting on the same date | Deletion removes only assignments for the selected Activity; the remaining date still counts as a working day |
| Coordinator schedules a replacement with the same definition and exact interval as a deleted Activity | Allowed if no existing Activity duplicates it and all creation rules are met |

## 3. Staffing and assignments

### BR-003 — Default and activity-specific staffing requirements

**Applies to:** ActivityTaskDefinition.NumberOfVolunteers, MannedActivityTask.NumberOfVolunteers.  
**Sources:** P, V, R; DM-O04, DM-O06, DM-O07.

#### Staffing values

| Property | Rule |
| --- | --- |
| Task-definition default | Single shared positive integer (default 1) across all activity types using the definition |
| Specific task requirement | Positive integer initially copied from the definition default |
| Actual staffing | Count of distinct assigned Volunteers (may be zero; BR-004) |

- Minimum required staffing is 1; zero, negative and fractional values are prohibited.
- No activity-type-specific default or association-level override.
- A Coordinator may adjust the specific task requirement at any time, including after publication, without changing the configured default.
- Any adjustment must leave the task free of overstaffing.
- Changes, retirement or removal of the source definition never overwrite existing copied or adjusted requirements.

```mermaid
flowchart TD
    A["ActivityTaskDefinition"] --> B{"Default is a positive integer?"}
    B -->|No| X["Invalid staffing requirement"]
    B -->|Yes| C["Single shared default"]
    C --> D["Copy default at task creation into MannedActivityTask required staffing"]
    U["Coordinator may adjust specific requirement at any time"] --> D
    D --> F{"Specific requirement is a positive integer?"}
    F -->|No| X
    F -->|Yes| G{"Assigned volunteers exceed new requirement?"}
    G -->|Yes| H["Overstaffing not permitted; staffing and assignments must be reconciled"]
    G -->|No| E["Valid staffing requirement; determine staffing coverage"]
```

#### Examples and boundary cases

| Case | Expected outcome |
| --- | --- |
| Task definition uses default | 1 required |
| Default 2 reused by two activity types | Both copy 2 initially |
| Coordinator adjusts specific staffing before or after publication | Allowed if positive integer and no overstaffing |
| Set required count to 0, negative or fractional | Reject |
| Required 3, assigned 3; reduce requirement to 2 | Reconcile assignments so resulting task is not overstaffed |
| Administrator changes default from 2 to 3 | New tasks copy 3; existing specific requirement remains unchanged unless Coordinator adjusts it |

### BR-004 — Staffing shortages and overstaffing

**Applies to:** Activity, MannedActivityTask, assigned Volunteers.  
**Sources:** V, R; DM-O06, DM-O11.

#### Staffing coverage

Compare the required count with the number of distinct assigned Volunteers.

- **Shortage:** actual staffing is lower than required. Show the difference in unfilled positions to the Coordinator.
- **Met:** actual staffing equals required staffing.
- **Overstaffed:** actual staffing exceeds required staffing; prohibited, including after lowering the requirement.
- A task may have zero assignments. Full coverage is a planning objective, subject to availability.
- Duplicate references do not fill additional positions; validate them separately (BR-006).
- Shortages never justify an ineligible assignment or overstaffing. They do not prevent reports (BR-011).

```mermaid
flowchart TD
    A["Review staffing for a specific task"] --> B{"Assigned volunteers fewer than required?"}
    B -->|Yes| C["Identify shortage and missing positions"]
    B -->|No| D["No shortage for this task"]
    D --> E{"Assigned volunteers exceed required?"}
    E -->|Yes| F["Invalid: overstaffing not permitted"]
    E -->|No| G["Required staffing met exactly"]
```

#### Examples and boundary cases

| Required | Assigned | Outcome |
| --- | --- | --- |
| 3 | 0 | Shortage of 3 |
| 3 | 2 distinct | Shortage of 1 |
| 3 | 3 distinct | Requirement met |
| 3 | 4 distinct | Prohibited: overstaffed by 1 |
| 3 | 2 distinct, one referenced twice | Shortage of 1 and duplicate warning |

### BR-005 — Only eligible volunteers can be assigned

**Applies to:** Volunteer.Tasks, MannedActivityTask.BasedOn, assignments.  
**Sources:** P, V, R; DM-O03, DM-O07.

#### Eligibility

- Eligibility means willingness and capability to perform a task type.
- Volunteers maintain their own eligible tasks; Coordinators may maintain them for any Volunteer. The Administrator role alone does not grant this permission.
- A Volunteer may have no eligible tasks, but cannot receive a new assignment until eligible for that task.

#### Assignment-time check

- A new assignment or change to the assigned Volunteer or task must match the task's original ActivityTaskDefinition identity against the Volunteer’s current Tasks.
- Reject an ineligible assignment without exception, even if a shortage exists.
- Later eligibility changes do not retroactively invalidate or remove existing assignments.
- Reassignment, including after removal and re-addition, requires a new eligibility check.
- Retain source identities when definitions are removed. Compare identities without requiring the definition to resolve; do not automatically remove eligibility references.

```mermaid
flowchart TD
    A["Create or change task assignment"] --> B{"Original task definition identity in volunteer's eligible Tasks now?"}
    B -->|Yes| C["Eligibility check passes"]
    B -->|No| D["Reject assignment"]
    C --> E["Apply remaining planning rules"]
```

#### Examples and boundary cases

| Case | Expected outcome |
| --- | --- |
| Volunteer eligible for Reception, assigned to Reception | Check passes; apply other rules |
| Volunteer eligible for Reception only, assigned to Grocery handling | Reject |
| Understaffed task with no eligible Volunteer, or Volunteer has no eligible tasks | Reject ineligible assignment; shortage stays visible |
| Reception eligibility removed after existing assignment | Existing assignment remains; new or re-added assignment requires current eligibility |
| Volunteer edits own eligibility or Coordinator edits another's | Allowed |
| Source definition removed; current eligible Tasks still contain original identity | Check passes by identity match |
| Source definition removed; current eligibility lacks original identity | Reject; unresolved definition is not a waiver |

### BR-006 — Single task per activity and daily assignment scope

**Applies to:** Volunteer, Activity, MannedActivityTask, VolunteerAvailabilityList.CalendarDates.  
**Sources:** P, V, R; DM-O02, DM-O06, DM-O08, DM-O09.

#### Assignment limits

- Aim for at most one task per Volunteer per Activity.
- Each registered available date indicates willingness to accept at most one assignment across activities starting that date.
- Use the Belgian-local start date, including for overnight activities.
- Avoid assigning the same Volunteer to distinct activities whose time intervals overlap, even with different start dates.
- Duplicate availability dates are not permitted and do not increase daily willingness (BR-007).

#### Validation

A **logical assignment** is one Volunteer assigned to one scheduled task (MannedActivityTask). Use the identities of the Volunteer and the scheduled task. Separate occurrences of the same task type retain separate identities.

1. Detect repeated references to the same Volunteer within each scheduled task. Issue one duplicate warning for each repeated combination, even if it occurs more than twice.
2. Use each logical assignment once for staffing (BR-004) and all remaining checks. Validation does not modify stored assignments. A duplicate alone causes no daily, multiple-task or overlap warning.
3. Check independently for multiple distinct tasks in one Activity, multiple logical assignments starting on the same Belgian-local date, and overlapping intervals of distinct Activities. The same person can trigger more than one category. Check availability (BR-007) and monthly commitments (BR-008) independently as well.
4. Count each distinct violation once in a total, even if it affects several assignments. For example, count a shared overlap once per Volunteer and unordered pair of Activities. See [UX-504](https://docs.google.com/document/d/1RhhpQnT_JAYYIpDLIhlgfMGt7DnISpXO/edit) for the category counts and [UX-505](https://docs.google.com/document/d/1tlN6n96e8bG0j1lZr2wG1pYcehbq05Sz/edit) Q505-1 for examples.

Apply the shared warning policy in chapter 1. Eligibility and overstaffing remain blocking.

```mermaid
flowchart TD
    A["Group references by Volunteer and scheduled task"] --> B{"Repeated references?"}
    B -->|Yes| C["Record one duplicate warning per repeated group"]
    B -->|No| D["Use one logical assignment per group"]
    C --> D
    D --> E["Check distinct tasks per Activity"]
    D --> F["Check distinct assignments per local start date"]
    D --> G["Check overlapping pairs of distinct Activities"]
    D --> H["Check availability and monthly commitments"]
    E --> I["Combine all warnings, including duplicates"]
    F --> I
    G --> I
    H --> I
    I --> J["Count each distinct violation once"]
```

#### Examples and boundary cases

| Case | Expected outcome |
| --- | --- |
| Assign Reception and Grocery handling in one opening, or driving and loading in one transport activity | Multiple-task and daily-limit warnings |
| Same Volunteer referenced two or more times in one task, with no other assignment that day | One duplicate warning, one filled position and no daily warning from the duplicate |
| Reception repeated twice plus Grocery handling in the same Activity | One duplicate, one multiple-task and one daily warning. No self-overlap. |
| Reception repeated twice plus overlapping transport starting the same day | One duplicate, one daily warning and one overlap warning |
| First assignment on available date | Assignment-limit check passes |
| Shop opening in morning and maintenance in afternoon, same date | Daily-limit warning even without overlap |
| Same date entered twice | Do not store duplicate; daily willingness remains one |
| Overnight activity starting 31 Jan and another activity starting 31 Jan | Daily-limit warning; also overlap warning if times overlap |
| Overnight activity starting 31 Jan overlaps another starting 1 Feb | Overlap warning despite different start dates |
| Second task ineligible or would overstaff | Block under BR-005 or BR-003/BR-004 |

## 4. Availability and commitments

### BR-007 — Volunteer availability is respected and violations identified

**Applies to:** VolunteerAvailabilityList.CalendarDates, Activity, assignments.  
**Sources:** P, V, R; DM-O02, DM-O08, DM-O10.

#### Availability registration

- Initialise each Volunteer’s availability list with no available dates.
- Store unique calendar dates for that Volunteer; each indicates willingness to accept one assignment starting that day.
- A missing date, including an empty list, means unavailable, not unrestricted.
- Volunteers maintain their own dates; Coordinators may maintain them for any Volunteer.
- Registration and withdrawal are permitted only for the current Belgian-local calendar date (Europe/Brussels) or a future date. Reject changes to a past date; existing registered past dates remain unchanged.
- Allow registration and withdrawal independently of whether activities are scheduled on the date. The same date restrictions apply to Coordinators acting on behalf of a Volunteer.
- Retain current availability and monthly limits, not a history of changes.

#### Availability validation

- Compare only the Belgian-local Activity start date with the current availability list.
- End and intervening dates do not require availability, even for overnight or cross-month activities.
- An unavailable start date generates a non-blocking warning.
- Revalidate current availability after edits; do not remove existing assignments. Apply chapter 1.

```mermaid
flowchart TD
    A["Create volunteer"] --> B["Initialise empty availability dates"]
    C["Register or withdraw available date"] --> P{"Date today or later in Europe/Brussels?"}
    P -->|No| Q["Reject change; retain existing availability"]
    P -->|Yes| R{"Register or withdraw?"}
    R -->|Register| D{"Date already listed for this volunteer?"}
    D -->|Yes| E["Do not store duplicate date"]
    D -->|No| F["Store date as available for one assignment"]
    R -->|Withdraw| S["Remove listed date; retain assignments"]
    G["Validate assignment against current availability"] --> H["Determine Belgian-local StartDateTime calendar date"]
    H --> J{"Start date is in volunteer's available dates?"}
    J -->|Yes| K["Date availability check passes"]
    J -->|No| L["Warn: Volunteer unavailable on start date"]
    L --> M["Coordinator reviews; warning does not block or remove assignment"]
    K --> N["Apply remaining planning rules"]
    M --> N
```

#### Examples and boundary cases

| Case | Expected outcome |
| --- | --- |
| New Volunteer | Empty availability list |
| Add the same future date twice | One unique entry |
| Register or withdraw today or a future date with no scheduled activities | Allowed |
| Register or withdraw a past date, including through Coordinator assistance | Reject; availability unchanged |
| Activity starts on registered date | Availability check passes; apply other rules |
| Start date not registered (or list empty) | Warn; do not block |
| Remove registered date today or later with existing assignment | On revalidation, warn and retain assignment; no prior-date history |
| Add previously unavailable date today or later with existing assignment | On revalidation, availability warning no longer applies |
| Activity 31 Jan–1 Feb; only 31 Jan available | Check passes |
| Same activity; only 1 Feb available | Warn: start date unavailable |

### BR-008 — Monthly commitment is a maximum number of working days

**Applies to:** VolunteerAvailabilityList.MaxPerMonth, Activity dates, assigned Volunteers.  
**Sources:** P, V, R; DM-O02, DM-O08, DM-O10.

#### Monthly maximum

- MaxPerMonth is a maximum per calendar month and year, not a minimum or target.
- Scheduling fewer days is permitted.
- Missing month/year entry = no limit.
- Explicit zero = no working days.

#### Working-day count and validation

- Count distinct Belgian-local Activity start dates for each Volunteer in the selected month/year.
- Multiple assignments starting on one date count as one working day; daily-limit warnings still apply independently.
- Cross-day or cross-month activities count once, in the start month/year only.
- Warn if assigned working days exceed the current defined maximum.
- Recalculate against current limits after edits. Retain assignments and current values, not change history. Apply chapter 1.

```mermaid
flowchart TD
    A["Validate Volunteer planning for a calendar month/year"] --> T["Count distinct Belgian-local Activity start dates in that month/year"]
    T --> B{"MaxPerMonth entry exists for this month/year?"}
    B -->|No| C["No monthly limit; monthly commitment check passes"]
    B -->|Yes| D{"Scheduled working days exceed current maximum (including zero)?"}
    D -->|Yes| E["Warn: monthly maximum exceeded"]
    E --> F["Coordinator reviews; warning does not block or remove assignments"]
    D -->|No| G["Monthly maximum check passes"]
```

#### Examples and boundary cases

| Case | Expected outcome |
| --- | --- |
| January maximum 4; 3 or 4 distinct assigned days | Pass |
| January maximum 4; 5 distinct days | Warn: exceeds maximum by 1 |
| January maximum 4; February maximum 2 | Use the limit for the relevant month/year |
| Activity starts 31 Jan 2027 and ends 1 Feb | One January working day, none in February for this activity |
| Three assignments start on 31 Jan for same Volunteer | One working day; daily-limit warnings still apply |
| No January entry | No monthly limit or monthly-maximum warning |
| Maximum 0; no assignments | Pass |
| Maximum 0; one or more distinct assigned days | Warn |
| Reduce maximum from 4 to 2 with 3 assigned days | Revalidate: exceeds by 1; retain assignments and current maximum only |
| Increase maximum to 3 with 3 assigned days | Revalidate: pass |
| Remove maximum while assignments exist | Revalidate: no limit; retain assignments |

## 5. Accounts and permissions

### BR-009 — Mandatory user accounts and assisted volunteer access

**Applies to:** Volunteer, Coordinator, Administrator, UserAccount, VolunteerAvailabilityList, assignments.  
**Sources:** V, R; DM-O01, DM-O12.

#### Account linkage

- Each person represented in the application has exactly one UserAccount, including Volunteers who do not use the application.
- Assignments reference the Volunteer entity linked to that person's account.
- Multiple roles share the same account (BR-010).
- Every account has a mandatory, unique, format-validated login email (BR-013).
- Other account provisioning, activation/deactivation and handling unused accounts are out of scope. Mandatory account linkage is unchanged.

#### Assisted volunteer access

- Volunteers can perform their permitted self-service functions.
- A Coordinator can perform volunteer functions for any Volunteer using the Coordinator’s own account:
  - Maintain availability, task eligibility and monthly commitments.
  - Consult current planning and assignments.
- Delegation is available even when a Volunteer personally uses the application.
- Direct application use is not a prerequisite for planning; both ways of working follow the same constraints.

```mermaid
flowchart TD
    A["Register or maintain a domain user"] --> B{"Exactly one UserAccount for that person?"}
    B -->|No| C["Mandatory account requirement not met; resolve account linkage"]
    B -->|Yes| V{"Person has Volunteer role?"}
    V -->|Yes| D{"Volunteer personally uses application?"}
    V -->|No| H["Apply assigned role permissions"]
    D -->|Yes| E["Volunteer can perform own functions; Coordinator may also assist"]
    D -->|No| F["Coordinator can perform functions on behalf of volunteer"]
    E --> G["Apply normal planning constraints"]
    F --> G
```

#### Examples and boundary cases

| Case | Expected outcome |
| --- | --- |
| New Volunteer will never log in | Link mandatory account; personal access not required |
| Volunteer does not use application | Coordinator registers availability, assigns tasks subject to rules, and communicates planning |
| Volunteer uses application | Own permitted functions available; Coordinator may still assist |
| Existing person gains another role | Use same account |

### BR-010 — Role-based permissions and configuration responsibilities

**Applies to:** UserAccount, Role, permissions, user profiles, configuration and planning actions.  
**Sources:** V, R; DM-O06, DM-O12.

#### Role model

- New accounts start without a role. An Administrator may remove the last assigned role without deleting the account. While no role is assigned, the application treats the user as blocked for login. Even with valid credentials, it rejects login and displays “Je hebt nog geen profiel. Neem contact op met de beheerder.” Assigning a role lifts this restriction.
- Each UserAccount has zero or more independent roles; no role is a prerequisite for another.
- A Coordinator can organise planning, assign Volunteers and act on their behalf without holding the Volunteer role or having a personal Volunteer profile.
- A Coordinator who is also a Volunteer uses the same account and follows ordinary volunteer assignment rules when participating.

#### Permissions

Every signed-in user can find every other non-anonymised account by full or partial displayed name and view all existing profiles read-only, regardless of either person’s roles. Include accounts without roles or profiles. Show names only in results and keep login emails private. Never list anonymised former users or allow anyone to open their profiles, even by direct link. Viewing a profile grants no account management or assistance permissions.

| Role | Main responsibilities and permissions |
| --- | --- |
| Volunteer | Maintain own availability, eligibility and monthly maximum; consult other Volunteers’ eligibility and monthly maximum; read full current planning, including all assignments |
| Coordinator | Perform volunteer functions on behalf of any Volunteer; maintain planning, delete scheduled activities (BR-014), assign/unassign Volunteers, adjust specific staffing at any time subject to BR-003/BR-004, and generate reports |
| Administrator | Manage accounts, roles, access rights and activity/task definitions, associations and staffing defaults |

- Volunteer planning access is read-only and does not depend on reports. Volunteer role does not grant assignment editing or Coordinator report generation.
- Coordinator may update planning, including deleting Activities (BR-014), after report generation.
- Coordinator and Volunteer roles do not grant permission to modify ActivityDefinition or ActivityTaskDefinition.
- Administrator role alone does not grant full operational planning access or volunteer eligibility management.
- No separate Volunteer permission to access Coordinator-generated downloadable reports applies.

#### Authorisation

- Use the action-level permission matrix in [users and roles](../02%20Users%20and%20roles/users-and-roles.md) (R).
- A blank cell means **No**: the permission is not granted by that role.
- Permissions are cumulative: No or blank in one role does not override an explicit grant from another assigned role.
- If no assigned role grants the requested action, including its scope, deny access.
- Volunteer self-service applies to the person's own Volunteer profile; Coordinator management applies to any Volunteer.
- Only confirmed profile fields may be accessed. Names may be visible in authorised contexts; email is owner-only, even for privileged roles and delegated actions (BR-013).
- Permissions never override mandatory business constraints.

```mermaid
flowchart TD
    A["User requests an action"] --> B["Evaluate permissions from all assigned roles"]
    B --> C{"Action explicitly authorised, including behalf-of scope?"}
    C -->|Yes| D["Apply business constraints for this action"]
    C -->|No| E["Deny access: no assigned role grants the permission"]
```

#### Examples and boundary cases

| Case | Expected outcome |
| --- | --- |
| Coordinator-only account assigns eligible Volunteer without overstaffing | Allowed; no personal Volunteer profile needed |
| Coordinator and Volunteer roles held together | Permissions combine on same account; ordinary planning rules apply when participating |
| Volunteer edits own eligibility or monthly maximum | Allowed |
| Volunteer views another Volunteer’s name, eligibility or monthly maximum | Allowed; no email or unconfirmed fields |
| Volunteer views full current planning after changes not yet reported | Allowed, read-only |
| Coordinator and Volunteer roles without Administrator role edit ActivityDefinition | Denied |
| Administrator-only account manages accounts or configuration | Granted, subject to release scope |
| Administrator-only account requests full operational planning | Denied |
| Coordinator assigns an ineligible Volunteer | Rejected by BR-005 |
| Coordinator changes specific staffing after publication | Allowed subject to positive-integer and no-overstaffing constraints |
| One role has blank/No, another assigned role explicitly grants permission | Grant, subject to scope and mandatory business constraints |

### BR-013 — User name and email uniqueness, login and privacy

**Applies to:** UserAccount, linked profiles, Name, Email, all user-facing access.  
**Sources:** P; DM-O15.

#### User name

- Plain-text Name must be unique across different people, independent of roles.
- The same logical Name is shared across a person's account and linked role profiles; this is not duplication.
- No additional name validation constraint is specified.

#### Login email

- Each account requires an Email, including accounts not personally used.
- Email must be unique across distinct accounts and format-validated.
- Reject missing, duplicate or invalid email values.
- Use email as the login identifier.

#### Privacy

- Email is visible only to its owner using their own account.
- No exception for Coordinators, Administrators or delegated actions.
- Do not expose another person's email through profiles, planning, reports, responses, downloads or account administration.
- Names may be visible in authorised planning/profile contexts. Other profile fields are limited to confirmed permissions.
- Email privacy is a mandatory access constraint, not a planning warning.

```mermaid
flowchart TD
    A["Create or update user details"] --> B{"Name duplicates another person's name?"}
    B -->|Yes| C["Reject duplicate user name"]
    B -->|No| D{"Email supplied?"}
    D -->|No| E["Reject missing email"]
    D -->|Yes| F{"Email format valid?"}
    F -->|No| G["Reject invalid email format"]
    F -->|Yes| H{"Email duplicates another account?"}
    H -->|Yes| M["Reject duplicate email"]
    H -->|No| N["User details pass validation"]
    I["Request to view person details"] --> J{"Requester is the same person?"}
    J -->|Yes| K["Own email may be visible"]
    J -->|No| L["Do not expose another person's email"]
```

#### Examples and boundary cases

| Case | Expected outcome |
| --- | --- |
| Register or rename person to another person's name | Reject duplicate name |
| One person holds multiple roles | Same logical Name and Email; no duplicate-person violation |
| Email missing, invalid or used by another account | Reject, including unused accounts |
| User logs in | Email identifies account |
| Owner views own email | Permitted |
| Coordinator or Administrator requests another user's email | Denied |
| Report covering other Volunteers is generated | Do not include their emails |
| Volunteer views another Volunteer’s name, eligibility and monthly maximum | Allowed; do not disclose email |

Identifier formats, physical representation, exact validation/comparison and authentication implementation, and general archive/deletion handling are deferred to technical design. Configuration name uniqueness and non-retroactive removal are covered by BR-001/BR-002; account lifecycle remains out of scope (BR-009).

## 6. Planning and reporting

### BR-011 — Coordinator planning report

**Applies to:** Planning, PlanningPublication, Coordinator, Activity.  
**Sources:** P, V, R; DM-O07, DM-O11, DM-O12.

#### Report generation

- In release one, publishing means generating a read-only, downloadable report of current operational planning.
- A Coordinator selects the report start and end dates.
- Generate the report even if staffing shortages or validation warnings remain.
- Use copied operational activity/task data and retained identities without requiring source configuration to exist.
- Each new report represents the current planning at generation time.
- The Coordinator may continue editing operational planning, including deleting Activities (BR-014), after a report is generated. Previously generated reports remain snapshots; newly generated reports exclude deleted Activities.

#### State and access

- Report generation is a reporting action, not an operational planning state transition.
- No persistent published/unpublished status, approval process or automatic notification is required.
- The report is not an operational planning editing interface.
- Volunteers can consult full current planning directly or through a Coordinator, independent of report generation.
- No separate in-application Volunteer report-access feature is required.

```mermaid
flowchart TD
    A["Coordinator maintains operational planning"] --> B["Choose report start date and end date"]
    B --> C["Generate report even if staffing shortages or validation warnings exist"]
    C --> D["Represent current planning for selected period"]
    D --> E["Read-only, downloadable planning report; content and format decided during development"]
    D --> F["Coordinator continues maintaining operational planning"]
    F --> B
```

#### Deferred report details

- Exact report content and format (development).
- Precise selection at date-range boundaries.
- Whether generated files are retained or only delivered at generation.
- How a Coordinator distributes downloaded reports.
- Automatic change notifications and report version history are not specified requirements.

#### Examples and boundary cases

| Case | Expected outcome |
| --- | --- |
| Coordinator selects report start/end dates | Generate read-only, downloadable current-state report |
| Planning changes after report | Subsequent report for same period reflects new planning |
| Original activity/task definition removed | Generate from copied data |
| Planning contains shortages or warnings | Report generation permitted |
| Volunteer consults full planning before or after report generation | View current operational planning, not a previously generated report |
| Attempt to edit report as operational planning | Edit operational planning instead |

### BR-012 — Manual planning and fair distribution

**Applies to:** Coordinator planning, assignments, Volunteer, MaxPerMonth, monthly assignment comparison.  
**Sources:** V, R; DM-O10, DM-O14.

#### Manual planning

- Coordinators manually prepare, validate and adjust activities and assignments.
- Guide compliant choices through the GUI; show staffing shortages and all applicable validation warnings.
- Apply the blocking constraints and shared warning policy from chapter 1.
- Automatic generation and optimisation of suggested monthly plans are deferred.

#### Fair distribution

- Fairness is a planning objective, not a strict first-release requirement.
- No mandatory fairness score, ranking, priority, algorithm, minimum commitment or fairness-specific warning/blocking rule.
- Manual choice is supported when several eligible Volunteers are available.

#### Monthly assignment comparison

Volunteers and Coordinators can consult the following for a selected Volunteer and calendar month/year:

- Assigned working days, calculated using BR-008 across all activity types.
- Current MaxPerMonth (or no limit).
- Difference between assigned days and maximum when a maximum exists.

This is informational; assigning fewer days is permitted, and existing monthly-maximum warnings remain unchanged. Detailed interaction and display are deferred to user stories.

```mermaid
flowchart TD
    A["Coordinator manually prepares planning"] --> B["Allocate volunteers to tasks"]
    B --> C["Check eligibility when creating or changing assignments; validate other planning constraints"]
    C --> D["Identify shortages and violations"]
    D --> E["Review and adjust planning"]
    P["Volunteer or Coordinator selects Volunteer and month/year"] --> Q["Compare current distinct assigned working days with MaxPerMonth"]
    Q --> R["Display comparison and difference where maximum exists"]
    E --> F["Publication process"]
```

#### Examples and boundary cases

| Case | Expected outcome |
| --- | --- |
| Coordinator manually prepares and validates plan | Show shortages and all applicable violations |
| Several eligible Volunteers available | Manual allocation, no mandatory fairness ranking |
| Maximum 4; 3 assigned working days | Show 1 day below maximum; no violation |
| Maximum 4; 5 assigned working days | Show 1 day above maximum; BR-008 warning |
| No maximum | Show assigned days and no limit; no numeric difference |
| Maximum 0; 1 assigned working day | Show 1 day above maximum; BR-008 warning |
| Automatic generation requested in release one | Deferred |

## 7. Open and deferred details

No remaining open domain-model items. The following details are explicitly deferred or unspecified:

- **Technical design:** Identifier formats, physical data representation, exact validation/comparison, authentication implementation and general archive/deletion handling; established configuration removal rules remain in effect.
- **Planning lifecycle:** Handling of drafts without tasks (BR-002); no additional lifecycle states or override mechanisms specified.
- **Reports:** Content, format, precise selection boundaries, retention and distribution (BR-011).
- **User stories:** Detailed monthly assignment comparison interaction and presentation (BR-012); create/reschedule Activity acceptance criteria and Dutch duplicate-activity feedback (BR-002); delete Activity interaction and acceptance criteria (BR-014).
- **Release scope:** Other account provisioning, activation/deactivation, unused-account handling, dedicated configuration GUI and automatic planning generation.
- No additional automatic notifications, scheduling algorithms, physical schema or migration rules are introduced.

## 8. Resolved domain model items

The original decision IDs remain traceable. Detailed requirements are consolidated under the referenced business rules.

| Decision | Topic | Business rules |
| --- | --- | --- |
| DM-O01 | Mandatory account, multiple roles, delegated volunteer functions; superseded Coordinator role prerequisite by DM-O12 | BR-009, BR-010 |
| DM-O02 | Empty initial availability, unique dates, one assignment per available date, no change history | BR-006–BR-008 |
| DM-O03 | Assignment-time eligibility, maintenance permissions, non-retroactive eligibility changes | BR-005 |
| DM-O04 | Reusable definitions, minimum one associated task definition per activity type, shared staffing default | BR-001–BR-003 |
| DM-O05 | Specific task Id; exactly one task per associated definition, no extras | BR-002 |
| DM-O06 | Positive requirements, no overstaffing, adjustable staffing, duplicate-reference warning | BR-003, BR-004, BR-006 |
| DM-O07 | Copy at creation; preserve operational data and source identities through configuration changes/removal | BR-001–BR-003, BR-005, BR-011 |
| DM-O08 | Belgian local time, strict end ordering, start-date attribution, cross-day activities | BR-002, BR-006–BR-008 |
| DM-O09 | Assignment-limit warnings, GUI guidance, blocking eligibility and overstaffing | BR-002–BR-006, BR-012 |
| DM-O10 | Availability and monthly-maximum warnings, current values, distinct start dates, absent vs zero maximum | BR-007, BR-008 |
| DM-O11 | Coordinator current-state report; shortages/warnings do not block report generation | BR-004, BR-011 |
| DM-O12 | Independent roles; permitted profile/current planning access; report download; account lifecycle out of scope; blank permission = No | BR-009–BR-011 |
| DM-O13 | Glossary alignment | [Domain glossary](../03%20Domain%20model%2C%20ontology%20and%20taxonomy/domain-glossary.md) |
| DM-O14 | Fairness objective and monthly assignment comparison | BR-012 |
| DM-O15 | Unique plain-text name; mandatory unique validated owner-only email; unique definition names; technical details deferred | BR-001, BR-002, BR-009, BR-010, BR-013 |
| DM-O16 | Activity uniqueness by retained original definition identity, start and end date/time; block duplicate creation or rescheduling | BR-002 |
| DM-O17 | Coordinator-only deletion of any scheduled Activity and all dependent tasks and assignments, including past, assigned and previously reported activities | BR-014, BR-010, BR-011 |
