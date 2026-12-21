# Product vision

**Status:** Draft for discussion

## 1. Purpose

Winkel Welkom is a social grocery shop that relies on volunteers. The application helps ensure that every scheduled activity has enough volunteers to cover its required tasks.

### Goals

- Reduce the time and effort needed to prepare the planning.
- Identify staffing shortages and planning errors early.
- Respect volunteers' availability, skills and commitments.
- Make the current planning accessible and transparent.
- Include volunteers who do not use the application themselves.

## 2. Users

### Volunteers

- Register available dates, eligible tasks and monthly commitments.
- Consult their assignments and the full current planning, including other volunteers' assignments.
- Consult other volunteers' task eligibility and monthly maximums.

### Coordinators

- Prepare, validate and adjust the planning.
- Assign volunteers to activities and identify staffing shortages.
- Perform volunteer functions on behalf of any volunteer using their own account.
- Generate planning reports and aim for a fair distribution of assignments.

### Administrators

- Manage user accounts and access rights.
- Configure activity types, task types, their associations and staffing defaults.

### Accounts and privacy

- Every person has exactly one account, including volunteers who never use the application.
- Roles are independent and can be combined; a Coordinator need not be a Volunteer.
- Each person has a unique name and a mandatory, unique, format-validated email address used for login. Email is private to its owner, regardless of other users’ roles.

Account and permission details are defined in the [users and roles specification](../02%20Users%20and%20roles/users-and-roles.md).

## 3. Activities and tasks

### Generic activity model

- An **activity type** defines a category of volunteer work.
- A **task type** defines a category of work a volunteer can perform.
- An **activity** is a scheduled occurrence of an activity type, with specific tasks and required staffing for each task.
- All activity types use the same availability, eligibility and assignment mechanisms.

### Shop opening

A scheduled session during which volunteers run the shop.

- Example tasks: reception and grocery handling.

### Goods transport

A scheduled session to collect and bring goods to the shop.

- Example tasks: driving, loading and unloading.
- Can be scheduled independently of shop openings.

### Shop maintenance

A scheduled session to maintain the shop.

- Example tasks: cleaning floors and shelves.
- Can be scheduled independently of shop openings.

### Configuration

- Activity types, task types and their associations are configurable, not hard-coded.
- Task types can be reused across activity types, with one shared staffing default per task type.
- Each activity type has at least one task; scheduled activities contain exactly the configured task set at creation.
- Coordinators may adjust activity-specific staffing requirements without changing the shared default.
- Configuration changes do not rewrite existing activities, tasks, eligibility references or published data.
- In the first release, Administrators maintain configuration directly in the database; no dedicated configuration GUI is included.

See the [domain model](../03%20Domain%20model%2C%20ontology%20and%20taxonomy/domain-model.md) for precise relationships and the configuration lifecycle.

## 4. Volunteer planning

### Availability

- Volunteers indicate the dates on which they are willing to work.
- Each registered date indicates willingness to accept one assignment that day across all activity types.
- Coordinators can register and update availability on behalf of volunteers.

### Task eligibility

- Eligible tasks are tasks the volunteer is both willing and capable of performing.
- Volunteers maintain their own eligibility; Coordinators may do so for any volunteer.
- A new or changed assignment must match registered eligibility at the time of assignment. Later changes do not invalidate existing assignments.

### Monthly commitments

- A monthly commitment is the maximum number of working days in a selected month and year, not a target or minimum.
- No maximum means no limit; zero means no working days.
- Working days are counted as distinct Belgian-local activity start dates.
- Volunteers and Coordinators can compare a volunteer's assigned days with their monthly maximum, including the difference when a maximum exists.
- Fair distribution is a planning objective, not a strict constraint or algorithm.

### Scheduling

- Coordinators manually schedule activities and allocate volunteers to tasks.
- Coordinators may delete any scheduled activity, including past activities and activities with assigned volunteers or included in a previous planning report. Its tasks and assignments are deleted as well.
- Activities may overlap or span midnight and month boundaries, provided they are not duplicates. Multiple occurrences of the same activity type may be scheduled on the same day.
- The Belgian-local start date determines availability, daily assignment attribution and the month/year for counting working days.
- The interface guides Coordinators toward compliant choices.

### Validation

**Blocking constraints**

- Assign only eligible volunteers to new or changed assignments.
- Never exceed a task's required staffing.
- Prevent creating or rescheduling an activity when another has the same original activity type and identical start and end date/time.

**Non-blocking warnings**

- More than one task per volunteer in the same activity.
- More than one assignment starting on the same calendar date.
- Overlapping activities assigned to the same volunteer.
- Assignments on unavailable dates or above the monthly maximum.
- Duplicate references to a volunteer on the same task.

All applicable warnings must be visible and reviewed by the Coordinator. Changes to availability or monthly limits are considered at the next validation; warnings do not prevent or automatically remove assignments.

Understaffed and unfilled tasks must be visible. Duplicate references do not count as additional staffing. Detailed rules are defined in the [business rules specification](../04%20Business%20rules/business-rules.md).

## 5. Planning visibility and publication

### Current planning

- Volunteers and Coordinators can view the full current operational planning.
- Volunteers have read-only planning access, independent of report generation.
- Coordinators can update the planning at any time, including deleting activities; previously generated planning reports are unchanged.

### Planning reports

- A Coordinator can generate a read-only, downloadable report of current planning for a selected start and end date.
- Reports may be generated despite shortages or validation warnings.
- Each new report reflects the current planning at generation time.
- Report generation is not a separate publication status or workflow; no separate Volunteer report-access feature is required.
- Report format, exact content and retention remain to be decided.
- Automatic change tracking and individual change communication are not required at present.

## 6. Success measures

These are proposed targets for discussion, not agreed release criteria. Baselines and final targets should be agreed before release.

| Objective | Proposed target | When |
| --- | --- | --- |
| Reliable staffing | 100% of required positions filled, subject to availability | By each activity |
| Early shortage detection | 100% of shortages visible | First monthly planning review |
| Reduced planning effort | 50% less coordinator planning time | After three months of use |
| Respect monthly commitments | 100% of volunteers within their limit or flagged | Each monthly review |
| Respect task eligibility | 100% of new or changed assignments eligible | Each assignment |
| Single-task assignments | Aim for 100% compliance; all violations flagged | Planning and validation |
| Inclusive availability | 100% of active volunteers can register dates directly or via a Coordinator | First release |
| Configurable activities and tasks | All supported types and staffing defaults configurable without code changes | First release |
| Planning accessibility | 100% of active volunteers using the application can consult the current planning | First release |

## 7. Release scope

### First release

- Dutch-language web application for non-technical volunteers and coordinators; specifications remain in English.
- Volunteer profiles, eligible tasks, availability and monthly commitments.
- Monthly assignment comparison and delegated volunteer functions.
- Database-backed activity and task configuration.
- Manual planning, staffing management, validation and shortage visibility.
- Online planning access and downloadable planning reports.
- Mandatory accounts with independent, combinable roles.

### Deferred

- Automatic generation and optimisation of suggested monthly plans (important future requirement; manual planning remains supported).
- Dedicated administration GUI for activity and task configuration.
- Account provisioning, activation/deactivation and handling unused accounts.
- Potential enhancements:
  - Automated reminders, notifications and individual change communication.
  - Volunteer-driven assignment swaps.
  - Advanced reporting and historical analysis.
  - Additional shop-management activities beyond volunteer planning, once requirements are identified.

### Excluded

- Data migration: no existing spreadsheet data needs to be migrated.

## 8. Open questions

None at present. Detailed business rules, report design and interaction details are addressed in the companion specifications and future user stories.
