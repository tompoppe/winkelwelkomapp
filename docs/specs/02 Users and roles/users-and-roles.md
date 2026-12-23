# Users and roles

Status:  Draft for discussion.

# 1\. User types

| User | Role. |
| :---- | :---- |
| Volunteer | A person performing tasks within scheduled activities, such as shop opening, goods transport and shop maintenance. |
| Coordinator | A person responsible for organising volunteer work and managing the planning of activities. |
| Administrator | A person responsible for managing user accounts, access rights and application configuration. |

## 1.1 Mandatory user accounts

Every Volunteer, Coordinator and Administrator must be linked to a UserAccount. Each person has exactly one UserAccount, even when they fulfil multiple roles. Every UserAccount requires a unique, format-validated email address used for login, including accounts that are not personally used. The same email applies logically across the person’s roles and is only visible to its owner. Identifier formats, physical representation and general archived/deleted record handling are deferred to technical design.

A volunteer who does not use or access the application still has a UserAccount. Direct use of the application by the volunteer is not required for inclusion in the planning. A Coordinator can carry out volunteer application functions on behalf of any Volunteer through the Coordinator's own UserAccount; the Coordinator does not log in as the other volunteer.

Other account provisioning and activation/deactivation, including technical handling and subsequent enabling of accounts not used by volunteers, are out of scope for now. The logical requirement for a UserAccount for every person remains.

## 1.2 Multiple roles

New accounts start without a role. An Administrator may remove the last assigned role without deleting the account. While no role is assigned, the application treats the user as blocked for login. Even with valid credentials, it rejects login and displays “Je hebt nog geen profiel. Neem contact op met de beheerder.” Assigning a role lifts this restriction.

A UserAccount has zero or more independent roles; no role requires another role. A Coordinator can assign Volunteers and perform Coordinator duties without holding the Volunteer role. A person who also holds the Volunteer role can participate in scheduled activities under the same applicable planning constraints as any other Volunteer. If a person holds both roles, they are on the same UserAccount. The Administrator role can also be combined with other roles.

Permissions are cumulative across assigned roles. The Dutch terminology for user types and roles is defined in the domain glossary.

# 2\. Responsibilities

## 2.1 Volunteer

- Communicate availability as unique calendar dates on which the Volunteer is willing to accept one assignment, directly through the application or via a coordinator.  
- Register and maintain their own eligible task types (the tasks they are willing and capable of performing).  
- Maintain their own monthly commitment, expressed as a maximum number of working days per month.  
- Consult other Volunteers’ profiles, including eligible task types and monthly maximums.  
- Consult the difference between a Volunteer’s currently assigned working days and MaxPerMonth for a selected calendar month/year. Details will be specified in user stories.  
- Consult the full current operational planning, including all Volunteers’ assignments, directly through the application or via a Coordinator.  
- Respect commitments and communicate absences.  
- Perform assigned tasks.

## 2.2 Coordinator

- Maintain the information required to plan volunteers.  
- Perform volunteer application functions on behalf of any Volunteer, using the Coordinator's own account, including registering and updating availability, maintaining task eligibility and monthly commitments, and consulting current planning and assignments.  
- If also holding the Volunteer role, participate in scheduled activities when assigned under the applicable planning constraints.  
- Organise scheduled activities based on configured ActivityDefinitions, using Belgian local time and an end date/time strictly later than the start. Non-duplicate activities may overlap and can span midnight or a month boundary. Reject creation or rescheduling of an activity that duplicates another activity’s original definition identity and start and end date/time (BR-002). Use only the start date for availability and daily assignment attribution; a cross-day activity counts as one working day in its start month/year.  
- Prepare and maintain the monthly planning.  
- Delete any scheduled Activity, past or future, including after report generation and when Volunteers are assigned; its specific tasks and assignments are deleted with it (BR-014).  
- Assign volunteers to MannedActivityTasks.  
- Adjust activity-specific required staffing at any time, including after publication; values must be positive integers and must not leave a task overstaffed.  
- Ensure that required tasks are sufficiently staffed without overstaffing.  
- Maintain task eligibility on behalf of any Volunteer and respect the volunteer's current eligibility when making or changing an assignment, as well as respecting availability and monthly commitments.  
- Identify staffing shortages, planning violations and validation warnings for duplicate Volunteer references within a specific task. Review and resolve non-blocking warnings for multiple tasks in one activity, multiple assignments on the same start date and overlapping assignments for the same Volunteer.  
- Aim for fair distribution of assignments; no strict fairness requirement for now. Consult the monthly assignment comparison for a Volunteer to support planning decisions.  
- Generate the planning report representing current planning for a selected start and end date, even if staffing shortages or validation warnings exist.  
- Update operational planning after report generation; a new report represents the current state. Report content and format will be decided during development.

These responsibilities apply to all configured activity types.

The first release supports manual planning, with GUI design guiding Coordinators toward compliant assignments and application-based validation identifying all applicable violations. Assignment-limit warnings do not prevent assignment or automatically remove an assignment; the Coordinator is responsible for resolution.

## 2.3 Administrator

- Manage user accounts (responsibility; other provisioning and activation/deactivation workflows are out of scope for now).  
- Assign and maintain user roles.  
- Manage application access rights.  
- Configure ActivityDefinitions.  
- Configure ActivityTaskDefinitions.  
- Configure the relationships between activity definitions and reusable task definitions, ensuring that every ActivityDefinition references at least one ActivityTaskDefinition.  
- Configure the single positive integer default required number of volunteers for each task definition, shared across activity types that reuse that definition.  
- Ensure the integrity of application configuration.

In the first release, configuration of activities, task definitions and staffing requirements is performed directly in the database. No dedicated graphical configuration interfaces are required for these capabilities in the first release.

# 3\. Permissions

# 3.1 Permission matrix

Legend:

- **Yes:** Permission granted by the role.
- **No or blank:** Permission not granted by the role.
- **Via Volunteer role:** Personal Volunteer self-service is granted by the Volunteer role, not by the Coordinator role alone.
- **Not applicable:** Not an application feature for that role.

The legend applies to permission rows, not category headings.

Every signed-in user can find every other non-anonymised account by full or partial displayed name and view all existing profiles read-only, regardless of either person’s roles. Include accounts without roles or profiles. Show names only in results and keep login emails private. Never list anonymised former users or allow anyone to open their profiles, even by direct link. Viewing a profile grants no account management or assistance permissions.

Permissions granted by multiple roles are cumulative under the role-based access-control model. No or blank in one role does not override a permission granted by another assigned role. Access is denied unless at least one assigned role grants the requested permission, subject to mandatory constraints such as email privacy. Roles are independent. Volunteer-specific self-service actions apply to the person's Volunteer profile only if they hold that role; a Coordinator-only account retains Coordinator permissions to assign and manage Volunteers, including acting on their behalf. The Coordinator role additionally grants authority to act on behalf of any Volunteer for volunteer application functions; this is not authority to assume that Volunteer’s identity or bypass restrictions on user-account administration.

| Permission | Volunteer | Coordinator | Administrator |
| :---- | :---- | :---- | :---- |
| Profile and availability |  |  |  |
| View own Volunteer profile (at least name, eligibility and monthly maximum) | Yes | Via Volunteer role |  |
| View own user email | Yes | Yes | Yes |
| View another user's email | No | No | No |
| Search all other non-anonymised accounts by full or partial name, including users without a role or profile (names only) | Yes | Yes | Yes |
| View all non-anonymised users’ profiles read-only (name, plus eligibility and monthly maximum where applicable) | Yes | Yes | Yes |
| View relevant scheduled activities | Yes | Yes |  |
| Update own availability | Yes | Via Volunteer role |  |
| Edit own eligible tasks | Yes | Via Volunteer role |  |
| Maintain own monthly maximum | Yes | Via Volunteer role |  |
| View monthly assignment comparison for a Volunteer (current assigned working days versus MaxPerMonth) | Yes | Yes |  |
| View own current assignments | Yes | Via Volunteer role |  |
| Volunteer management |  | Yes |  |
| View all volunteer records |  | Yes |  |
| Create and maintain volunteer records |  | Yes |  |
| Perform volunteer application functions on behalf of any volunteer |  | Yes |  |
| Manage availability on behalf of volunteers |  | Yes |  |
| Consult current assignments on behalf of any volunteer |  | Yes |  |
| Maintain volunteer task eligibility |  | Yes |  |
| Maintain monthly commitments for any Volunteer |  | Yes |  |
| Activity planning |  | Yes |  |
| View other volunteers' assignments | Yes (full current planning) | Yes (operational planning) |  |
| View full current operational planning (read-only) | Yes | Yes |  |
| Manage scheduled activities |  | Yes |  |
| Delete scheduled activities (including past, assigned or previously reported activities) | No | Yes | No |
| Adjust activity-specific required staffing at any time |  | Yes |  |
| Assign and unassign volunteers |  | Yes |  |
| Review staffing shortages |  | Yes |  |
| Review planning constraint violations |  | Yes |  |
| Generate planning report (publish planning) |  | Yes |  |
| Download generated report | Not applicable | Yes (Coordinator generates the file) |  |
| Modify operational planning after report generation |  | Yes |  |
| Administration and configuration |  |  | Yes |
| Manage user accounts |  |  | Yes (other provisioning/activation workflows out of scope for now) |
| Assign user roles |  |  | Yes |
| Configure ActivityDefinitions |  |  | Yes |
| Configure ActivityTaskDefinitions |  |  | Yes |
| Configure default staffing requirements |  |  | Yes |
|  |  |  |  |

&nbsp;

Important considerations

* Permissions are cumulative when a user has multiple roles.  
* Every volunteer has a UserAccount, even if they never use the application.  
* Name is a unique plain-text person name across all user types; one person with several roles shares the same name.  
* Email addresses are mandatory, unique across users, format-validated, used for login and visible only to their owner. Coordinator and Administrator permissions, including delegated volunteer management, do not allow viewing another user's email; emails must not appear in planning views or downloads accessible to another user.  
* A Coordinator may hold the Coordinator role independently of the Volunteer role and can assign Volunteers and perform volunteer functions on behalf of any Volunteer. If also holding the Volunteer role, they use the same account for both roles.  
* In the first release, administrators configure activity and task definitions directly in the database, without a dedicated GUI.

## 3.2 Planning permissions and constraints

Permission to manage scheduled activities, assign volunteers or adjust activity-specific staffing does not authorise a coordinator to bypass mandatory planning constraints. Duplicate activity creation or rescheduling is prohibited, without override (BR-002). Overstaffing is not permitted. Repeated references to the same Volunteer within a task trigger a validation warning and do not represent additional staffing.

A Volunteer may only be assigned to tasks for which they are registered as eligible at the moment the assignment is made. A Volunteer can maintain their own eligible tasks; a Coordinator can maintain eligible tasks for any Volunteer. Later eligibility edits do not invalidate existing assignments; making or changing an assignment requires a new check against the current list. A Volunteer should perform at most one task during any Activity, including shop openings. Each registered availability date indicates willingness to accept at most one assignment across activities starting on that Belgian-local date. A Volunteer should not be assigned to overlapping activities, even when their start dates differ. Each violation of these three rules generates a non-blocking validation warning; the Coordinator reviews and resolves it. Eligibility at assignment time and the prohibition on overstaffing remain blocking. Monthly commitments represent maximum working days, not minimum requirements or targets. A missing MaxPerMonth entry means no monthly limit for that month/year; an explicit zero means no working days. Count distinct Belgian-local Activity start dates per Volunteer and month/year, including when multiple assignments start on the same date. Unavailable start dates and exceeded monthly commitments generate non-blocking validation warnings. Subsequent validation checks current availability and monthly limits after changes without automatically removing existing assignments. The Coordinator reviews and resolves the warnings. Staffing shortages remain visible; staffing shortages and validation warnings do not prevent the Coordinator generating a planning report.

## 3.3 Configuration versus operational planning

Administrators define which activity types and task types are supported by the application. Coordinators use this configuration to schedule activities and allocate volunteers to their tasks. At creation, a scheduled activity must contain exactly one specific task for every task definition associated with its ActivityDefinition, and no others. Each specific task has its own Id. Coordinators must not omit, individually remove or duplicate associated tasks or add unassociated tasks when planning an activity. Deleting the entire Activity deletes all its specific tasks and assignments (BR-014). The Coordinator role does not grant permission to modify the underlying ActivityDefinitions or ActivityTaskDefinitions. Scheduling copies the activity name and description, task names, definitions and initial staffing from configuration. Administrators may change, retire or remove configuration without changing existing operational records, assignments, eligibility references or publications. Coordinators must be able to continue using existing activities with copied data even if the original BasedOn references no longer resolve.

The Administrator configures the shared default staffing requirement for each ActivityTaskDefinition. The initial specific staffing requirement is copied from the shared default at creation. A Coordinator may adjust activity-specific required staffing at any time, including after publication, without changing that default. Later changes to configuration do not overwrite existing specific requirements. Both requirements must be positive integers (minimum 1), and the number of distinct assigned volunteers must not exceed the specific requirement.

# 4\. Relationship between users, roles and permissions

Role-Based Access Control (RBAC) is the approach for managing application access.

```mermaid
---
config:
  flowchart:
    useMaxWidth: false
    fontSize: 18
---

flowchart TD
    U[User account]

    V[Volunteer role]
    C[Coordinator role]
    A[Administrator role]

    U -->|may have role| V
    U -->|may have role| C
    U -->|may have role| A

    V --> VP[Register availability]
    V --> VE[Maintain own eligibility and monthly maximum]
    U --> VV[When signed in, view all non-anonymised profiles]
    V --> VA[View full current planning and assignments]

    C --> CA[Manage and delete activities]
    C --> CV[Perform volunteer functions on behalf of any volunteer]
    C --> CT[Assign volunteers to tasks]
    C --> CP[Generate planning report and update operational planning]

    A --> AU[Manage user accounts and roles]
    A --> AC[Manage activity and task configuration]
```

&nbsp;

# 5\. Relationship with the domain model

The responsibilities of the different user types are related to the domain entities as follows. The UserAccount represents one person and is linked to their applicable user types. A Coordinator is linked to the Coordinator profile and optionally a Volunteer profile if the person also has the Volunteer role. Both profiles, if present, use the same account. The profile links are conceptual and do not prescribe how they must be stored.

| Domain entity | Description | Responsible role |
| :---- | :---- | :---- |
| `UserAccount` | Mandatory account representing one person, with zero or more roles. | Administrator (account and access management) |
| `Volunteer` | Person performing volunteer work, linked to one UserAccount. | Volunteer / Coordinator |
| `Coordinator` | Person organising volunteer work,linked to one UserAccount | Administrator (account and access management) |
| `Administrator` | Person administering the application,linked to one UserAccount | Administrator (account and access management) |
| `ActivityDefinition` | Configurable definition of an activity type. | Administrator |
| `ActivityTaskDefinition` | Configurable definition of a task and its default staffing requirement. | Administrator |
| `Activity` | A scheduled occurrence created from an ActivityDefinition, with copied name and description and a retained original source identity. | Coordinator |
| `MannedActivityTask` | An individually identified specific task within an Activity, created once per associated task type with copied task name, definition and initial staffing, retaining its original source identity even if the definition is removed. | Coordinator |

**Note:** Assignments reference the `Volunteer` domain entity. Every Volunteer is linked to a UserAccount, whether or not they personally use the application.

```mermaid
---
config:
  flowchart:
    useMaxWidth: false
    fontSize: 18
---

flowchart LR
    ADM["Administrator"]
    COR["Coordinator"]
    VOL["Volunteer"]
    AD["ActivityDefinition"]
    ATD["ActivityTaskDefinition"]
    ACT["Activity"]
    MAT["MannedActivityTask"]

    ADM -->|"configures"| AD
    ADM -->|"configures"| ATD
    AD -->|"includes"| ATD
    COR -->|"schedules"| ACT
    ACT -.->|"original source; may be unresolved"| AD
    ACT -->|"contains"| MAT
    MAT -.->|"original source; may be unresolved"| ATD
    COR -->|"assigns volunteers"| MAT
    COR -->|"acts on behalf of any"| VOL
    MAT -->|"references assigned volunteers"| VOL
    
    
    
    
```

&nbsp;

A Coordinator who also holds the Volunteer role may be assigned to a MannedActivityTask through their Volunteer profile, using the same account and subject to the same planning constraints. A Coordinator-only user can assign Volunteers without being personally assignable as a Volunteer.

# 6\. Open questions and domain model gaps

DM-O01 establishes one UserAccount per person. DM-O12 supersedes the earlier mandatory Volunteer role for Coordinators and confirms self-service and profile visibility for eligibility and monthly maximum. Other account provisioning and activation/deactivation are out of scope for now. DM-O12 also confirms that Volunteers may view all current planning and assignments. A report is a downloadable file generated by a Coordinator; separate Volunteer report access is not applicable. DM-O12 is resolved; blank permission cells mean No (permission not granted by that role). No additional profile fields or permissions are inferred. DM-O15 is also resolved: every account requires a unique, format-validated, owner-only email for login. Identifier formats, physical data representation and general archive/deletion handling are deferred to technical design.

&nbsp;