# Users and roles

**Status:** Draft for discussion — concise version of the existing specification.

## 1. User types

| Role | Purpose |
| --- | --- |
| Volunteer | Performs tasks during scheduled activities. |
| Coordinator | Organises activities and plans volunteer work. |
| Administrator | Manages accounts, access rights and application configuration. |

## 2. Accounts and access

- One UserAccount per person, including volunteers who never use the application.
- Roles are independent and can be combined on the same account.
- A Coordinator need not be a Volunteer. A Coordinator who is also a Volunteer follows the same planning rules as other volunteers.
- A new account has no role and cannot log in until a role is assigned. Removing the last role blocks login without deleting the account.
- An account without a role receives the message: “Je hebt nog geen profiel. Neem contact op met de beheerder.”
- Each person has a unique name and a mandatory, unique, format-validated email address used for login.
- Email addresses are visible only to their owners, including in administration, delegated actions, planning and reports.

See BR-009, BR-010 and BR-013 for the detailed account and privacy rules.

## 3. Responsibilities

### 3.1 Volunteer

- Register and maintain own availability, eligible tasks and monthly maximum.
- Consult own assignments and the full current planning, including other volunteers' assignments.
- Consult other volunteers' profiles, eligibility, monthly maximums and monthly assignment comparisons.
- Respect commitments, communicate absences and perform assigned tasks.
- Obtain assistance from a Coordinator when needed; personal application access is not required.

### 3.2 Coordinator

- Create, maintain and delete scheduled activities for all configured activity types.
- Manage activity-specific staffing and assign or unassign volunteers.
- Perform volunteer functions on behalf of any Volunteer, including updating availability, eligible tasks and monthly maximums, and consulting assignments.
- Use their own account when assisting volunteers; never assume a volunteer's identity.
- Prepare and validate the planning, review shortages and warnings, and aim for a fair distribution of assignments.
- Generate and download planning reports for a selected period.
- Continue updating operational planning after report generation, including adjusting staffing and deleting activities.

### 3.3 Administrator

- Manage user accounts, roles and access rights.
- Configure activity definitions, reusable task definitions, their associations and default staffing requirements.
- Ensure configuration integrity.

In the first release, configuration is performed directly in the database; no dedicated configuration GUI is required.

## 4. Permission matrix

### 4.1 How to read the matrix

- **Yes:** The role grants the permission.
- **No or blank:** The role does not grant the permission.
- **Via Volunteer role:** Requires the Volunteer role in addition to the Coordinator role.
- **Not applicable:** Not an application feature for that role.
- Permissions are cumulative: a grant from one assigned role is not cancelled by a No or blank in another.
- Access is denied unless an assigned role grants the action and its scope.
- All actions remain subject to mandatory business rules and privacy constraints.

### 4.2 Profiles and self-service

| Permission | Volunteer | Coordinator | Administrator |
| --- | --- | --- | --- |
| View own Volunteer profile (name, eligibility, monthly maximum) | Yes | Via Volunteer role | |
| View own login email | Yes | Yes | Yes |
| View another user's email | No | No | No |
| Search other non-anonymised accounts by full or partial name (names only) | Yes | Yes | Yes |
| View all non-anonymised user profiles read-only | Yes | Yes | Yes |
| View relevant scheduled activities | Yes | Yes | |
| Update own availability | Yes | Via Volunteer role | |
| Edit own eligible tasks | Yes | Via Volunteer role | |
| Maintain own monthly maximum | Yes | Via Volunteer role | |
| View monthly assignment comparison for a Volunteer (assigned working days versus MaxPerMonth for a selected month/year) | Yes | Yes | |
| View own current assignments | Yes | Via Volunteer role | |

Account search includes users without roles or profiles. Profile views expose only the name and, where applicable, eligible tasks and monthly maximum. Anonymised former users must not appear in results or be accessible by direct link. Read-only profile access grants no management or assistance rights.

### 4.3 Volunteer management

| Permission | Volunteer | Coordinator | Administrator |
| --- | --- | --- | --- |
| View all volunteer records | | Yes | |
| Create and maintain volunteer records | | Yes | |
| Perform volunteer application functions on behalf of any Volunteer | | Yes | |
| Manage availability on behalf of volunteers | | Yes | |
| Consult current assignments on behalf of any Volunteer | | Yes | |
| Maintain volunteer task eligibility | | Yes | |
| Maintain monthly commitments for any Volunteer | | Yes | |

### 4.4 Operational planning

| Permission | Volunteer | Coordinator | Administrator |
| --- | --- | --- | --- |
| View other volunteers' assignments | Yes (full current planning) | Yes (operational planning) | |
| View full current operational planning (read-only) | Yes | Yes | |
| Manage scheduled activities | | Yes | |
| Delete scheduled activities (including past, assigned or previously reported activities) | No | Yes | No |
| Adjust activity-specific required staffing at any time | | Yes | |
| Assign and unassign volunteers | | Yes | |
| Review staffing shortages | | Yes | |
| Review planning constraint violations | | Yes | |
| Generate planning report (publish planning) | | Yes | |
| Download generated report | Not applicable | Yes (Coordinator generates the file) | |
| Modify operational planning after report generation | | Yes | |

Volunteers can always consult the current operational planning; this is independent of report generation.

### 4.5 Administration and configuration

| Permission | Volunteer | Coordinator | Administrator |
| --- | --- | --- | --- |
| Manage user accounts (subject to release scope) | | | Yes |
| Assign user roles | | | Yes |
| Configure ActivityDefinitions | | | Yes |
| Configure ActivityTaskDefinitions | | | Yes |
| Configure default staffing requirements | | | Yes |

## 5. Boundaries between roles

- Volunteers maintain their own data and have read-only planning access.
- Coordinators manage operational planning and may assist any Volunteer, but cannot change underlying configuration by virtue of the Coordinator role alone.
- Administrators manage accounts and configuration but do not automatically gain access to operational planning or volunteer management.
- No role permits bypassing blocking constraints. Coordinators review non-blocking planning warnings and staffing shortages; these do not prevent report generation.
- The Administrator controls staffing defaults; the Coordinator controls staffing for individual scheduled activities.

## 6. Related specifications

The following documents contain details not repeated here:

- [Business rules](../04%20Business%20rules/business-rules.md) — especially:
  - BR-001 to BR-006: configuration, activities, staffing, eligibility and assignments.
  - BR-007 and BR-008: availability and monthly commitments.
  - BR-009, BR-010 and BR-013: accounts, permissions and privacy.
  - BR-011 and BR-012: reporting, manual planning and fair distribution.
  - BR-014: activity deletion and its consequences.
- [Domain model](../03%20Domain%20model%2C%20ontology%20and%20taxonomy/domain-model.md) — account and role relationships, domain entities, configuration versus operational data.
- [Domain glossary](../03%20Domain%20model%2C%20ontology%20and%20taxonomy/domain-glossary.md) — agreed English terms and Dutch labels.
- [Product vision](../01%20Product%20vision/product-vision.md) — objectives and release scope.
- [Technical architecture](../08%20Technical%20architecture/technical-architecture.md) — authentication, authorisation and technical security.

Other account provisioning, activation/deactivation and the handling of accounts not personally used remain out of scope for now.
