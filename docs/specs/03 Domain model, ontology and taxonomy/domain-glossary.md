# Domain glossary

## Purpose

This glossary establishes the authoritative mapping between English domain terminology used in specifications and implementation and Dutch (Belgium, `nl-BE`) terminology used in the application. It aligns with the [domain model, ontology and taxonomy](domain-model.md) and applies to all configured activity types, not just shop openings.

## Terminology

### People and access management

| English domain concept | Dutch UI label | Definition |
| --- | --- | --- |
| Volunteer (Volunteer worker) | Vrijwilliger | A person performing tasks in scheduled activities. Every volunteer has one UserAccount, even if they do not personally use the application. |
| Coordinator (Planning coordinator) | Coördinator | Person who organises volunteer work and manages operational planning. A Coordinator can assign Volunteers and act on behalf of any Volunteer using their own UserAccount without holding the Volunteer role. Only a person with the Volunteer role/profile can participate as a Volunteer. |
| Administrator (Application administrator) | Beheerder | A person responsible for managing user accounts, access rights and application configuration. |
| UserAccount (User account) | Gebruikersaccount | The mandatory account of one person, linked to the applicable user types and holding zero or more roles. Login is blocked whenever the account has no assigned role. Has one mandatory, unique, format-validated Email used to log in. Required even if the person does not personally use the application. |
| User type (User classification) | Gebruikerstype | Classification of a person as Volunteer, Coordinator or Administrator. One person can have multiple user types linked to the same account. |
| User-type profile | Gebruikersprofiel | The domain information associated with a particular user type, linked to the person's single UserAccount. This is a conceptual link, not a prescribed separate record. |
| Role | Rol | An access-control classification granting permissions. A person may hold multiple roles on one account. |
| Volunteer role | Vrijwilligersrol | Independent role granting the specified Volunteer permissions, including maintaining own eligibility and monthly maximum and viewing those fields in other Volunteers’ profiles. |
| Coordinator role | Coördinatorrol | The independent role granting the specified Coordinator permissions, including assigning Volunteers. The Volunteer role is optional and may be combined on the same account. |
| Administrator role | Beheerdersrol | The role granting the specified administrator permissions. |
| Permission (Access right) | Toegangsrecht | An allowed application action granted by a role. |
| User access | Gebruikerstoegang | Access to the application and its authorised actions. |
| Access management | Toegangsbeheer | Management of user accounts, roles and permissions. |
| Acting on behalf of a volunteer (Delegated volunteer functions) | Handelen namens een vrijwilliger | A Coordinator executes volunteer application functions on behalf of any Volunteer using the Coordinator's own UserAccount, without assuming the volunteer's identity. |

### Activities, configuration and tasks

| English domain concept | Dutch UI label | Definition |
| --- | --- | --- |
| Configuration | Configuratie | Stored definitions, task associations and staffing defaults used for operational planning. |
| ActivityDefinition (Activity type) | Activiteitstype | An Administrator-configured activity type with at least one associated task definition. The associated list defines the complete mandatory set of task types at creation of new scheduled activities, each occurring exactly once. Changes to the configuration do not alter existing activities. |
| ActivityTaskDefinition (Task type) | Taaktype | A configurable, reusable task type that can be associated with multiple activity types and has one shared default required staffing count. |
| Activity (Scheduled activity, Session) | Activiteit | A scheduled occurrence created from an ActivityDefinition, with copied name and description and a start and end date/time; it remains usable when the original definition is removed. The combination of original definition identity, start and end date/time must be unique among existing activities. A Coordinator may delete any Activity and its dependent tasks and assignments (BR-014). |
| Delete activity (Activity deletion) | Activiteit verwijderen | Coordinator-only removal of a scheduled Activity, all its specific tasks and their assignments from operational planning, regardless of date, assigned Volunteers or earlier reports (BR-014). |
| Duplicate activity | Dubbele activiteit | A distinct Activity with the same original ActivityDefinition identity (BasedOn), StartDateTime and EndDateTime as another Activity. Creation or rescheduling of a duplicate is prohibited, regardless of staffing or assignments (BR-002). |
| Task | Taak | Work that must be performed by a volunteer within an activity. |
| MannedActivityTask (Task within an activity, Activity task, Specific task) | Activiteitstaak | An individually identified specific task within a scheduled Activity, created exactly once per associated task definition at activity creation. Its name, definition and initial required staffing are copied. It may still be unfilled and remains usable if its source definition is removed. |
| OpeningSession (Opening session, Shop opening session) | Openingsmoment | A scheduled Activity of the shop-opening type, during which the shop is open. It is not a separate entity type in the generic model. |
| Default staffing requirement | Standaardbezetting | The single configurable positive integer number of volunteers required for a task type, shared by every activity type using that task definition; default 1. |
| Required staffing (StaffingRequirement, Staffing requirement) | Vereiste bezetting | The positive integer number of volunteers required for a specific task in a scheduled activity, adjustable by a Coordinator at any time. |
| Actual staffing (Assigned volunteer count) | Toegewezen bezetting | The number of distinct volunteers actually assigned to a specific task, which may be zero but must not exceed the required count. |
| Staffing shortage (Understaffing, Unfilled positions) | Bezettingstekort | The shortfall when the assigned volunteer count is below the required staffing. |
| Overstaffing (Excess staffing) | Overbezetting | More distinct volunteers assigned to a task than required; not permitted. |
| Duplicate volunteer reference (Duplicate assignment reference) | Dubbele vrijwilligersverwijzing | More than one reference to the same Volunteer within a specific task; must generate a validation warning and does not represent additional staffing. |
| Validation warning | Validatiewaarschuwing | A validation result identifying a condition for the Coordinator's attention, such as a duplicate volunteer reference or an assignment-limit violation; does not itself block assignment. The Coordinator reviews and resolves the warning. |

### Volunteer availability, eligibility and planning

| English domain concept | Dutch UI label | Definition |
| --- | --- | --- |
| Task eligibility | Taakgeschiktheid | The volunteer is both willing and capable of performing the defined task type. The current eligibility list is maintained by the volunteer or a coordinator and checked at assignment time; subsequent changes do not invalidate existing assignments. |
| Eligible task (Eligible task type) | Geschikte taak | A task type currently registered as one the volunteer is willing and capable of performing; a new or changed assignment must match current eligibility. |
| TaskPreference (Task preference) | Taakvoorkeur | A volunteer's preference for a task. Legacy terminology: the current domain model registers eligibility, not a separate ranking of task preferences. |
| VolunteerAvailabilityList (Volunteer availability list) | Beschikbaarheidslijst | The current availability information for one volunteer, logically present from creation with no dates initially. Includes unique available dates and current monthly maximum working days; no history of changes is retained. |
| Availability | Beschikbaarheid | An indication of the distinct calendar days on which a volunteer is willing to accept at most one assignment across activities. Initially no dates are registered. |
| Calendar date | Kalenderdatum | A date in the calendar, without a time-of-day component. |
| Available day (Available calendar date) | Beschikbare dag | A unique registered calendar date on which a volunteer indicates willingness to accept at most one assignment across activities. |
| Working day (Scheduled working day) | Werkdag | A distinct Belgian-local calendar date on which at least one Activity assigned to a Volunteer starts. Multiple assignments starting on the same date count as a single working day in the relevant calendar month/year. |
| Belgian local time (Belgium time zone) | Belgische lokale tijd | Time zone Europe/Brussels, including the applicable seasonal time offset, used for activity times and calendar attribution. |
| Cross-day activity (Overnight activity) | Activiteit over meerdere dagen | Activity starting and ending on different Belgian calendar dates; can span a month boundary. Only its start date determines availability and daily assignment attribution, and it counts as one working day in the start month/year. |
| MonthlyCommitment (Monthly commitment) | Maandelijks engagement | Maximum number of working days a Volunteer is willing to be assigned in a specific calendar month and year; not a minimum or a target. Count distinct Belgian-local Activity start dates per Volunteer; an absent monthly maximum means no limit, and zero means no working days. |
| Monthly maximum working days | Maximaal aantal werkdagen per maand | The maximum expressed by the monthly commitment. |
| Availability violation (Unavailable-volunteer violation) | Toewijzing op een niet-beschikbare dag | Assignment on a Belgian-local start date not included in the Volunteer’s current available dates; generates a non-blocking validation warning. |
| Monthly commitment violation (Monthly maximum exceedance) | Overschrijding van het maandelijks engagement | The number of distinct assigned working days in a month/year exceeds the Volunteer’s defined current monthly maximum; generates a non-blocking validation warning. |
| MonthLimit | Maandlimiet | The pair of a month in a specific year and the corresponding maximum number of working days. This is not a separate domain entity. |
| Assignment (Task allocation) | Toewijzing | Allocation of a Volunteer to a MannedActivityTask, irrespective of activity type. |
| Assignment-limit violation (Planning violation) | Overtreding van de toewijzingsregels | Multiple tasks in one activity, multiple assignments starting on the same Belgian calendar date, or overlapping assignments for the same Volunteer. Each produces a non-blocking validation warning. |
| Overlapping assignment (Time overlap) | Overlappende toewijzing | Distinct activities assigned to the same Volunteer whose scheduled time intervals share time, even if their start dates differ. |
| Assigned volunteer | Toegewezen vrijwilliger | A Volunteer allocated to a specific activity task. |
| Planning (Schedule, Operational planning) | Planning | The current operational schedule of activities, tasks and all Volunteer assignments. Volunteers and Coordinators may consult the full planning as it currently exists. |
| Planning constraint | Planningsregel | A rule that must be considered when scheduling activities and assigning volunteers. |
| Planning violation | Overtreding van een planningsregel | A planning situation that violates a specified constraint. |
| Fair distribution | Eerlijke verdeling | Planning objective of distributing assignments fairly; no strict fairness requirement or algorithm for now. |
| Monthly assignment comparison (Monthly commitment comparison) | Vergelijking met maandelijks engagement | Informational comparison of a Volunteer’s current assigned working days with the defined monthly maximum for the selected month/year, including the difference if a maximum exists. No numerical difference applies when there is no limit. |
| PlanningPublication (Planning publication, Published planning, Planning report) | Planningsrapport | In the first release, a read-only, downloadable report representing the current planning at generation time for a selected period. Staffing shortages and validation warnings do not prevent a Coordinator generating it. Exact report content and format are deferred to development; separate Volunteer access to a downloaded report is not an application feature. |
| Publication | Publicatie | In the first release, generation of the planning report representing current planning for selected start and end dates. |
| Publication period (Report period) | Rapportperiode | The period covered by a PlanningPublication, selected by choosing the start and end dates when generating the report. |

### Activity-type examples

These are configurable values from the product vision, not a fixed enumeration.

| English domain concept | Dutch UI label | Definition |
| --- | --- | --- |
| Shop opening | Winkelopening | Activity type for running the shop during its opening hours. |
| Goods transport | Goederentransport | Activity type for collecting and transporting goods to the shop. |
| Shop maintenance | Winkelonderhoud | Activity type for maintaining the shop, including cleaning. |

### Task-type examples

These are configurable values from the product vision, not a fixed enumeration.

| English domain concept | Dutch UI label | Definition |
| --- | --- | --- |
| Reception | Onthaal | The task type for welcoming people at the shop. |
| Grocery handling | Winkelwaren verwerken | The task type for handling grocery goods in the shop. |
| Driving | Rijden | The task type for driving during goods transport. |
| Loading | Laden | The task type for loading goods. |
| Unloading | Lossen | The task type for unloading goods. |
| Cleaning floors | Vloeren schoonmaken | The task type for cleaning shop floors. |
| Cleaning shelves | Rekken schoonmaken | The task type for cleaning shop shelving. |

### Domain-model attributes and relationship labels

These translations cover the model's named properties where they are exposed in the application. They do not imply that every property requires a separate UI field.

| English domain concept | Dutch UI label | Definition |
| --- | --- | --- |
| Id (Identifier) | Identificatie | The identifier of a domain entity, including a MannedActivityTask. |
| Name | Naam | Plain-text name of a person, unique across distinct users and shared logically across their roles; ActivityDefinition and ActivityTaskDefinition names are unique within their respective definition type. Operational activity and task names are copied at creation and are not subject to configuration-name uniqueness. |
| Email (Login email) | E-mailadres | Person's mandatory, unique, format-validated email address, shared logically across their account and linked profiles. Used to log in to the UserAccount; visible only to its owner. |
| Tasks | Geschikte taken | On Volunteer, current references to the registered ActivityTaskDefinitions the volunteer is willing and capable of performing. The volunteer maintains their own list and a coordinator may maintain the list for any volunteer. Original task identities are retained even if the referenced definition is removed, allowing eligibility validation without a live definition. |
| Availability | Beschikbaarheid | On Volunteer, the reference to the VolunteerAvailabilityList. |
| CalendarDates (Available calendar dates) | Beschikbare datums | The initially empty collection of unique calendar dates, each representing willingness to accept at most one assignment that day across all activities. |
| MaxPerMonth | Maximum per maand | The collection of month/year and maximum-working-days pairs. No entry means no limit for that month/year; zero means no working days. Subsequent validation uses the current maximum. |
| Description | Beschrijving | A description of an ActivityDefinition, copied into a scheduled Activity at creation. |
| Definition | Omschrijving | A description of the work involved in a task type, copied into the specific activity task at creation. |
| ActivityTaskDefinitions | Taaktypes | The one or more task definitions associated with an ActivityDefinition by an Administrator; a scheduled activity must contain exactly one specific task for each definition associated at creation, and no others. |
| NumberOfVolunteers (Default) | Standaard aantal vrijwilligers | The single positive integer default required volunteer count on ActivityTaskDefinition, shared across all activity-type associations; default 1. |
| NumberOfVolunteers (Required) | Vereist aantal vrijwilligers | The positive integer required volunteer count on MannedActivityTask, initially copied from the task definition and adjustable by a Coordinator at any time. Later changes to defaults do not propagate. |
| StartDateTime | Startdatum en -tijd | The scheduled start date and time of an Activity in Belgian local time; determines availability, daily assignment date and the month/year for monthly commitment validation. |
| EndDateTime | Einddatum en -tijd | The scheduled end date and time of an Activity in Belgian local time; strictly later than StartDateTime, possibly on a later date or in a later month. |
| BasedOn (Original definition reference) | Gebaseerd op | The retained identity of the ActivityDefinition or ActivityTaskDefinition from which a scheduled activity or specific task was created. It may become unresolved when the source definition is removed. |
| Unresolved reference (Unresolved BasedOn link) | Verwijzing zonder doel | A retained original definition identity whose target is no longer available. Existing copied operational data remain usable. |
| MannedActivityTasks | Activiteitstaken | The individually identified specific tasks within a scheduled Activity, containing exactly one specific task for each task definition associated at creation, and no others. Later configuration changes do not modify this collection. All specific tasks are deleted when their Activity is deleted. |
| Volunteers | Toegewezen vrijwilligers | The Volunteer domain entities actually assigned to a MannedActivityTask; repeated references to the same Volunteer generate a validation warning. |
| Period | Periode | The selected start/end date range covered by a PlanningPublication. |
| StartDate (Report start date) | Begindatum rapport | Calendar start date chosen when generating the planning report. |
| EndDate (Report end date) | Einddatum rapport | Calendar end date chosen when generating the planning report. |
| Activities | Activiteiten | The activities listed in a PlanningPublication. |
| Roles | Rollen | The zero or more role assignments on a person's UserAccount. |
| Permissions | Toegangsrechten | The permissions granted by a Role. |

## Usage conventions

- Use English domain concepts consistently in specifications, Mermaid diagrams, source code, database schemas and API definitions.
- Use the corresponding Dutch labels in user-facing content, including screens, notifications and validation messages.
- Use the same Dutch labels for every configured activity type; do not make shop-opening-specific terminology the default for all activities.
- Parenthesised English terms identify equivalent or related source terminology, except where explicitly noted as legacy. Use the preferred domain concept in the domain model and its current specification.
- Some Dutch labels are newly established working terminology, rather than literal translations of technical identifiers. Refine them when reviewing the application UI.
- Maintain new concepts and terminology changes in this glossary as the domain model evolves.
- Definitions and labels do not independently establish business rules, entity structures or permissions. Unresolved policies remain open in the domain model and business-rules specification.

See also `07 Non-functional requirements/localization.md`.
