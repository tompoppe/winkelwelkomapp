# User story implementation index

Use the story ID to jump to the implementation and tests. Each story links to its local specification. Paths are relative to the repository root.

## Acceptance coverage

**285 criteria across 35 stories** · 285 covered · 0 partially covered · 0 missing.

The audit compares each numbered criterion with assertions in the automated tests. It includes the three retained scenarios from retired US-109. The [decision log](questions.md) resolves differences in the copied specifications. Q-019 governs removed profiles and Q-021 governs same-day conflicts.

- **Covered** means the tests assert the required behavior, sometimes across several tests or with equivalent example values.
- **Partial** means at least one outcome or condition still needs a check. A rendered control alone does not demonstrate browser interaction.
- **Missing** means no test was found for the scenario. A gap describes missing evidence, not a confirmed application defect.

Each story’s coverage table links directly to the test definitions. T1, T2 and subsequent labels refer to the test list within that story. Each test comment groups criterion IDs under their story ID. The coverage table cites tests that directly assert part or all of a criterion. A **Supports** note in the test list identifies a related prerequisite, technical check or regression scenario. These checks do not establish coverage on their own. Parameterized cases count once per function.

| Story | User story | First place to look | Covered | Partial | Missing |
| --- | --- | --- | ---: | ---: | ---: |
| [US-101](#us-101) | Create my account | [`accounts.views.register`](../src/accounts/views.py) | 4 | 0 | 0 |
| [US-102](#us-102) | Approve or reject a registration | [`accounts.management_views.registrations`](../src/accounts/management_views.py) | 6 | 0 | 0 |
| [US-103](#us-103) | Delete or anonymise a user account | [`accounts.management_views.remove`](../src/accounts/management_views.py) | 8 | 0 | 0 |
| [US-104](#us-104) | Assign a role | [`accounts.management_views.manage`](../src/accounts/management_views.py) | 7 | 0 | 0 |
| [US-105](#us-105) | Remove a role | [`accounts.management_views.manage`](../src/accounts/management_views.py) | 8 | 0 | 0 |
| [US-106](#us-106) | View my Volunteer profile | [`volunteers.views.work`](../src/volunteers/views.py) | 6 | 0 | 0 |
| [US-107](#us-107) | Find users and view their profiles | [`volunteers.views.directory`](../src/volunteers/views.py) | 8 | 0 | 0 |
| [US-108](#us-108) | View my account details | [`accounts.views.account`](../src/accounts/views.py) | 3 | 0 | 0 |
| [US-109](#us-109) | Apply permissions across roles (retired) | [`accounts.roles.permissions`](../src/accounts/roles.py) | 3 | 0 | 0 |
| [US-110](#us-110) | Act on behalf of a Volunteer | [`volunteers.views.work`](../src/volunteers/views.py) | 7 | 0 | 0 |
| [US-111](#us-111) | Log in to the shared landing page | [`accounts.views.sign_in`](../src/accounts/views.py) | 9 | 0 | 0 |
| [US-112](#us-112) | Reset my forgotten password | [`accounts.views.recovery`](../src/accounts/views.py) | 8 | 0 | 0 |
| [US-201](#us-201) | Maintain task eligibility | [`volunteers.forms.TasksForm`](../src/volunteers/forms.py) | 7 | 0 | 0 |
| [US-202](#us-202) | Maintain monthly commitment | [`volunteers.forms.AvailabilityForm.clean_changes`](../src/volunteers/forms.py) | 9 | 0 | 0 |
| [US-203](#us-203) | View monthly assignment comparison | [`volunteers.views.load_month`](../src/volunteers/views.py) | 10 | 0 | 0 |
| [US-301](#us-301) | Create an activity | [`activities.views.create`](../src/activities/views.py) | 4 | 0 | 0 |
| [US-302](#us-302) | Maintain an activity | [`activities.views.detail`](../src/activities/views.py) | 4 | 0 | 0 |
| [US-303](#us-303) | Schedule activity dates | [`activities.services.create_batch`](../src/activities/services.py) | 5 | 0 | 0 |
| [US-304](#us-304) | Maintain scheduled dates | [`activities.views.move`](../src/activities/views.py) | 4 | 0 | 0 |
| [US-305](#us-305) | Define required tasks | [`activities.services.configuration`](../src/activities/services.py) | 4 | 0 | 0 |
| [US-306](#us-306) | Define staffing requirements | [`activities.services.change_staffing`](../src/activities/services.py) | 5 | 0 | 0 |
| [US-307](#us-307) | View activity overview | [`planning.overview.review`](../src/planning/overview.py) | 4 | 0 | 0 |
| [US-308](#us-308) | Delete an activity | [`activities.views.remove`](../src/activities/views.py) | 7 | 0 | 0 |
| [US-401](#us-401) | Register available dates | [`volunteers.forms.AvailabilityForm.clean`](../src/volunteers/forms.py) | 9 | 0 | 0 |
| [US-402](#us-402) | Withdraw available dates | [`volunteers.views.update`](../src/volunteers/views.py) | 7 | 0 | 0 |
| [US-403](#us-403) | Maintain availability for a Volunteer | [`volunteers.views.work`](../src/volunteers/views.py) | 10 | 0 | 0 |
| [US-501](#us-501) | Assign a Volunteer to a task | [`planning.views.assignment_page`](../src/planning/views.py) | 9 | 0 | 0 |
| [US-502](#us-502) | Remove or replace a Volunteer | [`planning.assignments.apply_change`](../src/planning/assignments.py) | 11 | 0 | 0 |
| [US-503](#us-503) | Check task coverage and identify shortages | [`planning.checks.check_activities`](../src/planning/checks.py) | 10 | 0 | 0 |
| [US-504](#us-504) | Check availability and monthly commitments | [`validation.planning.Workload.warnings`](../src/validation/planning.py) | 11 | 0 | 0 |
| [US-505](#us-505) | Review assignment conflicts | [`planning.checks.PlanningCheck.detail`](../src/planning/checks.py) | 11 | 0 | 0 |
| [US-601](#us-601) | Generate a planning report | [`reporting.views.report`](../src/reporting/views.py) | 18 | 0 | 0 |
| [US-602](#us-602) | Download a planning report | [`reporting.views.file_action`](../src/reporting/views.py) | 17 | 0 | 0 |
| [US-603](#us-603) | Consult the full current planning | [`planning.overview.review`](../src/planning/overview.py) | 14 | 0 | 0 |
| [US-604](#us-604) | Consult my current assignments | [`planning.overview.personal_schedule`](../src/planning/overview.py) | 18 | 0 | 0 |

## Missing criteria

The audit found no remaining gaps across the 285 numbered criteria. Coverage describes the behavior asserted by the tests. It does not measure source-line coverage.

## Shared code

- [URL routing](../src/config/urls.py) connects the views below. [Base layout](../src/templates/base.html), [shared browser behavior](../src/static/app.js) and [styles](../src/static/landing.css) apply across screens.
- Private routes use [`protected`](../src/accounts/access.py) and its nested `decorate` and `checked` functions. [`roles` and `permissions`](../src/accounts/roles.py) resolve the actor’s current grants. [`access_state`](../src/accounts/views.py) and [`checkAccess`](../src/static/app.js) detect changes on open pages.
- [`coordinator`](../src/activities/views.py) and its nested `decorate` and `checked` functions guard activity management, assignment changes and reports.
- [Shared pytest fixtures](../tests/conftest.py) provide `person`, `admin` and `task`. Test lists group collected test functions by file. Parameterized cases share one entry. A test can exercise several stories.

The [browser tests](../tests/test_browser.py) and [live workflow tests](../tests/test_live_workflows.py) use Playwright and headless Chromium against Django’s isolated live server. See the [installation instructions](../README.md).

The tables include entry points, shared helpers, classes and methods. Dotted names identify owners or enclosing functions. Template links and supporting files cover presentation, configuration, migrations and diagnostics. Browser event handlers are grouped under their script.

## US-101

**[Create my account](specs/05%20User%20stories/Epic%201%20User%20management%20Registration%2C%20profiles%2C%20roles%20and%20permissions/US-101-create-my-account.md)**

Create a pending account after checking live and reserved identities. A coordinator can register someone else without switching sessions.

| Source file | Functions, methods and classes |
| --- | --- |
| [`src/accounts/views.py`](../src/accounts/views.py) | `register` |
| [`src/accounts/forms.py`](../src/accounts/forms.py) | `EmailForm`, `password`, `RegistrationForm`, `RegistrationForm.clean_name`, `RegistrationForm.clean_email`, `RegistrationForm.clean_password` |
| [`src/accounts/models.py`](../src/accounts/models.py) | `identity`, `reservation`, `Reservation`, `UserManager`, `UserManager.create_user`, `User`, `User.Status`, `User.save` |

**Templates** · [`src/templates/fields.html`](../src/templates/fields.html), [`src/templates/overview.html`](../src/templates/overview.html), [`src/templates/public.html`](../src/templates/public.html)

**Supporting files** · [`src/accounts/copy.py`](../src/accounts/copy.py), [`src/accounts/migrations/0001_initial.py`](../src/accounts/migrations/0001_initial.py), [`src/accounts/migrations/0004_name.py`](../src/accounts/migrations/0004_name.py) (`check_legacy_users`), [`src/accounts/migrations/0005_reservation_resetlink.py`](../src/accounts/migrations/0005_reservation_resetlink.py), [`src/config/settings.py`](../src/config/settings.py)

### US-101 acceptance coverage

| Criterion | Coverage | Tests | Evidence |
| --- | --- | --- |
| **AC-01** Create my account | Covered | [T1](../tests/test_accounts.py#L40), [T3](../tests/test_accounts.py#L84) | Checks the submitted identity, pending queue, unique account count and empty roles. |
| **AC-02** Invalid or duplicate details | Covered | [T1](../tests/test_accounts.py#L40), [T2](../tests/test_accounts.py#L64), [T5](../tests/test_setup.py#L40), [T6](../tests/test_identity.py#L30) | Missing email, invalid email and duplicate identifiers prevent account creation. |
| **AC-03** Login before role assignment | Covered | [T1](../tests/test_accounts.py#L40), [T6](../tests/test_identity.py#L30) | Valid credentials for a pending account show the complete notice and leave the overview closed. |
| **AC-04** Register a volunteer who never uses the application | Covered | [T4](../tests/test_accounts.py#L231) | Checks duplicate and invalid details, one pending account with no roles and the original Coordinator session. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_accounts.py`](../tests/test_accounts.py) | **T1** `test_us101_102_registration`<br>**T2** `test_us103_reconfirm_and_reserve`<br>**T3** `test_us103_self_removal`<br>**T4** `test_coordinator_registers_volunteer` |
| [`tests/test_setup.py`](../tests/test_setup.py) | **T5** `test_local_accounts` |
| [`tests/test_identity.py`](../tests/test_identity.py) | **T6** `test_registration_gate` |

[Back to index](#user-story-implementation-index)

## US-102

**[Approve or reject a registration](specs/05%20User%20stories/Epic%201%20User%20management%20Registration%2C%20profiles%2C%20roles%20and%20permissions/US-102-reject-a-registration.md)**

Resolve the pending queue again when the reviewer submits a decision. Approval grants no role by itself.

| Source file | Functions, methods and classes |
| --- | --- |
| [`src/accounts/management_views.py`](../src/accounts/management_views.py) | `registrations`, `accounts` |
| [`src/accounts/access.py`](../src/accounts/access.py) | `protected` |
| [`src/accounts/models.py`](../src/accounts/models.py) | `User`, `User.Status`, `User.save` |
| [`src/accounts/roles.py`](../src/accounts/roles.py) | `roles`, `permissions` |

**Templates** · [`src/templates/overview.html`](../src/templates/overview.html), [`src/templates/review.html`](../src/templates/review.html), [`src/templates/users.html`](../src/templates/users.html)

**Supporting files** · [`src/accounts/copy.py`](../src/accounts/copy.py), [`src/accounts/management/commands/bootstrap_admin.py`](../src/accounts/management/commands/bootstrap_admin.py) (`Command`, `Command.add_arguments`, `Command.handle`), [`src/accounts/migrations/0002_profiles.py`](../src/accounts/migrations/0002_profiles.py)

### US-102 acceptance coverage

| Criterion | Coverage | Tests | Evidence |
| --- | --- | --- |
| **AC-01** Reject a pending registration | Covered | [T1](../tests/test_accounts.py#L40), [T5](../tests/test_identity.py#L39) | Rejection preserves the other pending account, records no submitted reason, sends no mail and leaves access closed. |
| **AC-02** Unauthorised decision | Covered | [T2](../tests/test_accounts.py#L126), [T5](../tests/test_identity.py#L39) | Neither decision by a non-administrator changes the pending status. |
| **AC-03** Approve a pending registration | Covered | [T1](../tests/test_accounts.py#L40) | Approval changes the status and removes the queue entry. |
| **AC-04** Approval is final | Covered | [T1](../tests/test_accounts.py#L40) | A stale rejection after approval leaves the approved status intact. |
| **AC-05** Reapply after rejection | Covered | [T3](../tests/test_accounts.py#L250) | Only the new application appears in the pending queue. The earlier account remains rejected. |
| **AC-06** Reuse a name or email after rejection | Covered | [T1](../tests/test_accounts.py#L40), [T5](../tests/test_identity.py#L39) | Both identifiers remain reserved until deletion. Each can then be reused separately. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_accounts.py`](../tests/test_accounts.py) | **T1** `test_us101_102_registration`<br>**T2** `test_us109_111_combined`<br>**T3** `test_reapply_after_rejection` |
| [`tests/test_domain.py`](../tests/test_domain.py) | **T4** `test_q004_pending` (Supports AC-03) |
| [`tests/test_identity.py`](../tests/test_identity.py) | **T5** `test_rejection_boundary` |

[Back to index](#user-story-implementation-index)

## US-103

**[Delete or anonymise a user account](specs/05%20User%20stories/Epic%201%20User%20management%20Registration%2C%20profiles%2C%20roles%20and%20permissions/US-103-delete-a-user-account.md)**

Recheck the last administrator and existing assignments before choosing deletion or anonymisation. Invalidate affected reports.

| Source file | Functions, methods and classes |
| --- | --- |
| [`src/accounts/management_views.py`](../src/accounts/management_views.py) | `remove`, `accounts`, `users`, `anonymise` |
| [`src/accounts/access.py`](../src/accounts/access.py) | `labels`, `protected` |
| [`src/accounts/forms.py`](../src/accounts/forms.py) | `RegistrationForm`, `RegistrationForm.clean_name`, `RegistrationForm.clean_email` |
| [`src/accounts/models.py`](../src/accounts/models.py) | `identity`, `reservation`, `Reservation`, `User`, `User.save`, `User.__str__` |
| [`src/accounts/roles.py`](../src/accounts/roles.py) | `roles`, `permissions`, `last_admin` |
| [`src/planning/models.py`](../src/planning/models.py) | `Assignment` |
| [`src/reporting/review.py`](../src/reporting/review.py) | `active_volunteers`, `task_text`, `warning_text` |
| [`src/reporting/temporary.py`](../src/reporting/temporary.py) | `discard`, `store` |
| [`src/static/report.js`](../src/static/report.js) | `unavailable` |

**Templates** · [`src/templates/overview.html`](../src/templates/overview.html), [`src/templates/remove.html`](../src/templates/remove.html), [`src/templates/users.html`](../src/templates/users.html)

**Supporting files** · [`src/accounts/copy.py`](../src/accounts/copy.py), [`src/accounts/migrations/0005_reservation_resetlink.py`](../src/accounts/migrations/0005_reservation_resetlink.py), [`src/config/settings.py`](../src/config/settings.py), [`src/planning/migrations/0002_initial.py`](../src/planning/migrations/0002_initial.py)

### US-103 acceptance coverage

| Criterion | Coverage | Tests | Evidence |
| --- | --- | --- |
| **AC-01** Delete an account without assignments | Covered | [T2](../tests/test_accounts.py#L84), [T9](../tests/test_identity.py#L131) | Deleting an unassigned account removes profiles, eligibility, availability, limits and recovery links while preserving other grants. |
| **AC-02** Deny unauthorised removal | Covered | [T3](../tests/test_accounts.py#L126), [T9](../tests/test_identity.py#L131) | Both confirmed actions are denied without changing the user or dependent records. |
| **AC-03** Protect the last Administrator | Covered | [T2](../tests/test_accounts.py#L84), [T9](../tests/test_identity.py#L131) | The sole administrator retains access and linked records even with assignments. |
| **AC-04** Anonymise an account with assignments | Covered | [T1](../tests/test_accounts.py#L64), [T10](../tests/test_identity.py#L178) | Two anonymised accounts receive distinct names and valid unique addresses. Existing links and other users’ rights survive. |
| **AC-05** Preserve planning links without displaying the original identity | Covered | [T1](../tests/test_accounts.py#L64), [T5](../tests/test_epic4.py#L173), [T6](../tests/test_report_review.py#L231), [T7](../tests/test_report_review.py#L342), [T8](../tests/test_volunteers.py#L183), [T11](../tests/test_publication.py#L53) | Past and future links survive. Planning and new PDFs mask the name and hide both addresses. The original download retains the old name. |
| **AC-06** Remove one’s own account | Covered | [T2](../tests/test_accounts.py#L84), [T10](../tests/test_identity.py#L178) | Self-anonymisation with another administrator ends the session and preserves assignments. |
| **AC-07** Confirm the specific action | Covered | [T1](../tests/test_accounts.py#L64), [T9](../tests/test_identity.py#L131) | Both previews show the identity and consequences. Cancel preserves records and access. A changed action requires fresh confirmation. |
| **AC-08** Reuse the original name or login email | Covered | [T1](../tests/test_accounts.py#L64), [T2](../tests/test_accounts.py#L84) | Deletion releases both identifiers. Anonymisation reserves each value and hides the profile. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_accounts.py`](../tests/test_accounts.py) | **T1** `test_us103_reconfirm_and_reserve`<br>**T2** `test_us103_self_removal`<br>**T3** `test_us109_111_combined` |
| [`tests/test_domain.py`](../tests/test_domain.py) | **T4** `test_us104_105_profile_restoration_and_assignment_protection` (Supports AC-04) |
| [`tests/test_epic4.py`](../tests/test_epic4.py) | **T5** `test_us403_anonymisation_clears_target` |
| [`tests/test_report_review.py`](../tests/test_report_review.py) | **T6** `test_anonymised_identity_is_masked_in_former_review`<br>**T7** `test_access_ends_on_role_loss_logout_or_anonymisation` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | **T8** `test_us107_anonymised_profiles` |
| [`tests/test_identity.py`](../tests/test_identity.py) | **T9** `test_account_removal_boundaries`<br>**T10** `test_anonymised_identities` |
| [`tests/test_publication.py`](../tests/test_publication.py) | **T11** `test_anonymous_planning` |

[Back to index](#user-story-implementation-index)

## US-104

**[Assign a role](specs/05%20User%20stories/Epic%201%20User%20management%20Registration%2C%20profiles%2C%20roles%20and%20permissions/US-104-assign-a-role.md)**

Confirm the reviewed membership set before granting a role and creating or reusing its profile.

| Source file | Functions, methods and classes |
| --- | --- |
| [`src/accounts/management_views.py`](../src/accounts/management_views.py) | `manage`, `accounts`, `users` |
| [`src/accounts/access.py`](../src/accounts/access.py) | `labels`, `protected` |
| [`src/accounts/models.py`](../src/accounts/models.py) | `User`, `User.Status`, `Coordinator`, `Administrator` |
| [`src/accounts/roles.py`](../src/accounts/roles.py) | `roles`, `permissions`, `grant` |
| [`src/volunteers/models.py`](../src/volunteers/models.py) | `Volunteer`, `VolunteerAvailabilityList` |

**Templates** · [`src/templates/manage.html`](../src/templates/manage.html), [`src/templates/overview.html`](../src/templates/overview.html), [`src/templates/users.html`](../src/templates/users.html)

**Supporting files** · [`src/accounts/copy.py`](../src/accounts/copy.py), [`src/accounts/management/commands/bootstrap_admin.py`](../src/accounts/management/commands/bootstrap_admin.py) (`Command`, `Command.add_arguments`, `Command.handle`), [`src/accounts/migrations/0002_profiles.py`](../src/accounts/migrations/0002_profiles.py), [`src/accounts/migrations/0003_roles.py`](../src/accounts/migrations/0003_roles.py) (`provision`), [`src/volunteers/migrations/0001_initial.py`](../src/volunteers/migrations/0001_initial.py)

### US-104 acceptance coverage

| Criterion | Coverage | Tests | Evidence |
| --- | --- | --- |
| **AC-01** Assign a role | Covered | [T2](../tests/test_accounts.py#L96), [T10](../tests/test_identity.py#L75) | The signed grant flow combines roles on one user ID and keeps the login address private. |
| **AC-02** Independent roles | Covered | [T3](../tests/test_accounts.py#L276) | The Coordinator gains account management and keeps coordination rights. Both personal profile routes still deny access. |
| **AC-03** Assign the first role | Covered | [T1](../tests/test_accounts.py#L26), [T2](../tests/test_accounts.py#L96), [T10](../tests/test_identity.py#L75) | Each role works as the first grant and after restoring a roleless account, including login and permitted tabs. |
| **AC-04** Add a role to my own account | Covered | [T4](../tests/test_accounts.py#L290) | The only Administrator adds Volunteer or Coordinator on the same account and retains all original permissions and the active session. |
| **AC-05** Create a Volunteer profile without additional input | Covered | [T2](../tests/test_accounts.py#L96), [T7](../tests/test_domain.py#L30) | The grant needs no profile fields and creates an empty profile linked to the existing account. |
| **AC-06** Apply the initial planning rules | Covered | [T5](../tests/test_assignments.py#L59), [T6](../tests/test_assignments.py#L182), [T7](../tests/test_domain.py#L30) | Checks initial ineligibility, later eligibility and the absence of a warning for an unset maximum. |
| **AC-07** Exclude anonymised accounts from role assignment | Covered | [T9](../tests/test_volunteers.py#L183), [T11](../tests/test_identity.py#L178) | Neither original nor dummy name appears in management. An earlier signed grant cannot modify the inactive account. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_accounts.py`](../tests/test_accounts.py) | **T1** `test_bootstrap`<br>**T2** `test_us104_105_111`<br>**T3** `test_administrator_and_coordinator_are_independent`<br>**T4** `test_sole_administrator_adds_own_role` |
| [`tests/test_assignments.py`](../tests/test_assignments.py) | **T5** `test_assign_with_projected_warnings`<br>**T6** `test_access_and_self_assignment` |
| [`tests/test_domain.py`](../tests/test_domain.py) | **T7** `test_us104_105_profile_restoration_and_assignment_protection`<br>**T8** `test_q004_pending` (Supports AC-03) |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | **T9** `test_us107_anonymised_profiles` |
| [`tests/test_identity.py`](../tests/test_identity.py) | **T10** `test_role_navigation`<br>**T11** `test_anonymised_identities` |

[Back to index](#user-story-implementation-index)

## US-105

**[Remove a role](specs/05%20User%20stories/Epic%201%20User%20management%20Registration%2C%20profiles%2C%20roles%20and%20permissions/US-105-remove-a-role.md)**

Protect the final administrator, retain profiles and invalidate sessions or reports when their required grants disappear.

| Source file | Functions, methods and classes |
| --- | --- |
| [`src/accounts/management_views.py`](../src/accounts/management_views.py) | `manage`, `accounts`, `users` |
| [`src/accounts/access.py`](../src/accounts/access.py) | `labels`, `protected` |
| [`src/accounts/models.py`](../src/accounts/models.py) | `User`, `User.save`, `User._get_session_auth_hash`, `Coordinator`, `Administrator` |
| [`src/accounts/roles.py`](../src/accounts/roles.py) | `roles`, `permissions`, `last_admin`, `revoke` |
| [`src/accounts/views.py`](../src/accounts/views.py) | `access_state` |
| [`src/reporting/temporary.py`](../src/reporting/temporary.py) | `discard` |
| [`src/static/app.js`](../src/static/app.js) | `checkAccess` |
| [`src/static/report.js`](../src/static/report.js) | `unavailable` |
| [`src/volunteers/models.py`](../src/volunteers/models.py) | `Volunteer` |

**Templates** · [`src/templates/base.html`](../src/templates/base.html), [`src/templates/denied.html`](../src/templates/denied.html), [`src/templates/manage.html`](../src/templates/manage.html), [`src/templates/overview.html`](../src/templates/overview.html), [`src/templates/users.html`](../src/templates/users.html)

**Supporting files** · [`src/accounts/copy.py`](../src/accounts/copy.py), [`src/accounts/migrations/0002_profiles.py`](../src/accounts/migrations/0002_profiles.py), [`src/accounts/migrations/0003_roles.py`](../src/accounts/migrations/0003_roles.py) (`provision`), [`src/config/settings.py`](../src/config/settings.py), [`src/volunteers/migrations/0001_initial.py`](../src/volunteers/migrations/0001_initial.py)

### US-105 acceptance coverage

| Criterion | Coverage | Tests | Evidence |
| --- | --- | --- |
| **AC-01** Remove one role and keep the others | Covered | [T2](../tests/test_accounts.py#L208), [T4](../tests/test_assignments.py#L230), [T9](../tests/test_report_review.py#L53), [T10](../tests/test_report_review.py#L342) | Self-demotion keeps Volunteer access and denies administration. |
| **AC-02** Remove the account’s last role | Covered | [T1](../tests/test_accounts.py#L96), [T5](../tests/test_domain.py#L30), [T8](../tests/test_epic2.py#L207), [T15](../tests/test_identity.py#L220) | A fresh login during the roleless interval shows the complete refusal and cannot open the overview. |
| **AC-03** Retain and restore the role profile | Covered | [T5](../tests/test_domain.py#L30), [T7](../tests/test_epic2.py#L152) | Checks loss of access, restored identity, tasks, dates and maximum. |
| **AC-04** Keep scheduled duties | Covered | [T5](../tests/test_domain.py#L30), [T15](../tests/test_identity.py#L220) | Confirmed removal preserves all placement links across past, current and future periods. |
| **AC-05** Protect the last Administrator | Covered | [T2](../tests/test_accounts.py#L208), [T6](../tests/test_domain.py#L55) | The write guard rejects losing the final administrator and preserves combined permissions. |
| **AC-06** Remove a role from one’s own account | Covered | [T2](../tests/test_accounts.py#L208), [T16](../tests/test_identity.py#L131) | Giving up Volunteer leaves administration available. Giving up Administrator removes management access. |
| **AC-07** Cancel removal | Covered | [T3](../tests/test_accounts.py#L305) | Following Cancel for self and another account preserves grants, permissions, profile identity, eligibility, dates, monthly limit and assignment. |
| **AC-08** Keep retained profiles visible after role removal | Covered | [T11](../tests/test_volunteers.py#L16), [T12](../tests/test_volunteers.py#L125), [T13](../tests/test_volunteers.py#L284), [T14](../tests/test_volunteers.py#L302) | Q-019 supersedes retained-profile readability. Roleless names remain searchable, revoked links fail and anonymised accounts disappear. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_accounts.py`](../tests/test_accounts.py) | **T1** `test_us104_105_111`<br>**T2** `test_us105_self_demotion`<br>**T3** `test_cancel_role_removal` |
| [`tests/test_assignments.py`](../tests/test_assignments.py) | **T4** `test_stale_interval_role_loss_and_unavailable_list` |
| [`tests/test_domain.py`](../tests/test_domain.py) | **T5** `test_us104_105_profile_restoration_and_assignment_protection`<br>**T6** `test_us105_last_administrator` |
| [`tests/test_epic2.py`](../tests/test_epic2.py) | **T7** `test_us203_retained_profile`<br>**T8** `test_assistance_access_ends_on_role_loss` |
| [`tests/test_report_review.py`](../tests/test_report_review.py) | **T9** `test_coordinator_only_access_and_revocation`<br>**T10** `test_access_ends_on_role_loss_logout_or_anonymisation` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | **T11** `test_us106_107_108`<br>**T12** `test_us107_search_all_accounts`<br>**T13** `test_directory_does_not_present_removed_volunteer_role_as_current`<br>**T14** `test_removed_staff_profile_links` |
| [`tests/test_identity.py`](../tests/test_identity.py) | **T15** `test_roleless_assignments`<br>**T16** `test_account_removal_boundaries` |

[Back to index](#user-story-implementation-index)

## US-106

**[View my Volunteer profile](specs/05%20User%20stories/Epic%201%20User%20management%20Registration%2C%20profiles%2C%20roles%20and%20permissions/US-106-view-my-volunteer-profile.md)**

Load the signed-in volunteer’s availability, eligibility and limits. Both editor tabs refer to the same profile.

| Source file | Functions, methods and classes |
| --- | --- |
| [`src/volunteers/views.py`](../src/volunteers/views.py) | `work`, `load_month`, `edit` |
| [`src/accounts/access.py`](../src/accounts/access.py) | `protected` |
| [`src/accounts/roles.py`](../src/accounts/roles.py) | `roles`, `permissions`, `grant` |
| [`src/activities/models.py`](../src/activities/models.py) | `ActivityTaskDefinition.__str__`, `ActivityTaskDefinition` |
| [`src/planning/monthly.py`](../src/planning/monthly.py) | `assigned_days` |
| [`src/static/calendar.js`](../src/static/calendar.js) | `selectedDates`, `displayMonth`, `refresh`, `showMonthState`, `setupAvailability`, `changeCount`, `updateDraft` |
| [`src/static/profile.js`](../src/static/profile.js) | `monthlyLimits`, `month`, `valid`, `render`, `edit`, `load`, `reset`, `summary`, `validate` |
| [`src/validation/monthly.py`](../src/validation/monthly.py) | `MonthlyComparison`, `MonthlyComparison.exceeded`, `MonthlyComparison.difference` |
| [`src/volunteers/forms.py`](../src/volunteers/forms.py) | `PeriodForm`, `AvailabilityForm`, `AvailabilityForm.__init__`, `AvailabilityForm.parse_dates`, `AvailabilityForm.clean`, `AvailabilityForm.clean_changes`, `limit_signer`, `TasksForm`, `TasksForm.__init__` |
| [`src/volunteers/models.py`](../src/volunteers/models.py) | `Volunteer`, `Volunteer.current`, `MonthLimit`, `AvailableDate`, `Eligibility` |

**Templates** · [`src/templates/calendar.html`](../src/templates/calendar.html), [`src/templates/calendar_key.html`](../src/templates/calendar_key.html), [`src/templates/comparison.html`](../src/templates/comparison.html), [`src/templates/fields.html`](../src/templates/fields.html), [`src/templates/overview.html`](../src/templates/overview.html), [`src/templates/profile_limit.html`](../src/templates/profile_limit.html), [`src/templates/profile_tabs.html`](../src/templates/profile_tabs.html), [`src/templates/work.html`](../src/templates/work.html)

### US-106 acceptance coverage

| Criterion | Coverage | Tests | Evidence |
| --- | --- | --- |
| **AC-01** View my Volunteer profile | Covered | [T4](../tests/test_profile_panel.py#L27), [T6](../tests/test_volunteers.py#L16), [T8](../tests/test_profile_scenarios.py#L37) | A dual-role owner sees their own name, selected task and saved monthly maximum across the profile tabs. |
| **AC-02** Coordinator without a Volunteer role | Covered | [T1](../tests/test_accounts.py#L96), [T6](../tests/test_volunteers.py#L16) | Personal access is denied without an active Volunteer role, including after revocation. |
| **AC-03** No eligible tasks | Covered | [T2](../tests/test_epic2.py#L27), [T6](../tests/test_volunteers.py#L16) | Checks the empty eligibility message. |
| **AC-04** No monthly maximum set | Covered | [T3](../tests/test_epic2.py#L121), [T6](../tests/test_volunteers.py#L16) | Checks the unset maximum message. |
| **AC-05** Monthly maximum set to zero | Covered | [T6](../tests/test_volunteers.py#L16) | Checks the explicit zero display. |
| **AC-06** Profile unavailable | Covered | [T7](../tests/test_volunteers.py#L360) | A failed profile lookup hides tasks and limits on both tabs. Checks the notice, retry link and restored data after retry. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_accounts.py`](../tests/test_accounts.py) | **T1** `test_us104_105_111` |
| [`tests/test_epic2.py`](../tests/test_epic2.py) | **T2** `test_us201_configuration_changes`<br>**T3** `test_us203_live_comparison` |
| [`tests/test_profile_panel.py`](../tests/test_profile_panel.py) | **T4** `test_tasks_tab`<br>**T5** `test_combined_months` (Supports AC-01) |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | **T6** `test_us106_107_108`<br>**T7** `test_owner_profile_unavailable` |
| [`tests/test_profile_scenarios.py`](../tests/test_profile_scenarios.py) | **T8** `test_profile_reads` |

[Back to index](#user-story-implementation-index)

## US-107

**[Find users and view their profiles](specs/05%20User%20stories/Epic%201%20User%20management%20Registration%2C%20profiles%2C%20roles%20and%20permissions/US-107-view-another-volunteers-profile.md)**

Search account names and follow current role links to read-only profiles. Retained profiles require current membership.

| Source file | Functions, methods and classes |
| --- | --- |
| [`src/volunteers/views.py`](../src/volunteers/views.py) | `directory`, `focus_key`, `select_period`, `load_month`, `profile` |
| [`src/accounts/access.py`](../src/accounts/access.py) | `protected` |
| [`src/accounts/models.py`](../src/accounts/models.py) | `identity`, `Coordinator`, `Administrator`, `User` |
| [`src/accounts/roles.py`](../src/accounts/roles.py) | `roles`, `permissions` |
| [`src/activities/models.py`](../src/activities/models.py) | `ActivityTaskDefinition.__str__`, `ActivityTaskDefinition` |
| [`src/planning/monthly.py`](../src/planning/monthly.py) | `assigned_days` |
| [`src/planning/overview.py`](../src/planning/overview.py) | `month_key`, `adjacent` |
| [`src/validation/monthly.py`](../src/validation/monthly.py) | `MonthlyComparison`, `MonthlyComparison.exceeded`, `MonthlyComparison.difference` |
| [`src/volunteers/forms.py`](../src/volunteers/forms.py) | `PeriodForm` |
| [`src/volunteers/models.py`](../src/volunteers/models.py) | `Volunteer`, `MonthLimit`, `AvailableDate`, `Eligibility` |

**Templates** · [`src/templates/calendar_key.html`](../src/templates/calendar_key.html), [`src/templates/comparison.html`](../src/templates/comparison.html), [`src/templates/directory.html`](../src/templates/directory.html), [`src/templates/overview.html`](../src/templates/overview.html), [`src/templates/period.html`](../src/templates/period.html), [`src/templates/profile.html`](../src/templates/profile.html), [`src/templates/profile_calendar.html`](../src/templates/profile_calendar.html), [`src/templates/profile_limit.html`](../src/templates/profile_limit.html), [`src/templates/profile_tabs.html`](../src/templates/profile_tabs.html)

**Supporting files** · [`src/accounts/migrations/0004_name.py`](../src/accounts/migrations/0004_name.py), [`src/accounts/migrations/0006_directory_access.py`](../src/accounts/migrations/0006_directory_access.py) (`directory_access`, `restore_access`)

### US-107 acceptance coverage

| Criterion | Coverage | Tests | Evidence |
| --- | --- | --- |
| **AC-01** View any existing profile | Covered | [T2](../tests/test_epic2.py#L152), [T3](../tests/test_epic2.py#L276), [T4](../tests/test_volunteers.py#L16), [T7](../tests/test_volunteers.py#L162), [T11](../tests/test_volunteers.py#L315) | Covers current profiles across viewer roles, read-only task and limit data, and email privacy under Q-019. |
| **AC-02** Exclude anonymised former users | Covered | [T8](../tests/test_volunteers.py#L183), [T12](../tests/test_identity.py#L178) | Original and dummy searches return nothing. Reopening the previously visible profile clears private details. |
| **AC-03** Find other users by name | Covered | [T6](../tests/test_volunteers.py#L125), [T9](../tests/test_volunteers.py#L284), [T10](../tests/test_volunteers.py#L302) | Checks ordering, partial names, self-exclusion, one row per account and current links under Q-019. |
| **AC-04** Clear a filter with no matches | Covered | [T6](../tests/test_volunteers.py#L125), [T13](../tests/test_live_workflows.py#L50) | Clearing a no-match search in Chromium restores the directory and resets the search field. |
| **AC-05** Return to the directory | Covered | [T4](../tests/test_volunteers.py#L16), [T7](../tests/test_volunteers.py#L162), [T13](../tests/test_live_workflows.py#L50) | Returning from a filtered profile restores the query and keyboard focus to the selected profile link. |
| **AC-06** Distinguish an empty list from unavailable information | Covered | [T1](../tests/test_epic2.py#L27), [T5](../tests/test_volunteers.py#L102), [T14](../tests/test_profile_scenarios.py#L37) | A failed maximum read leaves dates and workload available. Separate checks cover empty and failed task reads. |
| **AC-07** Show the monthly maximum | Covered | [T4](../tests/test_volunteers.py#L16), [T5](../tests/test_volunteers.py#L102), [T11](../tests/test_volunteers.py#L315), [T14](../tests/test_profile_scenarios.py#L37) | An unset maximum displays Geen maandlimiet on another profile, distinct from zero or a positive value. |
| **AC-08** Handle an unavailable profile | Covered | [T8](../tests/test_volunteers.py#L183), [T14](../tests/test_profile_scenarios.py#L37) | Failed directory lookup clears the name and fields. Retry restores the saved maximum. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic2.py`](../tests/test_epic2.py) | **T1** `test_us201_configuration_changes`<br>**T2** `test_us203_retained_profile`<br>**T3** `test_ux203_comparison_does_not_grant_personal_access` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | **T4** `test_us106_107_108`<br>**T5** `test_us107_independent_fields`<br>**T6** `test_us107_search_all_accounts`<br>**T7** `test_us107_profile_links`<br>**T8** `test_us107_anonymised_profiles`<br>**T9** `test_directory_does_not_present_removed_volunteer_role_as_current`<br>**T10** `test_removed_staff_profile_links`<br>**T11** `test_readonly_volunteer_tabs` |
| [`tests/test_identity.py`](../tests/test_identity.py) | **T12** `test_anonymised_identities` |
| [`tests/test_live_workflows.py`](../tests/test_live_workflows.py) | **T13** `test_directory_and_assisted_shortcuts` |
| [`tests/test_profile_scenarios.py`](../tests/test_profile_scenarios.py) | **T14** `test_profile_reads` |

[Back to index](#user-story-implementation-index)

## US-108

**[View my account details](specs/05%20User%20stories/Epic%201%20User%20management%20Registration%2C%20profiles%2C%20roles%20and%20permissions/US-108-view-my-account-details.md)**

Show the actor’s own email and roles even when the actor is assisting another volunteer.

| Source file | Functions, methods and classes |
| --- | --- |
| [`src/accounts/views.py`](../src/accounts/views.py) | `account` |
| [`src/accounts/access.py`](../src/accounts/access.py) | `labels`, `protected` |
| [`src/accounts/models.py`](../src/accounts/models.py) | `User` |
| [`src/accounts/roles.py`](../src/accounts/roles.py) | `roles`, `permissions` |

**Templates** · [`src/templates/account.html`](../src/templates/account.html), [`src/templates/base.html`](../src/templates/base.html)

**Supporting files** · [`src/accounts/copy.py`](../src/accounts/copy.py)

### US-108 acceptance coverage

| Criterion | Coverage | Tests | Evidence |
| --- | --- | --- |
| **AC-01** View my account details | Covered | [T2](../tests/test_volunteers.py#L16), [T3](../tests/test_volunteers.py#L51), [T4](../tests/test_live_workflows.py#L50) | The header action opens a read-only page with the multi-role actor’s name, email and complete role list. |
| **AC-02** Restrict account details to the signed-in user | Covered | [T1](../tests/test_accounts.py#L96), [T3](../tests/test_volunteers.py#L51), [T5](../tests/test_identity.py#L75) | Account details belong to the actor across role combinations. Assistance and management hide the target’s email. |
| **AC-03** Keep the login email read-only in the first release | Covered | [T6](../tests/test_identity.py#L120) | No editor appears and a direct POST returns 405 without changing account data. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_accounts.py`](../tests/test_accounts.py) | **T1** `test_us104_105_111` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | **T2** `test_us106_107_108`<br>**T3** `test_us110` |
| [`tests/test_live_workflows.py`](../tests/test_live_workflows.py) | **T4** `test_directory_and_assisted_shortcuts` |
| [`tests/test_identity.py`](../tests/test_identity.py) | **T5** `test_role_navigation`<br>**T6** `test_account_is_read_only` |

[Back to index](#user-story-implementation-index)

## US-109

**[Apply permissions across roles (retired)](specs/05%20User%20stories/Epic%201%20User%20management%20Registration%2C%20profiles%2C%20roles%20and%20permissions/US-109-retired-apply-permissions-across-roles.md)**

BR-010 governs the combined grants. [US-111](#us-111) owns the landing page. The original AC-01 through AC-03 remain authorization scenarios. The tests below exercise related paths, including the historical combined-role regression.

| Source file | Functions, methods and classes |
| --- | --- |
| [`src/accounts/roles.py`](../src/accounts/roles.py) | `permissions`, `roles` |
| [`src/accounts/access.py`](../src/accounts/access.py) | `protected` |
| [`src/accounts/management_views.py`](../src/accounts/management_views.py) | `manage` |
| [`src/accounts/views.py`](../src/accounts/views.py) | `overview` |
| [`src/planning/views.py`](../src/planning/views.py) | `edit` |
| [`src/volunteers/views.py`](../src/volunteers/views.py) | `work` |

**Templates** · [`src/templates/denied.html`](../src/templates/denied.html), [`src/templates/overview.html`](../src/templates/overview.html), [`src/templates/work.html`](../src/templates/work.html)

### US-109 acceptance coverage

| Criterion | Coverage | Tests | Evidence |
| --- | --- | --- |
| **AC-01** Apply permissions across roles | Covered | [T2](../tests/test_assignments.py#L182), [T3](../tests/test_profile_scenarios.py#L67) | A dual-role login saves personal availability and completes a planning assignment in one session. |
| **AC-02** No role grants access | Covered | [T1](../tests/test_accounts.py#L126) | Self-elevation returns 403 and leaves both existing roles intact. |
| **AC-03** Combined access on one landing page | Covered | [T1](../tests/test_accounts.py#L126), [T3](../tests/test_profile_scenarios.py#L67) | From the combined overview, planning links lead to the operational assignment form. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_accounts.py`](../tests/test_accounts.py) | **T1** `test_us109_111_combined` |
| [`tests/test_assignments.py`](../tests/test_assignments.py) | **T2** `test_access_and_self_assignment` |
| [`tests/test_profile_scenarios.py`](../tests/test_profile_scenarios.py) | **T3** `test_dual_role_workflow` |

[Back to index](#user-story-implementation-index)

## US-110

**[Act on behalf of a Volunteer](specs/05%20User%20stories/Epic%201%20User%20management%20Registration%2C%20profiles%2C%20roles%20and%20permissions/US-110-act-on-behalf-of-a-volunteer.md)**

Resolve the volunteer from the assistance URL while preserving the coordinator’s identity. Both planning tabs remain read-only.

| Source file | Functions, methods and classes |
| --- | --- |
| [`src/volunteers/views.py`](../src/volunteers/views.py) | `work`, `directory`, `select_period`, `load_month`, `profile`, `update`, `edit`, `planning_page` |
| [`src/accounts/access.py`](../src/accounts/access.py) | `protected` |
| [`src/accounts/models.py`](../src/accounts/models.py) | `Coordinator` |
| [`src/accounts/roles.py`](../src/accounts/roles.py) | `roles`, `permissions` |
| [`src/accounts/views.py`](../src/accounts/views.py) | `access_state` |
| [`src/activities/models.py`](../src/activities/models.py) | `ActivityTaskDefinition.__str__`, `ActivityTaskDefinition` |
| [`src/activities/services.py`](../src/activities/services.py) | `schedule` |
| [`src/planning/monthly.py`](../src/planning/monthly.py) | `assigned_days` |
| [`src/planning/overview.py`](../src/planning/overview.py) | `personal_schedule`, `review` |
| [`src/static/app.js`](../src/static/app.js) | `checkAccess` |
| [`src/static/calendar.js`](../src/static/calendar.js) | `setupAvailability`, `selectedDates`, `displayMonth`, `refresh`, `showMonthState`, `changeCount`, `updateDraft` |
| [`src/static/profile.js`](../src/static/profile.js) | `monthlyLimits`, `month`, `valid`, `render`, `edit`, `load`, `reset`, `summary`, `validate` |
| [`src/validation/monthly.py`](../src/validation/monthly.py) | `MonthlyComparison`, `MonthlyComparison.exceeded`, `MonthlyComparison.difference` |
| [`src/volunteers/forms.py`](../src/volunteers/forms.py) | `limit_signer`, `AvailabilityForm`, `TasksForm`, `TasksForm.__init__`, `TasksForm.clean`, `PeriodForm`, `AvailabilityForm.__init__`, `AvailabilityForm.parse_dates`, `AvailabilityForm.clean`, `AvailabilityForm.clean_changes`, `LimitForm`, `LimitForm.clean_days` |
| [`src/volunteers/models.py`](../src/volunteers/models.py) | `Volunteer`, `Volunteer.current`, `MonthLimit`, `AvailableDate`, `Eligibility` |

**Templates** · [`src/templates/activities/list.html`](../src/templates/activities/list.html), [`src/templates/base.html`](../src/templates/base.html), [`src/templates/calendar.html`](../src/templates/calendar.html), [`src/templates/calendar_key.html`](../src/templates/calendar_key.html), [`src/templates/comparison.html`](../src/templates/comparison.html), [`src/templates/denied.html`](../src/templates/denied.html), [`src/templates/planning/personal.html`](../src/templates/planning/personal.html), [`src/templates/profile.html`](../src/templates/profile.html), [`src/templates/profile_limit.html`](../src/templates/profile_limit.html), [`src/templates/profile_tabs.html`](../src/templates/profile_tabs.html), [`src/templates/section_link.html`](../src/templates/section_link.html), [`src/templates/sections.html`](../src/templates/sections.html), [`src/templates/work.html`](../src/templates/work.html)

**Supporting files** · [`src/accounts/migrations/0003_roles.py`](../src/accounts/migrations/0003_roles.py) (`provision`)

### US-110 acceptance coverage

| Criterion | Coverage | Tests | Evidence |
| --- | --- | --- |
| **AC-01** Act on behalf of a Volunteer | Covered | [T9](../tests/test_profile_panel.py#L105), [T11](../tests/test_volunteers.py#L51), [T21](../tests/test_profile_scenarios.py#L84) | A Coordinator with no other role assists an account that has never signed in. |
| **AC-02** Limits of delegated access | Covered | [T1](../tests/test_assignments.py#L182), [T4](../tests/test_epic2.py#L276), [T8](../tests/test_planning_checks.py#L155), [T11](../tests/test_volunteers.py#L51), [T12](../tests/test_volunteers.py#L87), [T17](../tests/test_volunteers.py#L315), [T21](../tests/test_profile_scenarios.py#L84) | A forged role change during assistance is denied and the target retains only Volunteer. |
| **AC-03** Identify the Volunteer throughout the session | Covered | [T3](../tests/test_epic2.py#L231), [T7](../tests/test_epic6.py#L79), [T11](../tests/test_volunteers.py#L51), [T15](../tests/test_volunteers.py#L260), [T22](../tests/test_live_workflows.py#L50) | Search and selection put the target in the banner and keep the actor in the account menu. |
| **AC-04** Confirm a save without notifying the Volunteer | Covered | [T5](../tests/test_epic4.py#L138), [T9](../tests/test_profile_panel.py#L105), [T11](../tests/test_volunteers.py#L51), [T14](../tests/test_volunteers.py#L219), [T21](../tests/test_profile_scenarios.py#L84) | Task, limit and date receipts name the target. Another profile remains unchanged and no email is sent. |
| **AC-05** Keep current values only | Covered | [T11](../tests/test_volunteers.py#L51), [T21](../tests/test_profile_scenarios.py#L84) | Captured writes during assisted reads and edits show current values and no additional history records. |
| **AC-06** Switch Volunteers or stop assisting | Covered | [T18](../tests/test_browser.py#L60), [T19](../tests/test_browser.py#L77), [T20](../tests/test_browser.py#L110) | Checks both names and saved limits, isolated drafts, the unchanged signed-in user and directory return with assistance cleared. |
| **AC-07** Restrict assistance to current Volunteers | Covered | [T2](../tests/test_epic2.py#L207), [T6](../tests/test_epic4.py#L173), [T10](../tests/test_volunteers.py#L16), [T13](../tests/test_volunteers.py#L183), [T14](../tests/test_volunteers.py#L219), [T16](../tests/test_volunteers.py#L284) | Stale saves are refused after role loss or anonymisation. Q-019 also blocks reading a revoked profile. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_assignments.py`](../tests/test_assignments.py) | **T1** `test_access_and_self_assignment` |
| [`tests/test_epic2.py`](../tests/test_epic2.py) | **T2** `test_assistance_access_ends_on_role_loss`<br>**T3** `test_assisted_period_navigation`<br>**T4** `test_ux203_comparison_does_not_grant_personal_access` |
| [`tests/test_epic4.py`](../tests/test_epic4.py) | **T5** `test_us403_failure_retry_and_access`<br>**T6** `test_us403_anonymisation_clears_target` |
| [`tests/test_epic6.py`](../tests/test_epic6.py) | **T7** `test_assisted_month_uses_target_and_current_data` |
| [`tests/test_planning_checks.py`](../tests/test_planning_checks.py) | **T8** `test_operational_access_only` |
| [`tests/test_profile_panel.py`](../tests/test_profile_panel.py) | **T9** `test_assisted_combined_draft` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | **T10** `test_us106_107_108`<br>**T11** `test_us110`<br>**T12** `test_personal_isolation`<br>**T13** `test_us107_anonymised_profiles`<br>**T14** `test_assisted_calendar`<br>**T15** `test_assisted_planning`<br>**T16** `test_directory_does_not_present_removed_volunteer_role_as_current`<br>**T17** `test_readonly_volunteer_tabs` |
| [`tests/test_browser.py`](../tests/test_browser.py) | **T18** `test_switch_volunteer_and_stop`<br>**T19** `test_switch_discards_only_after_confirmation`<br>**T20** `test_stop_without_saving` |
| [`tests/test_profile_scenarios.py`](../tests/test_profile_scenarios.py) | **T21** `test_assisted_edits` |
| [`tests/test_live_workflows.py`](../tests/test_live_workflows.py) | **T22** `test_directory_and_assisted_shortcuts` |

[Back to index](#user-story-implementation-index)

## US-111

**[Log in to the shared landing page](specs/05%20User%20stories/Epic%201%20User%20management%20Registration%2C%20profiles%2C%20roles%20and%20permissions/US-111-log-in.md)**

Authenticate by email, check the combined grants and render the shared overview. Recheck access on private requests.

| Source file | Functions, methods and classes |
| --- | --- |
| [`src/accounts/views.py`](../src/accounts/views.py) | `sign_in`, `sign_out`, `overview`, `access_state` |
| [`src/accounts/access.py`](../src/accounts/access.py) | `protected` |
| [`src/accounts/forms.py`](../src/accounts/forms.py) | `EmailForm`, `password`, `LoginForm` |
| [`src/accounts/models.py`](../src/accounts/models.py) | `identity`, `UserManager`, `UserManager.get_by_natural_key`, `User`, `User.Status`, `User.save`, `User._get_session_auth_hash` |
| [`src/accounts/roles.py`](../src/accounts/roles.py) | `roles`, `permissions`, `revoke` |
| [`src/reporting/temporary.py`](../src/reporting/temporary.py) | `discard`, `clear_session` |
| [`src/static/app.js`](../src/static/app.js) | `checkAccess` |

**Templates** · [`src/templates/base.html`](../src/templates/base.html), [`src/templates/denied.html`](../src/templates/denied.html), [`src/templates/fields.html`](../src/templates/fields.html), [`src/templates/overview.html`](../src/templates/overview.html), [`src/templates/public.html`](../src/templates/public.html)

**Supporting files** · [`src/accounts/copy.py`](../src/accounts/copy.py), [`src/accounts/management/commands/bootstrap_admin.py`](../src/accounts/management/commands/bootstrap_admin.py) (`Command`, `Command.add_arguments`, `Command.handle`), [`src/accounts/migrations/0001_initial.py`](../src/accounts/migrations/0001_initial.py), [`src/accounts/migrations/0002_profiles.py`](../src/accounts/migrations/0002_profiles.py), [`src/accounts/migrations/0003_roles.py`](../src/accounts/migrations/0003_roles.py) (`provision`), [`src/accounts/migrations/0004_name.py`](../src/accounts/migrations/0004_name.py), [`src/config/settings.py`](../src/config/settings.py)

### US-111 acceptance coverage

| Criterion | Coverage | Tests | Evidence |
| --- | --- | --- |
| **AC-01** One assigned role | Covered | [T1](../tests/test_accounts.py#L26), [T4](../tests/test_accounts.py#L96), [T15](../tests/test_volunteers.py#L16), [T20](../tests/test_identity.py#L75) | Each single role reaches the same overview and only its authorised routes and tabs. |
| **AC-02** Multiple assigned roles | Covered | [T4](../tests/test_accounts.py#L96), [T5](../tests/test_accounts.py#L126), [T20](../tests/test_identity.py#L75) | All combined role sets receive the union of permitted tabs and route access after password login. |
| **AC-03** No assigned role | Covered | [T2](../tests/test_accounts.py#L40), [T21](../tests/test_identity.py#L30), [T22](../tests/test_identity.py#L220) | Registration and final-role removal both produce the complete roleless notice and prevent overview access. |
| **AC-04** Invalid credentials | Covered | [T6](../tests/test_accounts.py#L145) | Incorrect and unknown credentials return the same error on the login form without echoing the password. |
| **AC-05** Navigate by task | Covered | [T5](../tests/test_accounts.py#L126), [T16](../tests/test_volunteers.py#L125), [T20](../tests/test_identity.py#L75) | All seven role sets have ordered, unique tabs and a single account action in the header. |
| **AC-06** Apply permission changes immediately | Covered | [T4](../tests/test_accounts.py#L96), [T8](../tests/test_accounts.py#L208), [T10](../tests/test_assignments.py#L230), [T23](../tests/test_live_workflows.py#L93), [T25](../tests/test_report_review.py#L53) | Two open sessions automatically gain and lose management access while keeping personal access. |
| **AC-07** Recheck every action | Covered | [T5](../tests/test_accounts.py#L126), [T10](../tests/test_assignments.py#L230), [T11](../tests/test_profile_panel.py#L105), [T12](../tests/test_report_review.py#L342), [T24](../tests/test_profile_scenarios.py#L123) | A previously opened task form returns Geen toegang after revocation. Eligibility stays intact and administration remains available. |
| **AC-08** Sign out after removal of the last role | Covered | [T4](../tests/test_accounts.py#L96), [T23](../tests/test_live_workflows.py#L93) | Both sessions clear protected content and return to login. Fresh attempts receive the roleless notice. |
| **AC-09** Give every signed-in user directory access | Covered | [T5](../tests/test_accounts.py#L126), [T16](../tests/test_volunteers.py#L125), [T17](../tests/test_volunteers.py#L162), [T18](../tests/test_volunteers.py#L183), [T19](../tests/test_volunteers.py#L315) | Covers directory access across roles, profile privacy and hidden anonymised identities under Q-019. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_accounts.py`](../tests/test_accounts.py) | **T1** `test_bootstrap`<br>**T2** `test_us101_102_registration`<br>**T3** `test_us103_self_removal` (Supports AC-08)<br>**T4** `test_us104_105_111`<br>**T5** `test_us109_111_combined`<br>**T6** `test_us111_invalid`<br>**T7** `test_us112` (Supports AC-01)<br>**T8** `test_us105_self_demotion`<br>**T9** `test_us111_missing_fields` (Supports AC-04) |
| [`tests/test_assignments.py`](../tests/test_assignments.py) | **T10** `test_stale_interval_role_loss_and_unavailable_list` |
| [`tests/test_profile_panel.py`](../tests/test_profile_panel.py) | **T11** `test_assisted_combined_draft` |
| [`tests/test_report_review.py`](../tests/test_report_review.py) | **T12** `test_access_ends_on_role_loss_logout_or_anonymisation`<br>**T25** `test_coordinator_only_access_and_revocation` |
| [`tests/test_setup.py`](../tests/test_setup.py) | **T13** `test_landing` (Supports AC-01)<br>**T14** `test_local_accounts` (Supports AC-01) |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | **T15** `test_us106_107_108`<br>**T16** `test_us107_search_all_accounts`<br>**T17** `test_us107_profile_links`<br>**T18** `test_us107_anonymised_profiles`<br>**T19** `test_readonly_volunteer_tabs` |
| [`tests/test_identity.py`](../tests/test_identity.py) | **T20** `test_role_navigation`<br>**T21** `test_registration_gate`<br>**T22** `test_roleless_assignments` |
| [`tests/test_live_workflows.py`](../tests/test_live_workflows.py) | **T23** `test_permission_poll` |
| [`tests/test_profile_scenarios.py`](../tests/test_profile_scenarios.py) | **T24** `test_denied_edits` |

[Back to index](#user-story-implementation-index)

## US-112

**[Reset my forgotten password](specs/05%20User%20stories/Epic%201%20User%20management%20Registration%2C%20profiles%2C%20roles%20and%20permissions/US-112-reset-my-password.md)**

Send a link to an eligible account without revealing delivery status. Validate the token again on save and consume all outstanding links.

| Source file | Functions, methods and classes |
| --- | --- |
| [`src/accounts/views.py`](../src/accounts/views.py) | `recovery`, `digest`, `reset` |
| [`src/accounts/forms.py`](../src/accounts/forms.py) | `EmailForm`, `password`, `ResetForm`, `ResetForm.__init__`, `ResetForm.clean_new`, `ResetForm.clean` |
| [`src/accounts/models.py`](../src/accounts/models.py) | `identity`, `User`, `User.Status`, `User.save`, `User._get_session_auth_hash`, `ResetLink` |
| [`src/config/mail.py`](../src/config/mail.py) | `LocalOutbox`, `LocalOutbox.send_messages`, `GmailBackend`, `GmailBackend.open`, `GmailBackend.ssl_context` |

**Templates** · [`src/templates/email/demo_body.txt`](../src/templates/email/demo_body.txt), [`src/templates/email/demo_subject.txt`](../src/templates/email/demo_subject.txt), [`src/templates/fields.html`](../src/templates/fields.html), [`src/templates/public.html`](../src/templates/public.html), [`src/templates/reset_email.txt`](../src/templates/reset_email.txt)

**Supporting files** · [`src/accounts/copy.py`](../src/accounts/copy.py), [`src/accounts/management/commands/mail_demo.py`](../src/accounts/management/commands/mail_demo.py) (`gmail_error`, `Command`, `Command.add_arguments`, `Command.handle`), [`src/accounts/migrations/0005_reservation_resetlink.py`](../src/accounts/migrations/0005_reservation_resetlink.py), [`src/config/settings.py`](../src/config/settings.py)

### US-112 acceptance coverage

| Criterion | Coverage | Tests | Evidence |
| --- | --- | --- |
| **AC-01** Request a reset | Covered | [T1](../tests/test_accounts.py#L153), [T2](../tests/test_accounts.py#L177), [T16](../tests/test_identity.py#L240) | The login recovery link leads to a form rejecting missing and malformed email values. |
| **AC-02** Receive the email | Covered | [T1](../tests/test_accounts.py#L153), [T2](../tests/test_accounts.py#L177), [T16](../tests/test_identity.py#L240) | Checks recipient, validity, ignore instructions, existing credentials and active session after opening the link. |
| **AC-03** Choose a new password | Covered | [T1](../tests/test_accounts.py#L153), [T16](../tests/test_identity.py#L240) | A weak password shows the minimum length and the same token accepts corrected input. |
| **AC-04** Save and sign in | Covered | [T1](../tests/test_accounts.py#L153), [T16](../tests/test_identity.py#L240) | Checks full confirmation, session termination, previous password rejection and role restrictions after fresh login. |
| **AC-05** Protect account privacy | Covered | [T2](../tests/test_accounts.py#L177), [T3](../tests/test_accounts.py#L194), [T16](../tests/test_identity.py#L240) | Known and unknown addresses show the same complete notice. Only the known mailbox receives a link. |
| **AC-06** Recover from an unusable link | Covered | [T1](../tests/test_accounts.py#L153), [T2](../tests/test_accounts.py#L177), [T16](../tests/test_identity.py#L240) | Malformed tokens show the invalid-link notice and recovery link while preserving password and session. |
| **AC-07** Link expires while the reset form is open | Covered | [T2](../tests/test_accounts.py#L177), [T16](../tests/test_identity.py#L240) | Expiry after opening prevents the save, preserves access and offers a new link. |
| **AC-08** Require a fresh login on every device | Covered | [T1](../tests/test_accounts.py#L153) | Both sessions of the affected account lose protected access while a different account remains signed in. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_accounts.py`](../tests/test_accounts.py) | **T1** `test_us112`<br>**T2** `test_us112_expiry_and_q004`<br>**T3** `test_q003_delivery_failure` |
| [`tests/test_mail.py`](../tests/test_mail.py) | **T4** `test_preview_stays_local_with_gmail_configured` (Supports AC-02)<br>**T5** `test_gmail_self_send` (Supports AC-02)<br>**T6** `test_gmail_rejection` (Supports AC-02)<br>**T7** `test_gmail_diagnostics` (Supports AC-02)<br>**T8** `test_dns_failure` (Supports AC-02)<br>**T9** `test_local_error_is_separate` (Supports AC-02)<br>**T10** `test_quit_failure_after_acceptance` (Supports AC-02)<br>**T11** `test_implicit_tls` (Supports AC-02)<br>**T12** `test_no_credentials_without_tls` (Supports AC-02)<br>**T13** `test_external_recipient` (Supports AC-02)<br>**T14** `test_invalid_recipient_rejected_before_connection` (Supports AC-02)<br>**T15** `test_recipient_requires_explicit_send` (Supports AC-02) |
| [`tests/test_identity.py`](../tests/test_identity.py) | **T16** `test_recovery_journey` |

[Back to index](#user-story-implementation-index)

## US-201

**[Maintain task eligibility](specs/05%20User%20stories/Epic%202%20Volunteer%20management%20Eligible%20tasks%2C%20preferences%20and%20monthly%20commitments/US-201-maintain-task-eligibility.md)**

Validate the current catalogue and update selectable eligibility links while preserving unresolved references.

| Source file | Functions, methods and classes |
| --- | --- |
| [`src/volunteers/forms.py`](../src/volunteers/forms.py) | `TasksForm`, `TasksForm.__init__`, `TasksForm.clean`, `PeriodForm` |
| [`src/accounts/access.py`](../src/accounts/access.py) | `protected` |
| [`src/accounts/roles.py`](../src/accounts/roles.py) | `roles`, `permissions`, `grant` |
| [`src/accounts/views.py`](../src/accounts/views.py) | `access_state` |
| [`src/activities/models.py`](../src/activities/models.py) | `ActivityTaskDefinition`, `ActivityTaskDefinition.__str__` |
| [`src/planning/assignments.py`](../src/planning/assignments.py) | `eligible` |
| [`src/planning/models.py`](../src/planning/models.py) | `Assignment.save` |
| [`src/volunteers/models.py`](../src/volunteers/models.py) | `Volunteer.current`, `Eligibility` |
| [`src/volunteers/views.py`](../src/volunteers/views.py) | `update`, `edit`, `work` |

**Templates** · [`src/templates/fields.html`](../src/templates/fields.html), [`src/templates/profile_tabs.html`](../src/templates/profile_tabs.html), [`src/templates/section_link.html`](../src/templates/section_link.html), [`src/templates/work.html`](../src/templates/work.html)

**Browser** · [`src/static/calendar.js`](../src/static/calendar.js)

**Supporting files** · [`src/activities/migrations/0002_defaults.py`](../src/activities/migrations/0002_defaults.py) (`provision`), [`src/activities/migrations/0003_activitytaskdefinition_retired.py`](../src/activities/migrations/0003_activitytaskdefinition_retired.py), [`src/volunteers/migrations/0001_initial.py`](../src/volunteers/migrations/0001_initial.py)

### US-201 acceptance coverage

| Criterion | Coverage | Tests | Evidence |
| --- | --- | --- |
| **AC-01** Maintain my eligible task types | Covered | [T5](../tests/test_epic2.py#L27), [T8](../tests/test_profile_panel.py#L27), [T12](../tests/test_volunteers.py#L315) | Tests exact task identity, duplicate submissions, retained links and selected values on both views. |
| **AC-02** Allow an empty current eligibility selection | Covered | [T4](../tests/test_domain.py#L30), [T5](../tests/test_epic2.py#L27), [T9](../tests/test_volunteers.py#L16) | Clearing current choices preserves unresolved links. Empty choices display correctly and eligibility still gates assignment. |
| **AC-03** Maintain eligibility on behalf of a Volunteer | Covered | [T10](../tests/test_volunteers.py#L51), [T13](../tests/test_profile_scenarios.py#L84) | The named receipt, saved eligibility and unchanged second profile identify the assisted target. |
| **AC-04** Enforce editing permissions | Covered | [T5](../tests/test_epic2.py#L27), [T10](../tests/test_volunteers.py#L51), [T12](../tests/test_volunteers.py#L315), [T14](../tests/test_profile_scenarios.py#L123) | A Coordinator without Volunteer cannot save personal eligibility or create a personal profile. |
| **AC-05** Preserve existing assignments | Covered | [T2](../tests/test_assignments.py#L115), [T4](../tests/test_domain.py#L30), [T10](../tests/test_volunteers.py#L51) | Existing work survives removal and new or changed placements require eligibility. |
| **AC-06** Respect changes to task configuration | Covered | [T1](../tests/test_assignments.py#L88), [T5](../tests/test_epic2.py#L27) | Tests missing, renamed and retired definitions, unchanged retained IDs and eligibility by identity. |
| **AC-07** Reject unauthorised or invalid saves | Covered | [T5](../tests/test_epic2.py#L27), [T10](../tests/test_volunteers.py#L51), [T11](../tests/test_volunteers.py#L183), [T14](../tests/test_profile_scenarios.py#L123) | Invalid selection, lost authority and unavailable targets preserve eligibility and show errors. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_assignments.py`](../tests/test_assignments.py) | **T1** `test_retained_identity_and_empty_states`<br>**T2** `test_replace_atomic_and_preserve_original` |
| [`tests/test_domain.py`](../tests/test_domain.py) | **T3** `test_default_provisioning` (Supports AC-01)<br>**T4** `test_us104_105_profile_restoration_and_assignment_protection` |
| [`tests/test_epic2.py`](../tests/test_epic2.py) | **T5** `test_us201_configuration_changes`<br>**T6** `test_failed_writes` (Supports AC-07)<br>**T7** `test_us201_atomic_replacement` (Supports AC-01, AC-07) |
| [`tests/test_profile_panel.py`](../tests/test_profile_panel.py) | **T8** `test_tasks_tab` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | **T9** `test_us106_107_108`<br>**T10** `test_us110`<br>**T11** `test_us107_anonymised_profiles`<br>**T12** `test_readonly_volunteer_tabs` |
| [`tests/test_profile_scenarios.py`](../tests/test_profile_scenarios.py) | **T13** `test_assisted_edits`<br>**T14** `test_denied_edits` |

[Back to index](#user-story-implementation-index)

## US-202

**[Maintain monthly commitment](specs/05%20User%20stories/Epic%202%20Volunteer%20management%20Eligible%20tasks%2C%20preferences%20and%20monthly%20commitments/US-202-maintain-monthly-commitment.md)**

Validate each edited month against its signed original value. Zero and removal have different meanings.

| Source file | Functions, methods and classes |
| --- | --- |
| [`src/volunteers/forms.py`](../src/volunteers/forms.py) | `AvailabilityForm.clean_changes`, `limit_signer`, `AvailabilityForm`, `PeriodForm`, `LimitForm`, `LimitForm.clean_days`, `AvailabilityForm.__init__`, `AvailabilityForm.parse_dates`, `AvailabilityForm.clean` |
| [`src/accounts/access.py`](../src/accounts/access.py) | `protected` |
| [`src/accounts/roles.py`](../src/accounts/roles.py) | `roles`, `permissions`, `grant` |
| [`src/accounts/views.py`](../src/accounts/views.py) | `access_state` |
| [`src/static/calendar.js`](../src/static/calendar.js) | `displayMonth`, `setupAvailability`, `updateDraft`, `selectedDates`, `refresh`, `showMonthState`, `changeCount` |
| [`src/static/profile.js`](../src/static/profile.js) | `monthlyLimits`, `month`, `valid`, `render`, `edit`, `load`, `reset`, `summary`, `validate` |
| [`src/volunteers/models.py`](../src/volunteers/models.py) | `Volunteer.current`, `VolunteerAvailabilityList`, `MonthLimit` |
| [`src/volunteers/views.py`](../src/volunteers/views.py) | `select_period`, `load_month`, `update`, `edit`, `work` |

**Templates** · [`src/templates/calendar.html`](../src/templates/calendar.html), [`src/templates/calendar_key.html`](../src/templates/calendar_key.html), [`src/templates/fields.html`](../src/templates/fields.html), [`src/templates/period.html`](../src/templates/period.html), [`src/templates/profile_limit.html`](../src/templates/profile_limit.html), [`src/templates/profile_tabs.html`](../src/templates/profile_tabs.html), [`src/templates/section_link.html`](../src/templates/section_link.html), [`src/templates/work.html`](../src/templates/work.html)

**Supporting files** · [`src/volunteers/migrations/0001_initial.py`](../src/volunteers/migrations/0001_initial.py)

### US-202 acceptance coverage

| Criterion | Coverage | Tests | Evidence |
| --- | --- | --- |
| **AC-01** Set a monthly maximum | Covered | [T1](../tests/test_epic2.py#L65), [T3](../tests/test_epic2.py#L121) | January saves four and reloads the value in the editor and comparison. |
| **AC-02** Modify an existing monthly maximum | Covered | [T1](../tests/test_epic2.py#L65) | Updating January to three leaves February at two. |
| **AC-03** Distinguish zero from no maximum | Covered | [T1](../tests/test_epic2.py#L65), [T8](../tests/test_profile_panel.py#L60) | Zero persists and displays as a real maximum. |
| **AC-04** Remove a monthly maximum | Covered | [T1](../tests/test_epic2.py#L65), [T8](../tests/test_profile_panel.py#L60) | Removing zero deletes the entry and displays the unset state. |
| **AC-05** Maintain a monthly commitment on behalf of a Volunteer | Covered | [T1](../tests/test_epic2.py#L65), [T6](../tests/test_epic2.py#L231), [T11](../tests/test_profile_panel.py#L105), [T12](../tests/test_volunteers.py#L51) | Checks target isolation, month, named removal confirmation and authenticated actor. |
| **AC-06** Validate input | Covered | [T2](../tests/test_epic2.py#L94), [T9](../tests/test_profile_panel.py#L83) | Invalid numbers and months produce errors without changing saved values. |
| **AC-07** Preserve assignments and revalidate the monthly limit | Covered | [T3](../tests/test_epic2.py#L121), [T7](../tests/test_planning_checks.py#L132), [T14](../tests/test_profile_scenarios.py#L155) | Reducing three days to two triggers a warning. Raising or removing the maximum clears it without losing work. |
| **AC-08** Enforce editing permissions | Covered | [T1](../tests/test_epic2.py#L65), [T5](../tests/test_epic2.py#L207), [T11](../tests/test_profile_panel.py#L105), [T13](../tests/test_volunteers.py#L315) | Tests administrator denial, stale authority, read-only writes and retained data. |
| **AC-09** Keep current values | Covered | [T1](../tests/test_epic2.py#L65), [T8](../tests/test_profile_panel.py#L60), [T15](../tests/test_profile_scenarios.py#L84) | Repeated saves replace the current maximum without inserting separate history. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic2.py`](../tests/test_epic2.py) | **T1** `test_us202_period_and_removal`<br>**T2** `test_us202_invalid_input`<br>**T3** `test_us203_live_comparison`<br>**T4** `test_failed_writes` (Supports AC-02)<br>**T5** `test_assistance_access_ends_on_role_loss`<br>**T6** `test_assisted_period_navigation` |
| [`tests/test_planning_checks.py`](../tests/test_planning_checks.py) | **T7** `test_recheck_changes_and_failure` |
| [`tests/test_profile_panel.py`](../tests/test_profile_panel.py) | **T8** `test_combined_months`<br>**T9** `test_bad_limit_rejects_all_edits`<br>**T10** `test_stale_month_and_failed_write` (Supports AC-02)<br>**T11** `test_assisted_combined_draft` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | **T12** `test_us110`<br>**T13** `test_readonly_volunteer_tabs` |
| [`tests/test_profile_scenarios.py`](../tests/test_profile_scenarios.py) | **T14** `test_live_workload`<br>**T15** `test_assisted_edits` |

[Back to index](#user-story-implementation-index)

## US-203

**[View monthly assignment comparison](specs/05%20User%20stories/Epic%202%20Volunteer%20management%20Eligible%20tasks%2C%20preferences%20and%20monthly%20commitments/US-203-view-monthly-assignment-comparison.md)**

Compare distinct Belgian working days with the saved maximum. Keep unavailable data distinct from a count of zero.

| Source file | Functions, methods and classes |
| --- | --- |
| [`src/volunteers/views.py`](../src/volunteers/views.py) | `load_month`, `select_period`, `profile`, `edit`, `work`, `planning`, `planning_page` |
| [`src/accounts/access.py`](../src/accounts/access.py) | `protected` |
| [`src/accounts/roles.py`](../src/accounts/roles.py) | `roles`, `permissions` |
| [`src/planning/models.py`](../src/planning/models.py) | `Assignment` |
| [`src/planning/monthly.py`](../src/planning/monthly.py) | `assigned_days` |
| [`src/planning/overview.py`](../src/planning/overview.py) | `personal_schedule`, `review` |
| [`src/static/profile.js`](../src/static/profile.js) | `monthlyLimits`, `load` |
| [`src/validation/monthly.py`](../src/validation/monthly.py) | `MonthlyComparison`, `MonthlyComparison.exceeded`, `MonthlyComparison.difference` |
| [`src/volunteers/forms.py`](../src/volunteers/forms.py) | `PeriodForm` |
| [`src/volunteers/models.py`](../src/volunteers/models.py) | `Volunteer.current`, `MonthLimit` |

**Templates** · [`src/templates/comparison.html`](../src/templates/comparison.html), [`src/templates/period.html`](../src/templates/period.html), [`src/templates/planning/personal.html`](../src/templates/planning/personal.html), [`src/templates/profile_limit.html`](../src/templates/profile_limit.html), [`src/templates/work.html`](../src/templates/work.html)

### US-203 acceptance coverage

| Criterion | Coverage | Tests | Evidence |
| --- | --- | --- |
| **AC-01** View the monthly comparison | Covered | [T2](../tests/test_epic2.py#L121) | Three distinct days against four leaves one day. |
| **AC-02** Monthly maximum met | Covered | [T2](../tests/test_epic2.py#L121) | Exact equality is tested at three days against three with the limit-met status. |
| **AC-03** Monthly maximum exceeded | Covered | [T2](../tests/test_epic2.py#L121) | Three against two produces a one-day excess and preserves all assignments. |
| **AC-04** No monthly maximum | Covered | [T2](../tests/test_epic2.py#L121) | A missing maximum leaves the actual count and no comparison. |
| **AC-05** Explicit zero maximum | Covered | [T1](../tests/test_epic2.py#L65), [T2](../tests/test_epic2.py#L121) | Zero is met with no assignments and exceeded by one after the schedule is reduced. |
| **AC-06** Count distinct Belgian-local activity start dates | Covered | [T2](../tests/test_epic2.py#L121), [T10](../tests/test_epic4.py#L95), [T11](../tests/test_epic6.py#L47) | Checks same-day deduplication, Belgian midnight and overnight month boundaries. |
| **AC-07** Reflect current operational planning | Covered | [T2](../tests/test_epic2.py#L121), [T8](../tests/test_epic3.py#L188), [T9](../tests/test_epic3.py#L293), [T10](../tests/test_epic4.py#L95) | Changes to limits, assignments and occurrences update live day counts. |
| **AC-08** No assignments | Covered | [T2](../tests/test_epic2.py#L121), [T3](../tests/test_epic2.py#L152), [T5](../tests/test_epic2.py#L231) | Checks empty months and remaining capacity with and without a maximum. |
| **AC-09** Restrict access and isolate selection | Covered | [T3](../tests/test_epic2.py#L152), [T7](../tests/test_epic2.py#L276), [T14](../tests/test_volunteers.py#L183), [T15](../tests/test_volunteers.py#L315) | Tests selection isolation, hidden email, administrator restrictions and anonymised profile denial. |
| **AC-10** Distinguish unavailable data from zero | Covered | [T4](../tests/test_epic2.py#L176), [T12](../tests/test_epic6.py#L112) | Independent query failures show unavailable values and retry instead of a misleading balance. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic2.py`](../tests/test_epic2.py) | **T1** `test_us202_period_and_removal`<br>**T2** `test_us203_live_comparison`<br>**T3** `test_us203_retained_profile`<br>**T4** `test_us203_partial_failure`<br>**T5** `test_assisted_period_navigation`<br>**T6** `test_ux203_profile_to_personal_planning` (Supports AC-01)<br>**T7** `test_ux203_comparison_does_not_grant_personal_access` |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | **T8** `test_us302_304_removed_sources_and_monthly_counts`<br>**T9** `test_us308_same_day` |
| [`tests/test_epic4.py`](../tests/test_epic4.py) | **T10** `test_us402_overnight_and_restoration` |
| [`tests/test_epic6.py`](../tests/test_epic6.py) | **T11** `test_one_disclosure_per_occurrence_and_one_day_across_overnight_tasks`<br>**T12** `test_month_failure_offers_retry_without_false_zero` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | **T13** `test_us107_independent_fields` (Supports AC-10)<br>**T14** `test_us107_anonymised_profiles`<br>**T15** `test_readonly_volunteer_tabs` |

[Back to index](#user-story-implementation-index)

## US-301

**[Create an activity](specs/05%20User%20stories/Epic%203%20Activity%20management%20Activities%2C%20scheduled%20dates%20and%20required%20tasks/US-301-create-an-activity.md)**

Verify the preview and create every selected occurrence and its copied tasks in a single transaction.

| Source file | Functions, methods and classes |
| --- | --- |
| [`src/activities/views.py`](../src/activities/views.py) | `create`, `coordinator`, `back_to_planning` |
| [`src/accounts/access.py`](../src/accounts/access.py) | `protected` |
| [`src/accounts/roles.py`](../src/accounts/roles.py) | `roles`, `permissions` |
| [`src/activities/forms.py`](../src/activities/forms.py) | `ActivityForm`, `ActivityForm.clean`, `CreateForm`, `CreateForm.__init__`, `CreateForm.clean`, `CreateForm.clean_dates`, `clock` |
| [`src/activities/models.py`](../src/activities/models.py) | `ActivityDefinition`, `Activity`, `MannedActivityTask` |
| [`src/activities/services.py`](../src/activities/services.py) | `configuration`, `local_instant`, `interval`, `create_batch` |
| [`src/static/calendar.js`](../src/static/calendar.js) | `selectedDates`, `displayMonth`, `refresh`, `showSelection` |

**Templates** · [`src/templates/activities/create.html`](../src/templates/activities/create.html), [`src/templates/activities/error.html`](../src/templates/activities/error.html), [`src/templates/calendar.html`](../src/templates/calendar.html)

**Supporting files** · [`src/activities/migrations/0001_initial.py`](../src/activities/migrations/0001_initial.py), [`src/activities/migrations/0002_defaults.py`](../src/activities/migrations/0002_defaults.py) (`provision`), [`src/activities/migrations/0003_activitytaskdefinition_retired.py`](../src/activities/migrations/0003_activitytaskdefinition_retired.py), [`src/activities/migrations/0004_activitydefinition_retired.py`](../src/activities/migrations/0004_activitydefinition_retired.py), [`src/config/settings.py`](../src/config/settings.py)

### US-301 acceptance coverage

| Criterion | Coverage | Tests | Evidence |
| --- | --- | --- |
| **AC-01** Create one occurrence | Covered | [T2](../tests/test_epic3.py#L75), [T4](../tests/test_epic3.py#L125) | Checks occurrence identities, retained type, copied text and complete task snapshots. |
| **AC-02** Reject incomplete configuration | Covered | [T3](../tests/test_epic3.py#L101), [T9](../tests/test_epic3.py#L330) | Handles empty configuration and dangling links without partial rows. |
| **AC-03** Prevent simultaneous duplicates | Covered | [T10](../tests/test_epic3_concurrency.py#L10) | Two concurrent requests create just one batch with the expected task count. |
| **AC-04** Enforce Coordinator permissions | Covered | [T8](../tests/test_epic3.py#L310), [T11](../tests/test_operations.py#L36) | Both restricted roles are denied a valid unused interval and create no rows. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_domain.py`](../tests/test_domain.py) | **T1** `test_default_provisioning` (Supports AC-01) |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | **T2** `test_us301_303_305_batch_preview_and_snapshots`<br>**T3** `test_us301_q010_configuration_blocked_at_save`<br>**T4** `test_us301_q011_review_again`<br>**T5** `test_us305_tampering_and_batch_rollback` (Supports AC-01)<br>**T6** `test_us303_clock_changes` (Supports AC-01)<br>**T7** `test_us303_exact_duplicate_only` (Supports AC-03)<br>**T8** `test_epic3_unauthorized_requests`<br>**T9** `test_us301_broken_configuration_retry_keeps_batch` |
| [`tests/test_epic3_concurrency.py`](../tests/test_epic3_concurrency.py) | **T10** `test_competing_coordinators` |
| [`tests/test_operations.py`](../tests/test_operations.py) | **T11** `test_operational_denials` |

[Back to index](#user-story-implementation-index)

## US-302

**[Maintain an activity](specs/05%20User%20stories/Epic%203%20Activity%20management%20Activities%2C%20scheduled%20dates%20and%20required%20tasks/US-302-maintain-an-activity.md)**

Work from the scheduled copy so dates and staffing remain editable after catalogue changes.

| Source file | Functions, methods and classes |
| --- | --- |
| [`src/activities/views.py`](../src/activities/views.py) | `detail`, `coordinator`, `move`, `staff` |
| [`src/accounts/access.py`](../src/accounts/access.py) | `protected` |
| [`src/accounts/roles.py`](../src/accounts/roles.py) | `roles`, `permissions` |
| [`src/activities/forms.py`](../src/activities/forms.py) | `ActivityForm`, `ActivityForm.clean`, `MoveForm`, `MoveForm.__init__`, `MoveForm.clean`, `StaffingForm`, `StaffingForm.clean_required`, `StaffingForm.below_actual` |
| [`src/activities/models.py`](../src/activities/models.py) | `MannedActivityTask.filled`, `MannedActivityTask.occupants`, `MannedActivityTask.unfilled`, `Activity`, `MannedActivityTask` |
| [`src/activities/services.py`](../src/activities/services.py) | `schedule`, `change_staffing`, `interval`, `local_instant` |

**Templates** · [`src/templates/activities/detail.html`](../src/templates/activities/detail.html), [`src/templates/activities/edit.html`](../src/templates/activities/edit.html), [`src/templates/activities/error.html`](../src/templates/activities/error.html), [`src/templates/activities/interval.html`](../src/templates/activities/interval.html), [`src/templates/activities/tasks.html`](../src/templates/activities/tasks.html)

**Supporting files** · [`src/activities/migrations/0001_initial.py`](../src/activities/migrations/0001_initial.py), [`src/activities/migrations/0004_activitydefinition_retired.py`](../src/activities/migrations/0004_activitydefinition_retired.py)

### US-302 acceptance coverage

| Criterion | Coverage | Tests | Evidence |
| --- | --- | --- |
| **AC-01** Keep the same occurrence | Covered | [T1](../tests/test_epic3.py#L188), [T2](../tests/test_epic3.py#L218), [T4](../tests/test_epic3.py#L359), [T5](../tests/test_epic3.py#L469) | Only the selected copy changes and the shared staffing default stays intact. |
| **AC-02** Maintain an activity after configuration changes | Covered | [T1](../tests/test_epic3.py#L188), [T8](../tests/test_operations.py#L60) | Renaming source definitions and changing defaults leave all stored occurrence and task fields, IDs and displayed names intact. |
| **AC-03** Maintain planning after reporting | Covered | [T6](../tests/test_report_review.py#L285), [T7](../tests/test_report_review.py#L458) | The live schedule reflects edits to a reported occurrence while the original PDF remains byte-for-byte identical. |
| **AC-04** Enforce Coordinator permissions | Covered | [T3](../tests/test_epic3.py#L310), [T9](../tests/test_operations.py#L36) | Denied changes preserve both endpoints, staffing and assignments. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | **T1** `test_us302_304_removed_sources_and_monthly_counts`<br>**T2** `test_us306_307_coverage`<br>**T3** `test_epic3_unauthorized_requests`<br>**T4** `test_us302_306_308_identity_and_stale_routes`<br>**T5** `test_ux307_return_after_management` |
| [`tests/test_report_review.py`](../tests/test_report_review.py) | **T6** `test_download_exact_snapshot_and_printable_content`<br>**T7** `test_full_planning_after_publication` |
| [`tests/test_operations.py`](../tests/test_operations.py) | **T8** `test_configuration_and_duplicate_guards`<br>**T9** `test_operational_denials` |

[Back to index](#user-story-implementation-index)

## US-303

**[Schedule activity dates](specs/05%20User%20stories/Epic%203%20Activity%20management%20Activities%2C%20scheduled%20dates%20and%20required%20tasks/US-303-schedule-activity-dates.md)**

Validate each selected date, local clock transition and interval before committing the batch.

| Source file | Functions, methods and classes |
| --- | --- |
| [`src/activities/services.py`](../src/activities/services.py) | `create_batch`, `local_instant`, `interval`, `configuration` |
| [`src/accounts/access.py`](../src/accounts/access.py) | `protected` |
| [`src/accounts/roles.py`](../src/accounts/roles.py) | `roles`, `permissions` |
| [`src/activities/forms.py`](../src/activities/forms.py) | `clock`, `ActivityForm`, `ActivityForm.clean`, `CreateForm`, `CreateForm.__init__`, `CreateForm.clean_dates`, `CreateForm.clean` |
| [`src/activities/models.py`](../src/activities/models.py) | `Activity`, `MannedActivityTask` |
| [`src/activities/views.py`](../src/activities/views.py) | `coordinator`, `create` |
| [`src/static/calendar.js`](../src/static/calendar.js) | `selectedDates`, `displayMonth`, `refresh`, `showSelection` |

**Templates** · [`src/templates/activities/create.html`](../src/templates/activities/create.html), [`src/templates/calendar.html`](../src/templates/calendar.html)

**Supporting files** · [`src/activities/migrations/0001_initial.py`](../src/activities/migrations/0001_initial.py), [`src/config/formats/nl_BE/formats.py`](../src/config/formats/nl_BE/formats.py), [`src/config/settings.py`](../src/config/settings.py)

### US-303 acceptance coverage

| Criterion | Coverage | Tests | Evidence |
| --- | --- | --- |
| **AC-01** Schedule across a month boundary | Covered | [T1](../tests/test_epic3.py#L75) | Checks the overnight interval and attribution to the Belgian start date for availability and monthly counts. |
| **AC-02** Reject an invalid interval | Covered | [T3](../tests/test_epic3.py#L158), [T4](../tests/test_epic3.py#L171) | Equal and reversed times both fail without creating an occurrence. |
| **AC-03** Allow distinct overlapping occurrences | Covered | [T4](../tests/test_epic3.py#L171) | Permits overlapping starts and a different type at the same interval. |
| **AC-04** Block an exact duplicate | Covered | [T4](../tests/test_epic3.py#L171), [T7](../tests/test_epic3_concurrency.py#L10), [T9](../tests/test_operations.py#L60) | A staffing change does not bypass duplicate detection. A mixed batch leaves no partial occurrence or task rows. |
| **AC-05** Enforce Coordinator permissions | Covered | [T5](../tests/test_epic3.py#L310), [T10](../tests/test_operations.py#L36) | Valid creation data from either restricted role leaves the complete schedule unchanged. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | **T1** `test_us301_303_305_batch_preview_and_snapshots`<br>**T2** `test_us305_tampering_and_batch_rollback` (Supports AC-04)<br>**T3** `test_us303_clock_changes`<br>**T4** `test_us303_exact_duplicate_only`<br>**T5** `test_epic3_unauthorized_requests`<br>**T6** `test_us301_broken_configuration_retry_keeps_batch` (Supports AC-01) |
| [`tests/test_epic3_concurrency.py`](../tests/test_epic3_concurrency.py) | **T7** `test_competing_coordinators` |
| [`tests/test_setup.py`](../tests/test_setup.py) | **T8** `test_belgian_formats` (Supports AC-01) |
| [`tests/test_operations.py`](../tests/test_operations.py) | **T9** `test_configuration_and_duplicate_guards`<br>**T10** `test_operational_denials` |

[Back to index](#user-story-implementation-index)

## US-304

**[Maintain scheduled dates](specs/05%20User%20stories/Epic%203%20Activity%20management%20Activities%2C%20scheduled%20dates%20and%20required%20tasks/US-304-maintain-scheduled-dates.md)**

Move the existing occurrence while retaining its assignments. The new start determines monthly counts.

| Source file | Functions, methods and classes |
| --- | --- |
| [`src/activities/views.py`](../src/activities/views.py) | `move`, `coordinator` |
| [`src/accounts/access.py`](../src/accounts/access.py) | `protected` |
| [`src/accounts/roles.py`](../src/accounts/roles.py) | `roles`, `permissions` |
| [`src/activities/forms.py`](../src/activities/forms.py) | `clock`, `day`, `ActivityForm`, `ActivityForm.clean`, `MoveForm`, `MoveForm.__init__`, `MoveForm.clean` |
| [`src/activities/models.py`](../src/activities/models.py) | `Activity` |
| [`src/activities/services.py`](../src/activities/services.py) | `local_instant`, `interval` |
| [`src/planning/models.py`](../src/planning/models.py) | `Assignment` |

**Templates** · [`src/templates/activities/detail.html`](../src/templates/activities/detail.html), [`src/templates/activities/edit.html`](../src/templates/activities/edit.html), [`src/templates/activities/error.html`](../src/templates/activities/error.html), [`src/templates/activities/interval.html`](../src/templates/activities/interval.html)

**Supporting files** · [`src/activities/migrations/0001_initial.py`](../src/activities/migrations/0001_initial.py), [`src/config/formats/nl_BE/formats.py`](../src/config/formats/nl_BE/formats.py), [`src/config/settings.py`](../src/config/settings.py)

### US-304 acceptance coverage

| Criterion | Coverage | Tests | Evidence |
| --- | --- | --- |
| **AC-01** Reschedule an occurrence | Covered | [T1](../tests/test_epic3.py#L188), [T5](../tests/test_publication.py#L76) | The same occurrence receives both new local endpoints. Daily conflicts and monthly counts move while the earlier PDF stays unchanged. |
| **AC-02** Exclude the current activity | Covered | [T1](../tests/test_epic3.py#L188) | Saving the initial times unchanged succeeds after source removal. |
| **AC-03** Reject a conflicting change | Covered | [T1](../tests/test_epic3.py#L188), [T3](../tests/test_epic3_concurrency.py#L10) | Invalid intervals and duplicate moves leave the original start intact. Concurrent moves with a removed type cannot both win. |
| **AC-04** Enforce Coordinator permissions | Covered | [T2](../tests/test_epic3.py#L310), [T6](../tests/test_operations.py#L36) | A different interval submitted by either restricted role leaves persisted start and end unchanged. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | **T1** `test_us302_304_removed_sources_and_monthly_counts`<br>**T2** `test_epic3_unauthorized_requests` |
| [`tests/test_epic3_concurrency.py`](../tests/test_epic3_concurrency.py) | **T3** `test_competing_coordinators` |
| [`tests/test_setup.py`](../tests/test_setup.py) | **T4** `test_belgian_formats` (Supports AC-01) |
| [`tests/test_publication.py`](../tests/test_publication.py) | **T5** `test_move_after_check` |
| [`tests/test_operations.py`](../tests/test_operations.py) | **T6** `test_operational_denials` |

[Back to index](#user-story-implementation-index)

## US-305

**[Define required tasks](specs/05%20User%20stories/Epic%203%20Activity%20management%20Activities%2C%20scheduled%20dates%20and%20required%20tasks/US-305-define-required-tasks.md)**

Validate the complete task set and copy the reviewed definitions into each occurrence.

| Source file | Functions, methods and classes |
| --- | --- |
| [`src/activities/services.py`](../src/activities/services.py) | `configuration`, `create_batch`, `interval`, `local_instant` |
| [`src/accounts/access.py`](../src/accounts/access.py) | `protected` |
| [`src/accounts/roles.py`](../src/accounts/roles.py) | `roles`, `permissions` |
| [`src/activities/forms.py`](../src/activities/forms.py) | `ActivityForm`, `ActivityForm.clean`, `CreateForm`, `CreateForm.__init__`, `CreateForm.clean_dates`, `CreateForm.clean`, `clock` |
| [`src/activities/models.py`](../src/activities/models.py) | `ActivityTaskDefinition`, `ActivityDefinition`, `MannedActivityTask`, `Activity` |
| [`src/activities/views.py`](../src/activities/views.py) | `coordinator`, `create`, `detail` |
| [`src/static/calendar.js`](../src/static/calendar.js) | `selectedDates`, `displayMonth`, `refresh`, `showSelection` |

**Templates** · [`src/templates/activities/create.html`](../src/templates/activities/create.html), [`src/templates/activities/detail.html`](../src/templates/activities/detail.html), [`src/templates/activities/tasks.html`](../src/templates/activities/tasks.html), [`src/templates/calendar.html`](../src/templates/calendar.html)

**Supporting files** · [`src/activities/migrations/0001_initial.py`](../src/activities/migrations/0001_initial.py), [`src/activities/migrations/0002_defaults.py`](../src/activities/migrations/0002_defaults.py) (`provision`), [`src/activities/migrations/0003_activitytaskdefinition_retired.py`](../src/activities/migrations/0003_activitytaskdefinition_retired.py), [`src/activities/migrations/0004_activitydefinition_retired.py`](../src/activities/migrations/0004_activitydefinition_retired.py)

### US-305 acceptance coverage

| Criterion | Coverage | Tests | Evidence |
| --- | --- | --- |
| **AC-01** Include every configured task once | Covered | [T2](../tests/test_epic3.py#L75) | Verifies the exact identity, text and default staffing of each copied task across several occurrences. |
| **AC-02** Enforce the complete set | Covered | [T3](../tests/test_epic3.py#L101), [T5](../tests/test_epic3.py#L138), [T7](../tests/test_operations.py#L60) | Omission, removal, duplicate and unrelated task submissions cannot create incomplete schedules. |
| **AC-03** Keep existing tasks intact | Covered | [T2](../tests/test_epic3.py#L75) | An association change affects only subsequently created task sets. |
| **AC-04** Enforce Coordinator permissions | Covered | [T6](../tests/test_epic3.py#L310), [T8](../tests/test_operations.py#L36) | Restricted creation leaves the complete existing task set intact. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_domain.py`](../tests/test_domain.py) | **T1** `test_default_provisioning` (Supports AC-01) |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | **T2** `test_us301_303_305_batch_preview_and_snapshots`<br>**T3** `test_us301_q010_configuration_blocked_at_save`<br>**T4** `test_us301_q011_review_again` (Supports AC-01)<br>**T5** `test_us305_tampering_and_batch_rollback`<br>**T6** `test_epic3_unauthorized_requests` |
| [`tests/test_operations.py`](../tests/test_operations.py) | **T7** `test_configuration_and_duplicate_guards`<br>**T8** `test_operational_denials` |

[Back to index](#user-story-implementation-index)

## US-306

**[Define staffing requirements](specs/05%20User%20stories/Epic%203%20Activity%20management%20Activities%2C%20scheduled%20dates%20and%20required%20tasks/US-306-define-staffing-requirements.md)**

Reject a staffing requirement below the number of distinct occupants on the task.

| Source file | Functions, methods and classes |
| --- | --- |
| [`src/activities/services.py`](../src/activities/services.py) | `change_staffing`, `schedule`, `configuration`, `create_batch`, `interval`, `local_instant` |
| [`src/accounts/access.py`](../src/accounts/access.py) | `protected` |
| [`src/accounts/roles.py`](../src/accounts/roles.py) | `roles`, `permissions` |
| [`src/activities/forms.py`](../src/activities/forms.py) | `ActivityForm`, `ActivityForm.clean`, `StaffingForm`, `StaffingForm.clean_required`, `StaffingForm.below_actual`, `CreateForm`, `CreateForm.__init__`, `CreateForm.clean_dates`, `CreateForm.clean`, `clock` |
| [`src/activities/models.py`](../src/activities/models.py) | `ActivityTaskDefinition`, `MannedActivityTask`, `MannedActivityTask.filled`, `MannedActivityTask.unfilled`, `Activity` |
| [`src/activities/views.py`](../src/activities/views.py) | `coordinator`, `create`, `detail`, `staff` |
| [`src/planning/models.py`](../src/planning/models.py) | `Assignment.save`, `Assignment` |
| [`src/static/app.js`](../src/static/app.js) | `showRemaining` |
| [`src/static/calendar.js`](../src/static/calendar.js) | `selectedDates`, `displayMonth`, `refresh`, `showSelection` |

**Templates** · [`src/templates/activities/create.html`](../src/templates/activities/create.html), [`src/templates/activities/detail.html`](../src/templates/activities/detail.html), [`src/templates/activities/edit.html`](../src/templates/activities/edit.html), [`src/templates/activities/error.html`](../src/templates/activities/error.html), [`src/templates/activities/interval.html`](../src/templates/activities/interval.html), [`src/templates/activities/tasks.html`](../src/templates/activities/tasks.html), [`src/templates/calendar.html`](../src/templates/calendar.html), [`src/templates/fields.html`](../src/templates/fields.html)

**Supporting files** · [`src/activities/migrations/0001_initial.py`](../src/activities/migrations/0001_initial.py), [`src/activities/migrations/0002_defaults.py`](../src/activities/migrations/0002_defaults.py) (`provision`), [`src/config/settings.py`](../src/config/settings.py)

### US-306 acceptance coverage

| Criterion | Coverage | Tests | Evidence |
| --- | --- | --- |
| **AC-01** Adjust a single requirement | Covered | [T4](../tests/test_epic3.py#L188), [T5](../tests/test_epic3.py#L218), [T9](../tests/test_epic3.py#L359), [T10](../tests/test_report_review.py#L458) | Raising one requirement from two to three leaves the other occurrence, shared default and earlier PDF unchanged. |
| **AC-02** Reject invalid counts | Covered | [T5](../tests/test_epic3.py#L218), [T11](../tests/test_operations.py#L60) | Missing, zero, negative and fractional values fail even when there are no occupants. |
| **AC-03** Prevent overstaffing | Covered | [T5](../tests/test_epic3.py#L218), [T7](../tests/test_epic3.py#L252) | Rejects a reduction below distinct occupancy and accepts equality. Also checks a stale assignment against reduced capacity. |
| **AC-04** Count actual coverage | Covered | [T6](../tests/test_epic3.py#L243) | Two references yield one occupant, two vacancies and a duplicate flag. |
| **AC-05** Enforce Coordinator permissions | Covered | [T8](../tests/test_epic3.py#L310) | Both restricted roles are denied and the stored requirement is unchanged. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_domain.py`](../tests/test_domain.py) | **T1** `test_default_provisioning` (Supports AC-01) |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | **T2** `test_us301_303_305_batch_preview_and_snapshots` (Supports AC-01)<br>**T3** `test_us301_q011_review_again` (Supports AC-01)<br>**T4** `test_us302_304_removed_sources_and_monthly_counts`<br>**T5** `test_us306_307_coverage`<br>**T6** `test_us306_duplicate_references`<br>**T7** `test_us306_stale_assignment`<br>**T8** `test_epic3_unauthorized_requests`<br>**T9** `test_us302_306_308_identity_and_stale_routes` |
| [`tests/test_report_review.py`](../tests/test_report_review.py) | **T10** `test_full_planning_after_publication` |
| [`tests/test_operations.py`](../tests/test_operations.py) | **T11** `test_configuration_and_duplicate_guards` |

[Back to index](#user-story-implementation-index)

## US-307

**[View activity overview](specs/05%20User%20stories/Epic%203%20Activity%20management%20Activities%2C%20scheduled%20dates%20and%20required%20tasks/US-307-view-activity-overview.md)**

Select the scope before applying filters and computing visible staffing totals. Keep the return path through management.

| Source file | Functions, methods and classes |
| --- | --- |
| [`src/planning/overview.py`](../src/planning/overview.py) | `review`, `month_key`, `adjacent`, `initial_position` |
| [`src/accounts/access.py`](../src/accounts/access.py) | `protected` |
| [`src/accounts/roles.py`](../src/accounts/roles.py) | `roles`, `permissions` |
| [`src/activities/models.py`](../src/activities/models.py) | `Activity.total_unfilled`, `MannedActivityTask.filled`, `MannedActivityTask.occupants`, `MannedActivityTask.repeated`, `MannedActivityTask.unfilled`, `Activity`, `MannedActivityTask` |
| [`src/activities/services.py`](../src/activities/services.py) | `schedule` |
| [`src/activities/views.py`](../src/activities/views.py) | `coordinator`, `back_to_planning` |
| [`src/planning/checks.py`](../src/planning/checks.py) | `check_activities`, `PlanningCheck`, `PlanningCheck.total` |
| [`src/planning/models.py`](../src/planning/models.py) | `Assignment` |
| [`src/static/calendar.js`](../src/static/calendar.js) | `selectedDates`, `displayMonth`, `refresh`, `showSelection` |
| [`src/static/planning.js`](../src/static/planning.js) | `showScope`, `pendingScope` |
| [`src/volunteers/forms.py`](../src/volunteers/forms.py) | `PeriodForm` |
| [`src/volunteers/views.py`](../src/volunteers/views.py) | `select_period`, `planning`, `planning_page`, `work` |

**Templates** · [`src/templates/activities/controls.html`](../src/templates/activities/controls.html), [`src/templates/activities/counts.html`](../src/templates/activities/counts.html), [`src/templates/activities/interval.html`](../src/templates/activities/interval.html), [`src/templates/activities/list.html`](../src/templates/activities/list.html), [`src/templates/activities/tasks.html`](../src/templates/activities/tasks.html), [`src/templates/work.html`](../src/templates/work.html)

### US-307 acceptance coverage

| Criterion | Coverage | Tests | Evidence |
| --- | --- | --- |
| **AC-01** Distinguish occurrences | Covered | [T4](../tests/test_epic3.py#L293), [T7](../tests/test_epic3.py#L378), [T9](../tests/test_epic3.py#L421), [T14](../tests/test_operations.py#L91) | Same-name rows on one day carry separate intervals and task lists. |
| **AC-02** Identify shortages | Covered | [T2](../tests/test_epic3.py#L218), [T7](../tests/test_epic3.py#L378), [T8](../tests/test_epic3.py#L413), [T9](../tests/test_epic3.py#L421), [T14](../tests/test_operations.py#L91) | A single overview shows task shortages of two, two and zero with a total of four. |
| **AC-03** Show current planning | Covered | [T1](../tests/test_epic3.py#L188), [T4](../tests/test_epic3.py#L293), [T11](../tests/test_epic3.py#L469) | Orphaned copies remain readable and deleted occurrences disappear from the month. |
| **AC-04** Enforce Coordinator permissions | Covered | [T5](../tests/test_epic3.py#L310), [T10](../tests/test_epic3.py#L449) | The direct staffing request is denied for both roles and preserves the requirement. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | **T1** `test_us302_304_removed_sources_and_monthly_counts`<br>**T2** `test_us306_307_coverage`<br>**T3** `test_us306_duplicate_references` (Supports AC-02)<br>**T4** `test_us308_same_day`<br>**T5** `test_epic3_unauthorized_requests`<br>**T6** `test_us307_read_failure_is_not_empty` (Supports AC-03)<br>**T7** `test_us307_folded_summary_per_occurrence`<br>**T8** `test_us307_folded_fully_staffed`<br>**T9** `test_ux307_scope_filters_and_totals`<br>**T10** `test_ux307_roles_and_full_coverage`<br>**T11** `test_ux307_return_after_management`<br>**T12** `test_ux307_initial_position` (Supports AC-01) |
| [`tests/test_report_review.py`](../tests/test_report_review.py) | **T13** `test_preselection_and_origin` (Supports AC-03) |
| [`tests/test_operations.py`](../tests/test_operations.py) | **T14** `test_visible_shortfalls` |

[Back to index](#user-story-implementation-index)

## US-308

**[Delete an activity](specs/05%20User%20stories/Epic%203%20Activity%20management%20Activities%2C%20scheduled%20dates%20and%20required%20tasks/US-308-delete-an-activity.md)**

Confirm the selected occurrence before deleting its tasks and assignment links. Other occurrences remain intact.

| Source file | Functions, methods and classes |
| --- | --- |
| [`src/activities/views.py`](../src/activities/views.py) | `remove`, `coordinator`, `back_to_planning` |
| [`src/accounts/access.py`](../src/accounts/access.py) | `protected` |
| [`src/accounts/roles.py`](../src/accounts/roles.py) | `roles`, `permissions` |
| [`src/activities/models.py`](../src/activities/models.py) | `Activity`, `MannedActivityTask` |
| [`src/planning/models.py`](../src/planning/models.py) | `Assignment` |

**Templates** · [`src/templates/activities/delete.html`](../src/templates/activities/delete.html), [`src/templates/activities/detail.html`](../src/templates/activities/detail.html), [`src/templates/activities/error.html`](../src/templates/activities/error.html), [`src/templates/activities/interval.html`](../src/templates/activities/interval.html)

**Supporting files** · [`src/activities/migrations/0001_initial.py`](../src/activities/migrations/0001_initial.py), [`src/planning/migrations/0001_initial.py`](../src/planning/migrations/0001_initial.py)

### US-308 acceptance coverage

| Criterion | Coverage | Tests | Evidence |
| --- | --- | --- |
| **AC-01** Delete any scheduled occurrence | Covered | [T1](../tests/test_epic3.py#L263), [T2](../tests/test_epic3.py#L293), [T7](../tests/test_publication.py#L106) | Past, ongoing and future deletions remove linked rows and refresh warnings after reporting. |
| **AC-02** Delete dependent records together | Covered | [T1](../tests/test_epic3.py#L263) | Injected failure preserves the dependent rows and a successful retry removes them together. |
| **AC-03** Preserve unrelated data | Covered | [T1](../tests/test_epic3.py#L263), [T2](../tests/test_epic3.py#L293) | Other work, reusable configuration, availability, eligibility and limits survive deletion. |
| **AC-04** Recalculate monthly working days | Covered | [T2](../tests/test_epic3.py#L293) | Only the person without another same-day placement loses a working day. |
| **AC-05** Preserve earlier reports | Covered | [T5](../tests/test_report_review.py#L285), [T6](../tests/test_report_review.py#L458), [T7](../tests/test_publication.py#L106) | The earlier file retains the deleted work and occupant. The next PDF omits both. |
| **AC-06** Release the interval | Covered | [T1](../tests/test_epic3.py#L263) | Recreating the released interval succeeds. |
| **AC-07** Enforce Coordinator permissions | Covered | [T3](../tests/test_epic3.py#L310), [T8](../tests/test_operations.py#L36) | Denied deletions preserve occurrence, tasks and placements for both restricted roles. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | **T1** `test_us308_rollback_then_delete`<br>**T2** `test_us308_same_day`<br>**T3** `test_epic3_unauthorized_requests`<br>**T4** `test_us302_306_308_identity_and_stale_routes` (Supports AC-01) |
| [`tests/test_report_review.py`](../tests/test_report_review.py) | **T5** `test_download_exact_snapshot_and_printable_content`<br>**T6** `test_full_planning_after_publication` |
| [`tests/test_publication.py`](../tests/test_publication.py) | **T7** `test_delete_reported_occurrence` |
| [`tests/test_operations.py`](../tests/test_operations.py) | **T8** `test_operational_denials` |

[Back to index](#user-story-implementation-index)

## US-401

**[Register available dates](specs/05%20User%20stories/Epic%204%20Availability%20Volunteers%20indicate%20their%20available%20dates/US-401-register-available-dates.md)**

Validate new dates against the signed selection and the current Belgian date before saving the draft.

| Source file | Functions, methods and classes |
| --- | --- |
| [`src/volunteers/forms.py`](../src/volunteers/forms.py) | `AvailabilityForm.clean`, `AvailabilityForm`, `AvailabilityForm.__init__`, `AvailabilityForm.parse_dates`, `PeriodForm`, `AvailabilityForm.clean_changes`, `limit_signer`, `LimitForm`, `LimitForm.clean_days` |
| [`src/accounts/access.py`](../src/accounts/access.py) | `protected` |
| [`src/accounts/roles.py`](../src/accounts/roles.py) | `roles`, `permissions`, `grant` |
| [`src/planning/monthly.py`](../src/planning/monthly.py) | `assigned_days` |
| [`src/static/calendar.js`](../src/static/calendar.js) | `selectedDates`, `displayMonth`, `refresh`, `showMonthState`, `setupAvailability`, `changeCount`, `updateDraft` |
| [`src/static/profile.js`](../src/static/profile.js) | `monthlyLimits`, `month`, `valid`, `render`, `edit`, `load`, `reset`, `summary`, `validate` |
| [`src/validation/availability.py`](../src/validation/availability.py) | `AvailabilityWarning`, `availability_warnings` |
| [`src/validation/planning.py`](../src/validation/planning.py) | `ScheduledTask.day`, `PlanningSnapshot.load`, `PlanningSnapshot.from_rows`, `PlanningSnapshot.validate`, `Workload.warnings` |
| [`src/volunteers/models.py`](../src/volunteers/models.py) | `Volunteer.current`, `VolunteerAvailabilityList`, `AvailableDate`, `MonthLimit` |
| [`src/volunteers/views.py`](../src/volunteers/views.py) | `update`, `edit`, `work` |

**Templates** · [`src/templates/calendar.html`](../src/templates/calendar.html), [`src/templates/calendar_key.html`](../src/templates/calendar_key.html), [`src/templates/profile_limit.html`](../src/templates/profile_limit.html), [`src/templates/profile_tabs.html`](../src/templates/profile_tabs.html), [`src/templates/work.html`](../src/templates/work.html)

**Supporting files** · [`src/config/formats/nl_BE/formats.py`](../src/config/formats/nl_BE/formats.py), [`src/config/settings.py`](../src/config/settings.py), [`src/volunteers/migrations/0001_initial.py`](../src/volunteers/migrations/0001_initial.py)

### US-401 acceptance coverage

| Criterion | Coverage | Tests | Evidence |
| --- | --- | --- |
| **AC-01** Start with no dates | Covered | [T1](../tests/test_domain.py#L30), [T2](../tests/test_epic4.py#L39) | A new list is empty and an unlisted start triggers an unavailable warning. |
| **AC-02** Register a day across activity types | Covered | [T2](../tests/test_epic4.py#L39), [T6](../tests/test_epic4.py#L117), [T13](../tests/test_profile_scenarios.py#L155), [T15](../tests/test_live_workflows.py#L126) | Reopening restores cross-month selections. One available day covers both activity types starting that day. |
| **AC-03** Prevent duplicates per Volunteer | Covered | [T2](../tests/test_epic4.py#L39), [T12](../tests/test_volunteers.py#L219), [T15](../tests/test_live_workflows.py#L126) | Toggling a selected day off and on preserves one saved entry and a clean editor. |
| **AC-04** Reject invalid dates | Covered | [T3](../tests/test_epic4.py#L62) | An impossible date rejects the whole batch and leaves the prior selection intact. |
| **AC-05** Keep availability separate from planning | Covered | [T5](../tests/test_epic4.py#L95) | Registration preserves maximum, eligibility, assignment and day count. |
| **AC-06** Protect personal availability | Covered | [T11](../tests/test_volunteers.py#L87), [T14](../tests/test_profile_scenarios.py#L123) | A denied assisted POST preserves both the actor’s and the target’s saved selections. |
| **AC-07** Register today or a future date independently of scheduled activities | Covered | [T2](../tests/test_epic4.py#L39) | Registers today and a future date without scheduled work. |
| **AC-08** Reject registration of past dates | Covered | [T3](../tests/test_epic4.py#L62), [T4](../tests/test_epic4.py#L79) | Past dates and dates that became past during editing are rejected atomically. |
| **AC-09** Reuse the calendar widget and show registered dates | Covered | [T2](../tests/test_epic4.py#L39), [T4](../tests/test_epic4.py#L79), [T8](../tests/test_profile_panel.py#L60), [T15](../tests/test_live_workflows.py#L126) | Browser checks cover disabled past dates, toggling, month navigation, saving and reloading. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_domain.py`](../tests/test_domain.py) | **T1** `test_us104_105_profile_restoration_and_assignment_protection` |
| [`tests/test_epic4.py`](../tests/test_epic4.py) | **T2** `test_us401_402_empty_register_and_withdraw_last`<br>**T3** `test_us401_invalid_batch_is_atomic`<br>**T4** `test_us401_402_midnight_revalidation`<br>**T5** `test_us402_overnight_and_restoration`<br>**T6** `test_br007_groups_by_belgian_day_and_volunteer`<br>**T7** `test_us401_load_failure_is_not_an_empty_calendar` (Supports AC-09) |
| [`tests/test_profile_panel.py`](../tests/test_profile_panel.py) | **T8** `test_combined_months`<br>**T9** `test_bad_limit_rejects_all_edits` (Supports AC-02)<br>**T10** `test_stale_month_and_failed_write` (Supports AC-02) |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | **T11** `test_personal_isolation`<br>**T12** `test_assisted_calendar` |
| [`tests/test_profile_scenarios.py`](../tests/test_profile_scenarios.py) | **T13** `test_live_workload`<br>**T14** `test_denied_edits` |
| [`tests/test_live_workflows.py`](../tests/test_live_workflows.py) | **T15** `test_calendar_round_trip` |

[Back to index](#user-story-implementation-index)

## US-402

**[Withdraw available dates](specs/05%20User%20stories/Epic%204%20Availability%20Volunteers%20indicate%20their%20available%20dates/US-402-withdraw-available-dates.md)**

Withdraw selected dates while retaining existing placements. The next availability check can flag the affected work.

| Source file | Functions, methods and classes |
| --- | --- |
| [`src/volunteers/views.py`](../src/volunteers/views.py) | `update`, `edit`, `work` |
| [`src/accounts/access.py`](../src/accounts/access.py) | `protected` |
| [`src/accounts/roles.py`](../src/accounts/roles.py) | `roles`, `permissions` |
| [`src/planning/models.py`](../src/planning/models.py) | `Assignment` |
| [`src/planning/monthly.py`](../src/planning/monthly.py) | `assigned_days` |
| [`src/static/calendar.js`](../src/static/calendar.js) | `selectedDates`, `displayMonth`, `refresh`, `showMonthState`, `setupAvailability`, `changeCount`, `updateDraft` |
| [`src/static/profile.js`](../src/static/profile.js) | `monthlyLimits`, `month`, `valid`, `render`, `edit`, `load`, `reset`, `summary`, `validate` |
| [`src/validation/availability.py`](../src/validation/availability.py) | `AvailabilityWarning`, `availability_warnings` |
| [`src/validation/planning.py`](../src/validation/planning.py) | `ScheduledTask.day`, `PlanningSnapshot.load`, `PlanningSnapshot.from_rows`, `PlanningSnapshot.validate`, `Workload.warnings` |
| [`src/volunteers/forms.py`](../src/volunteers/forms.py) | `AvailabilityForm`, `AvailabilityForm.__init__`, `AvailabilityForm.parse_dates`, `AvailabilityForm.clean`, `PeriodForm`, `AvailabilityForm.clean_changes`, `limit_signer`, `LimitForm`, `LimitForm.clean_days` |
| [`src/volunteers/models.py`](../src/volunteers/models.py) | `Volunteer.current`, `VolunteerAvailabilityList`, `AvailableDate`, `MonthLimit` |

**Templates** · [`src/templates/calendar.html`](../src/templates/calendar.html), [`src/templates/calendar_key.html`](../src/templates/calendar_key.html), [`src/templates/profile_limit.html`](../src/templates/profile_limit.html), [`src/templates/profile_tabs.html`](../src/templates/profile_tabs.html), [`src/templates/work.html`](../src/templates/work.html)

**Supporting files** · [`src/config/formats/nl_BE/formats.py`](../src/config/formats/nl_BE/formats.py), [`src/volunteers/migrations/0001_initial.py`](../src/volunteers/migrations/0001_initial.py)

### US-402 acceptance coverage

| Criterion | Coverage | Tests | Evidence |
| --- | --- | --- |
| **AC-01** Withdraw one date | Covered | [T1](../tests/test_epic4.py#L39), [T3](../tests/test_epic4.py#L95), [T6](../tests/test_volunteers.py#L219), [T7](../tests/test_profile_scenarios.py#L84), [T8](../tests/test_live_workflows.py#L126) | After withdrawing one of several dates, reloading shows only the retained selection. Eligibility and limits remain intact without additional history. |
| **AC-02** Withdraw the last date | Covered | [T1](../tests/test_epic4.py#L39), [T3](../tests/test_epic4.py#L95) | The last withdrawal empties the list and an unlisted start is unavailable. |
| **AC-03** Keep an existing assignment | Covered | [T3](../tests/test_epic4.py#L95) | A withdrawn start retains the placement and count, raises BR-007 and has a coordinator-facing warning category. |
| **AC-04** Check only the Belgian start date | Covered | [T3](../tests/test_epic4.py#L95), [T4](../tests/test_epic4.py#L117) | Removing the overnight end date alone causes no warning. |
| **AC-05** Restore availability | Covered | [T3](../tests/test_epic4.py#L95), [T5](../tests/test_planning_checks.py#L132) | Re-registering the start clears its warning and revalidation runs the other checks. |
| **AC-06** Withdraw today or a future date independently of scheduled activities | Covered | [T1](../tests/test_epic4.py#L39) | Removes dates without scheduled activities. |
| **AC-07** Reject withdrawal of past dates | Covered | [T2](../tests/test_epic4.py#L79) | A day that passed during editing cannot be withdrawn. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic4.py`](../tests/test_epic4.py) | **T1** `test_us401_402_empty_register_and_withdraw_last`<br>**T2** `test_us401_402_midnight_revalidation`<br>**T3** `test_us402_overnight_and_restoration`<br>**T4** `test_br007_groups_by_belgian_day_and_volunteer` |
| [`tests/test_planning_checks.py`](../tests/test_planning_checks.py) | **T5** `test_recheck_changes_and_failure` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | **T6** `test_assisted_calendar` |
| [`tests/test_profile_scenarios.py`](../tests/test_profile_scenarios.py) | **T7** `test_assisted_edits` |
| [`tests/test_live_workflows.py`](../tests/test_live_workflows.py) | **T8** `test_calendar_round_trip` |

[Back to index](#user-story-implementation-index)

## US-403

**[Maintain availability for a Volunteer](specs/05%20User%20stories/Epic%204%20Availability%20Volunteers%20indicate%20their%20available%20dates/US-403-maintain-availability-for-a-volunteer.md)**

Check the coordinator and target before applying one combined availability and limit draft to the assisted profile.

| Source file | Functions, methods and classes |
| --- | --- |
| [`src/volunteers/views.py`](../src/volunteers/views.py) | `work`, `load_month`, `update`, `edit` |
| [`src/accounts/access.py`](../src/accounts/access.py) | `protected` |
| [`src/accounts/roles.py`](../src/accounts/roles.py) | `roles`, `permissions` |
| [`src/accounts/views.py`](../src/accounts/views.py) | `access_state` |
| [`src/planning/monthly.py`](../src/planning/monthly.py) | `assigned_days` |
| [`src/static/calendar.js`](../src/static/calendar.js) | `selectedDates`, `displayMonth`, `refresh`, `showMonthState`, `setupAvailability`, `changeCount`, `updateDraft` |
| [`src/static/profile.js`](../src/static/profile.js) | `monthlyLimits`, `month`, `valid`, `render`, `edit`, `load`, `reset`, `summary`, `validate` |
| [`src/validation/availability.py`](../src/validation/availability.py) | `AvailabilityWarning`, `availability_warnings` |
| [`src/validation/planning.py`](../src/validation/planning.py) | `ScheduledTask.day`, `PlanningSnapshot.load`, `PlanningSnapshot.from_rows`, `PlanningSnapshot.validate`, `Workload.warnings` |
| [`src/volunteers/forms.py`](../src/volunteers/forms.py) | `limit_signer`, `AvailabilityForm`, `AvailabilityForm.__init__`, `AvailabilityForm.clean_changes`, `AvailabilityForm.parse_dates`, `AvailabilityForm.clean`, `LimitForm`, `LimitForm.clean_days`, `PeriodForm` |
| [`src/volunteers/models.py`](../src/volunteers/models.py) | `Volunteer.current`, `VolunteerAvailabilityList`, `AvailableDate`, `MonthLimit` |

**Templates** · [`src/templates/calendar.html`](../src/templates/calendar.html), [`src/templates/calendar_key.html`](../src/templates/calendar_key.html), [`src/templates/profile_limit.html`](../src/templates/profile_limit.html), [`src/templates/profile_tabs.html`](../src/templates/profile_tabs.html), [`src/templates/section_link.html`](../src/templates/section_link.html), [`src/templates/work.html`](../src/templates/work.html)

**Supporting files** · [`src/volunteers/migrations/0001_initial.py`](../src/volunteers/migrations/0001_initial.py)

### US-403 acceptance coverage

| Criterion | Coverage | Tests | Evidence |
| --- | --- | --- |
| **AC-01** Register a date on behalf of someone else | Covered | [T2](../tests/test_epic4.py#L138), [T6](../tests/test_volunteers.py#L51), [T11](../tests/test_profile_scenarios.py#L84) | A Coordinator-only actor can edit another Volunteer’s dates. |
| **AC-02** Withdraw a date without changing my own list | Covered | [T8](../tests/test_volunteers.py#L219), [T11](../tests/test_profile_scenarios.py#L84) | Withdrawal preserves the placement and one working day. The next planning check flags missing availability. |
| **AC-03** Confirm the saved change | Covered | [T2](../tests/test_epic4.py#L138), [T4](../tests/test_epic4.py#L198), [T8](../tests/test_volunteers.py#L219), [T11](../tests/test_profile_scenarios.py#L84) | The receipt identifies the target and day. Captured writes and the outbox show no history or notification. |
| **AC-04** Keep unsaved edits separate | Covered | [T9](../tests/test_browser.py#L77) | Dismissing the prompt keeps the draft. Confirming loads the other profile without transferring or saving dates or limits. |
| **AC-05** Handle a failed save | Covered | [T2](../tests/test_epic4.py#L138), [T8](../tests/test_volunteers.py#L219), [T13](../tests/test_live_workflows.py#L126) | Dropping the response after commit and retrying saves each date once on the selected target. |
| **AC-06** Recheck access | Covered | [T1](../tests/test_epic2.py#L207), [T3](../tests/test_epic4.py#L173), [T8](../tests/test_volunteers.py#L219), [T13](../tests/test_live_workflows.py#L126) | Revocation clears the assisted banner, identity and calendar in the open browser. |
| **AC-07** Enforce Coordinator access | Covered | [T2](../tests/test_epic4.py#L138), [T7](../tests/test_volunteers.py#L87) | Administrator-only and Volunteer-only requests are denied and the target dates are preserved. |
| **AC-08** End assistance | Covered | [T10](../tests/test_browser.py#L110) | Stopping returns to the directory and clears the selection. Reopening shows the original dates and limit. |
| **AC-09** Apply the same permitted-date rules during assistance | Covered | [T2](../tests/test_epic4.py#L138), [T8](../tests/test_volunteers.py#L219), [T12](../tests/test_profile_scenarios.py#L123) | A mixed request with a new past date is rejected atomically. |
| **AC-10** Reuse the calendar for assisted availability | Covered | [T5](../tests/test_profile_panel.py#L105), [T8](../tests/test_volunteers.py#L219), [T13](../tests/test_live_workflows.py#L126) | The assisted widget reloads existing and future dates, supports toggling and disables past dates. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic2.py`](../tests/test_epic2.py) | **T1** `test_assistance_access_ends_on_role_loss` |
| [`tests/test_epic4.py`](../tests/test_epic4.py) | **T2** `test_us403_failure_retry_and_access`<br>**T3** `test_us403_anonymisation_clears_target`<br>**T4** `test_us403_confirmation_escapes_display_name` |
| [`tests/test_profile_panel.py`](../tests/test_profile_panel.py) | **T5** `test_assisted_combined_draft` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | **T6** `test_us110`<br>**T7** `test_personal_isolation`<br>**T8** `test_assisted_calendar` |
| [`tests/test_browser.py`](../tests/test_browser.py) | **T9** `test_switch_discards_only_after_confirmation`<br>**T10** `test_stop_without_saving` |
| [`tests/test_profile_scenarios.py`](../tests/test_profile_scenarios.py) | **T11** `test_assisted_edits`<br>**T12** `test_denied_edits` |
| [`tests/test_live_workflows.py`](../tests/test_live_workflows.py) | **T13** `test_calendar_round_trip` |

[Back to index](#user-story-implementation-index)

## US-501

**[Assign a Volunteer to a task](specs/05%20User%20stories/Epic%205%20Planning%20Assign%20volunteers%2C%20validate%20coverage%20and%20identify%20shortages/US-501-assign-a-volunteer-to-a-task.md)**

Preview eligible candidates and projected warnings. Recheck capacity and eligibility on confirmation.

| Source file | Functions, methods and classes |
| --- | --- |
| [`src/planning/views.py`](../src/planning/views.py) | `assignment_page`, `confirmation`, `finish`, `saved_summary`, `edit` |
| [`src/accounts/access.py`](../src/accounts/access.py) | `protected` |
| [`src/accounts/roles.py`](../src/accounts/roles.py) | `roles`, `permissions` |
| [`src/activities/models.py`](../src/activities/models.py) | `ActivityTaskDefinition`, `MannedActivityTask`, `MannedActivityTask.filled`, `MannedActivityTask.occupants`, `MannedActivityTask.unfilled`, `Activity` |
| [`src/activities/views.py`](../src/activities/views.py) | `coordinator` |
| [`src/planning/assignments.py`](../src/planning/assignments.py) | `eligible`, `candidate_list`, `related_names`, `explain`, `apply_change` |
| [`src/planning/models.py`](../src/planning/models.py) | `Assignment`, `Assignment.save` |
| [`src/validation/monthly.py`](../src/validation/monthly.py) | `MonthlyComparison`, `MonthlyComparison.exceeded`, `MonthlyComparison.difference` |
| [`src/validation/planning.py`](../src/validation/planning.py) | `Category`, `ScheduledTask`, `ScheduledTask.from_task`, `ScheduledTask.day`, `Warning`, `Warning.volunteer_id`, `_overlaps`, `Workload`, `Workload.assigned_days`, `Workload.warnings`, `PlanningSnapshot`, `PlanningSnapshot.load`, `PlanningSnapshot.from_rows`, `PlanningSnapshot.workload`, `PlanningSnapshot.validate`, `PlanningSnapshot.project`, `LogicalAssignment`, `Validation` |
| [`src/volunteers/models.py`](../src/volunteers/models.py) | `Volunteer.current`, `Eligibility`, `AvailableDate`, `MonthLimit` |

**Templates** · [`src/templates/activities/interval.html`](../src/templates/activities/interval.html), [`src/templates/activities/tasks.html`](../src/templates/activities/tasks.html), [`src/templates/planning/edit.html`](../src/templates/planning/edit.html), [`src/templates/planning/saved.html`](../src/templates/planning/saved.html)

**Browser** · [`src/static/assignment.js`](../src/static/assignment.js), [`src/static/planning.js`](../src/static/planning.js)

**Supporting files** · [`src/config/settings.py`](../src/config/settings.py), [`src/planning/migrations/0001_initial.py`](../src/planning/migrations/0001_initial.py), [`src/planning/migrations/0002_initial.py`](../src/planning/migrations/0002_initial.py)

### US-501 acceptance coverage

| Criterion | Coverage | Tests | Evidence |
| --- | --- | --- |
| **AC-01** Manual choice | Covered | [T1](../tests/test_assignments.py#L59) | Selecting one of two candidates creates only that placement. |
| **AC-02** Eligibility is mandatory | Covered | [T2](../tests/test_assignments.py#L88), [T3](../tests/test_assignments.py#L182), [T7](../tests/test_domain.py#L30) | Rejects absent eligibility and allows the same person once eligible. |
| **AC-03** Match the original definition | Covered | [T2](../tests/test_assignments.py#L88) | Matching retained IDs qualify after rename and removal. Reusing the name with another ID fails. |
| **AC-04** Prevent overstaffing | Covered | [T1](../tests/test_assignments.py#L59), [T8](../tests/test_epic3.py#L252), [T9](../tests/test_epic3_concurrency.py#L10) | A distinct extra person is rejected on a full task and existing staffing survives. |
| **AC-05** Warnings allow a decision | Covered | [T1](../tests/test_assignments.py#L59) | Unavailability and monthly excess appear before and after the accepted assignment. |
| **AC-06** Apply role permissions | Covered | [T1](../tests/test_assignments.py#L59), [T3](../tests/test_assignments.py#L182), [T14](../tests/test_operations.py#L36) | An Administrator alone cannot submit a valid assignment preview. |
| **AC-07** Show only eligible Volunteers | Covered | [T2](../tests/test_assignments.py#L88), [T5](../tests/test_assignments.py#L230), [T15](../tests/test_operations.py#L133) | An available person without matching eligibility is omitted from candidate selection. |
| **AC-08** Show candidate details and warnings before selection | Covered | [T1](../tests/test_assignments.py#L59), [T4](../tests/test_assignments.py#L206), [T6](../tests/test_assignments.py#L266), [T10](../tests/test_epic5.py#L135), [T11](../tests/test_epic5.py#L168), [T15](../tests/test_operations.py#L133) | Selectable candidates show name, availability, assigned days, maximum, same-day and overlap warnings. |
| **AC-09** No eligible Volunteers | Covered | [T2](../tests/test_assignments.py#L88) | Distinguishes no eligible people from all eligible people already being placed. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_assignments.py`](../tests/test_assignments.py) | **T1** `test_assign_with_projected_warnings`<br>**T2** `test_retained_identity_and_empty_states`<br>**T3** `test_access_and_self_assignment`<br>**T4** `test_same_activity_preview_and_filtered_return`<br>**T5** `test_stale_interval_role_loss_and_unavailable_list`<br>**T6** `test_preview_overlap_across_belgian_midnight` |
| [`tests/test_domain.py`](../tests/test_domain.py) | **T7** `test_us104_105_profile_restoration_and_assignment_protection` |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | **T8** `test_us306_stale_assignment` |
| [`tests/test_epic3_concurrency.py`](../tests/test_epic3_concurrency.py) | **T9** `test_competing_coordinators` |
| [`tests/test_epic5.py`](../tests/test_epic5.py) | **T10** `test_preview_tracks_distinct_days_and_independent_changes`<br>**T11** `test_saved_snapshot_and_preview_match_without_writes`<br>**T12** `test_same_day_nonoverlapping_tasks_and_same_task_on_different_dates` (Supports AC-08)<br>**T13** `test_restricted_preview_distinguishes_empty_from_unloaded` (Supports AC-08) |
| [`tests/test_operations.py`](../tests/test_operations.py) | **T14** `test_operational_denials`<br>**T15** `test_candidate_details` |

[Back to index](#user-story-implementation-index)

## US-502

**[Remove or replace a Volunteer](specs/05%20User%20stories/Epic%205%20Planning%20Assign%20volunteers%2C%20validate%20coverage%20and%20identify%20shortages/US-502-remove-or-replace-a-volunteer.md)**

Confirm the outgoing placement and either remove its links or replace the occupant atomically.

| Source file | Functions, methods and classes |
| --- | --- |
| [`src/planning/assignments.py`](../src/planning/assignments.py) | `apply_change`, `eligible`, `candidate_list`, `related_names`, `explain` |
| [`src/accounts/access.py`](../src/accounts/access.py) | `protected` |
| [`src/accounts/roles.py`](../src/accounts/roles.py) | `roles`, `permissions` |
| [`src/activities/models.py`](../src/activities/models.py) | `ActivityTaskDefinition`, `MannedActivityTask`, `MannedActivityTask.filled`, `MannedActivityTask.occupants`, `MannedActivityTask.unfilled`, `Activity` |
| [`src/activities/views.py`](../src/activities/views.py) | `coordinator` |
| [`src/planning/models.py`](../src/planning/models.py) | `Assignment`, `Assignment.save` |
| [`src/planning/views.py`](../src/planning/views.py) | `confirmation`, `finish`, `saved_summary`, `edit`, `assignment_page` |
| [`src/static/assignment.js`](../src/static/assignment.js) | `showReplacement` |
| [`src/validation/monthly.py`](../src/validation/monthly.py) | `MonthlyComparison`, `MonthlyComparison.exceeded`, `MonthlyComparison.difference` |
| [`src/validation/planning.py`](../src/validation/planning.py) | `Category`, `ScheduledTask`, `ScheduledTask.from_task`, `ScheduledTask.day`, `Warning`, `Warning.volunteer_id`, `_overlaps`, `Workload`, `Workload.assigned_days`, `Workload.warnings`, `PlanningSnapshot`, `PlanningSnapshot.load`, `PlanningSnapshot.from_rows`, `PlanningSnapshot.workload`, `PlanningSnapshot.validate`, `PlanningSnapshot.project`, `LogicalAssignment`, `Validation` |
| [`src/volunteers/models.py`](../src/volunteers/models.py) | `Volunteer.current`, `Eligibility`, `AvailableDate`, `MonthLimit` |

**Templates** · [`src/templates/activities/interval.html`](../src/templates/activities/interval.html), [`src/templates/activities/tasks.html`](../src/templates/activities/tasks.html), [`src/templates/planning/edit.html`](../src/templates/planning/edit.html), [`src/templates/planning/saved.html`](../src/templates/planning/saved.html)

**Browser** · [`src/static/planning.js`](../src/static/planning.js)

**Supporting files** · [`src/config/settings.py`](../src/config/settings.py), [`src/planning/migrations/0001_initial.py`](../src/planning/migrations/0001_initial.py), [`src/planning/migrations/0002_initial.py`](../src/planning/migrations/0002_initial.py)

### US-502 acceptance coverage

| Criterion | Coverage | Tests | Evidence |
| --- | --- | --- |
| **AC-01** Leave a position open | Covered | [T4](../tests/test_assignments.py#L161), [T6](../tests/test_assignments.py#L206), [T17](../tests/test_operations.py#L172) | Removal preserves the original task and required count while reducing actual occupancy. |
| **AC-02** Change the Volunteer | Covered | [T2](../tests/test_assignments.py#L115), [T8](../tests/test_epic3_concurrency.py#L10), [T14](../tests/test_planning_checks.py#L324), [T17](../tests/test_operations.py#L172) | The swap changes one occupied row in place. No placement is temporarily inserted or removed. |
| **AC-03** Check eligibility again | Covered | [T1](../tests/test_assignments.py#L88), [T4](../tests/test_assignments.py#L161), [T16](../tests/test_volunteers.py#L51), [T18](../tests/test_operations.py#L133) | Unchanged links survive eligibility loss. Moving or re-adding the person requires current eligibility. |
| **AC-04** Recount working days | Covered | [T6](../tests/test_assignments.py#L206), [T9](../tests/test_epic5.py#L135), [T11](../tests/test_epic5.py#L210), [T17](../tests/test_operations.py#L172) | Removing the last placement through the editor reduces the monthly working-day count to zero. |
| **AC-05** Adjust previously reported work | Covered | [T15](../tests/test_report_review.py#L458), [T20](../tests/test_publication.py#L125) | A removal leaves a vacancy and no occupant on the live task while the original PDF stays identical. |
| **AC-06** Protect changes | Covered | [T5](../tests/test_assignments.py#L182), [T19](../tests/test_operations.py#L36) | Administrator-only removal and replacement attempts preserve all assignment links. |
| **AC-07** Confirm removal | Covered | [T4](../tests/test_assignments.py#L161), [T13](../tests/test_planning_checks.py#L220) | Checks explicit confirmation, an unconfirmed POST and cancellation back to unchanged placements. |
| **AC-08** Select a replacement and review warnings | Covered | [T1](../tests/test_assignments.py#L88), [T2](../tests/test_assignments.py#L115), [T10](../tests/test_epic5.py#L168), [T14](../tests/test_planning_checks.py#L324), [T18](../tests/test_operations.py#L133) | Replacement covers an empty eligible pool, candidate details, maximum excess, overlap and same-day conflicts. |
| **AC-09** Cancel a replacement | Covered | [T2](../tests/test_assignments.py#L115), [T13](../tests/test_planning_checks.py#L220) | Following the replacement return path retains the original task and assignment count. |
| **AC-10** Recheck eligibility at confirmation | Covered | [T2](../tests/test_assignments.py#L115), [T3](../tests/test_assignments.py#L145) | Revocation after selection rejects the swap with eligibility feedback and retains the original occupant. |
| **AC-11** Preserve the original assignment on failure | Covered | [T2](../tests/test_assignments.py#L115), [T3](../tests/test_assignments.py#L145), [T17](../tests/test_operations.py#L172) | A forced post-write failure rolls back links, vacancies, warning counts and both workloads. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_assignments.py`](../tests/test_assignments.py) | **T1** `test_retained_identity_and_empty_states`<br>**T2** `test_replace_atomic_and_preserve_original`<br>**T3** `test_replace_stale_candidate_and_mismatched_confirmation`<br>**T4** `test_remove_confirm_cancel_and_restore_scope`<br>**T5** `test_access_and_self_assignment`<br>**T6** `test_same_activity_preview_and_filtered_return`<br>**T7** `test_duplicate_occupants_are_displayed_once` (Supports AC-02) |
| [`tests/test_epic3_concurrency.py`](../tests/test_epic3_concurrency.py) | **T8** `test_competing_coordinators` |
| [`tests/test_epic5.py`](../tests/test_epic5.py) | **T9** `test_preview_tracks_distinct_days_and_independent_changes`<br>**T10** `test_saved_snapshot_and_preview_match_without_writes`<br>**T11** `test_same_day_nonoverlapping_tasks_and_same_task_on_different_dates`<br>**T12** `test_restricted_preview_distinguishes_empty_from_unloaded` (Supports AC-08) |
| [`tests/test_planning_checks.py`](../tests/test_planning_checks.py) | **T13** `test_correction_returns_to_current_results`<br>**T14** `test_replace_from_warning_preserves_other_issues` |
| [`tests/test_report_review.py`](../tests/test_report_review.py) | **T15** `test_full_planning_after_publication` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | **T16** `test_us110` |
| [`tests/test_operations.py`](../tests/test_operations.py) | **T17** `test_atomic_staffing`<br>**T18** `test_candidate_details`<br>**T19** `test_operational_denials` |
| [`tests/test_publication.py`](../tests/test_publication.py) | **T20** `test_reported_removal` |

[Back to index](#user-story-implementation-index)

## US-503

**[Check task coverage and identify shortages](specs/05%20User%20stories/Epic%205%20Planning%20Assign%20volunteers%2C%20validate%20coverage%20and%20identify%20shortages/US-503-check-task-coverage-and-identify-shortages.md)**

Count vacancies per task using distinct occupants. Keep the complete review separate from filtered display totals.

| Source file | Functions, methods and classes |
| --- | --- |
| [`src/planning/checks.py`](../src/planning/checks.py) | `check_activities`, `PlanningCheck`, `show_results`, `PlanningCheck.total`, `PlanningCheck.categories`, `PlanningCheck.items`, `PlanningCheck.location` |
| [`src/accounts/access.py`](../src/accounts/access.py) | `protected` |
| [`src/accounts/roles.py`](../src/accounts/roles.py) | `roles`, `permissions` |
| [`src/activities/models.py`](../src/activities/models.py) | `Activity.total_unfilled`, `MannedActivityTask.filled`, `MannedActivityTask.occupants`, `MannedActivityTask.unfilled`, `Activity`, `MannedActivityTask` |
| [`src/activities/services.py`](../src/activities/services.py) | `schedule` |
| [`src/planning/models.py`](../src/planning/models.py) | `Assignment` |
| [`src/planning/overview.py`](../src/planning/overview.py) | `review`, `month_key`, `adjacent`, `initial_position` |
| [`src/static/calendar.js`](../src/static/calendar.js) | `selectedDates`, `displayMonth`, `refresh`, `showSelection` |
| [`src/static/planning.js`](../src/static/planning.js) | `showScope`, `pendingScope` |
| [`src/validation/planning.py`](../src/validation/planning.py) | `LogicalAssignment`, `ScheduledTask`, `ScheduledTask.day`, `Workload`, `Workload.warnings`, `Warning`, `PlanningSnapshot`, `PlanningSnapshot.load`, `PlanningSnapshot.from_rows`, `PlanningSnapshot.validate`, `Validation`, `Validation.for_activities` |
| [`src/volunteers/forms.py`](../src/volunteers/forms.py) | `PeriodForm` |
| [`src/volunteers/views.py`](../src/volunteers/views.py) | `select_period`, `planning`, `planning_page`, `work` |

**Templates** · [`src/templates/activities/controls.html`](../src/templates/activities/controls.html), [`src/templates/activities/counts.html`](../src/templates/activities/counts.html), [`src/templates/activities/list.html`](../src/templates/activities/list.html), [`src/templates/activities/tasks.html`](../src/templates/activities/tasks.html), [`src/templates/calendar.html`](../src/templates/calendar.html), [`src/templates/planning/checked.html`](../src/templates/planning/checked.html), [`src/templates/planning/results.html`](../src/templates/planning/results.html), [`src/templates/work.html`](../src/templates/work.html)

### US-503 acceptance coverage

| Criterion | Coverage | Tests | Evidence |
| --- | --- | --- |
| **AC-01** Find every vacancy | Covered | [T4](../tests/test_epic3.py#L218), [T6](../tests/test_epic3.py#L378), [T11](../tests/test_planning_checks.py#L93), [T17](../tests/test_operations.py#L91) | Checks task shortfalls of two, one and zero against the activity total of three. |
| **AC-02** Use the scheduled requirement | Covered | [T3](../tests/test_epic3.py#L188), [T4](../tests/test_epic3.py#L218), [T17](../tests/test_operations.py#L91) | Changing the catalogue default after scheduling leaves the copied requirement and shortfall intact. |
| **AC-03** Count people once per task | Covered | [T5](../tests/test_epic3.py#L243), [T16](../tests/test_planning_checks.py#L279), [T18](../tests/test_operations.py#L125), [T20](../tests/test_assignments.py#L255), [T21](../tests/test_epic5.py#L73) | A repeated reference and a second distinct occupant fill two of three positions. |
| **AC-04** Separate shortages from warnings | Covered | [T1](../tests/test_assignments.py#L59), [T10](../tests/test_planning_checks.py#L62), [T11](../tests/test_planning_checks.py#L93) | A warned placement counts toward coverage and vacancies on other tasks stay separate. |
| **AC-05** Recheck current planning | Covered | [T1](../tests/test_assignments.py#L59), [T13](../tests/test_planning_checks.py#L132) | A saved placement fills a vacancy and a fresh review excludes deleted work. |
| **AC-06** Choose the review scope | Covered | [T2](../tests/test_epic2.py#L247), [T8](../tests/test_epic3.py#L421), [T12](../tests/test_planning_checks.py#L116), [T17](../tests/test_operations.py#L91) | An unparameterized Coordinator visit selects the current Belgian month and monthly scope. |
| **AC-07** Review activity totals and expand tasks | Covered | [T6](../tests/test_epic3.py#L378), [T8](../tests/test_epic3.py#L421), [T10](../tests/test_planning_checks.py#L62), [T19](../tests/test_live_workflows.py#L189) | Expanding the schedule shows matching task, activity and overall counts for all three staffing states. |
| **AC-08** Filter the overview | Covered | [T10](../tests/test_planning_checks.py#L62), [T11](../tests/test_planning_checks.py#L93) | Checks combined filters including a fully staffed occurrence with warnings and an entirely empty one. |
| **AC-09** Distinguish staffing levels from warnings | Covered | [T7](../tests/test_epic3.py#L413), [T10](../tests/test_planning_checks.py#L62), [T11](../tests/test_planning_checks.py#L93), [T19](../tests/test_live_workflows.py#L189) | Chromium verifies green, orange and red backgrounds on tasks and activities, with separate warning indicators on full work. |
| **AC-10** Validate beyond the displayed scope | Covered | [T9](../tests/test_epic5.py#L121), [T10](../tests/test_planning_checks.py#L62), [T12](../tests/test_planning_checks.py#L116), [T15](../tests/test_planning_checks.py#L179) | Full-month and cross-boundary conflicts retain hidden context without counting hidden staffing. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_assignments.py`](../tests/test_assignments.py) | **T1** `test_assign_with_projected_warnings`<br>**T20** `test_duplicate_occupants_are_displayed_once` |
| [`tests/test_epic2.py`](../tests/test_epic2.py) | **T2** `test_ux203_profile_to_personal_planning` |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | **T3** `test_us302_304_removed_sources_and_monthly_counts`<br>**T4** `test_us306_307_coverage`<br>**T5** `test_us306_duplicate_references`<br>**T6** `test_us307_folded_summary_per_occurrence`<br>**T7** `test_us307_folded_fully_staffed`<br>**T8** `test_ux307_scope_filters_and_totals` |
| [`tests/test_epic5.py`](../tests/test_epic5.py) | **T9** `test_scope_uses_entire_month_and_counts_people_independently`<br>**T21** `test_duplicate_references_do_not_multiply_conflicts` |
| [`tests/test_planning_checks.py`](../tests/test_planning_checks.py) | **T10** `test_q504_badges_filter_and_summary`<br>**T11** `test_q503_filter_combinations_no_matches_and_empty_scope`<br>**T12** `test_external_overlap_single_and_range`<br>**T13** `test_recheck_changes_and_failure`<br>**T14** `test_operational_access_only` (Supports AC-08)<br>**T15** `test_hidden_assignment_review_and_shared_issues`<br>**T16** `test_q505_logical_assignment_counts` |
| [`tests/test_operations.py`](../tests/test_operations.py) | **T17** `test_visible_shortfalls`<br>**T18** `test_two_distinct_occupants` |
| [`tests/test_live_workflows.py`](../tests/test_live_workflows.py) | **T19** `test_expanded_colours` |

[Back to index](#user-story-implementation-index)

## US-504

**[Check availability and monthly commitments](specs/05%20User%20stories/Epic%205%20Planning%20Assign%20volunteers%2C%20validate%20coverage%20and%20identify%20shortages/US-504-check-availability-and-monthly-commitments.md)**

Check each person’s availability and monthly maximum across their complete workload before selecting relevant warnings.

| Source file | Functions, methods and classes |
| --- | --- |
| [`src/validation/planning.py`](../src/validation/planning.py) | `Workload.warnings`, `Category`, `ScheduledTask`, `ScheduledTask.day`, `LogicalAssignment`, `Warning`, `Warning.volunteer_id`, `Validation`, `Validation.counts`, `Validation.for_activities`, `Validation.for_assignment`, `Workload`, `Workload.assigned_days`, `PlanningSnapshot`, `PlanningSnapshot.load`, `PlanningSnapshot.from_rows`, `PlanningSnapshot.validate` |
| [`src/accounts/access.py`](../src/accounts/access.py) | `protected` |
| [`src/accounts/roles.py`](../src/accounts/roles.py) | `roles`, `permissions` |
| [`src/activities/models.py`](../src/activities/models.py) | `MannedActivityTask.occupants`, `Activity`, `MannedActivityTask`, `Activity.total_unfilled`, `MannedActivityTask.filled`, `MannedActivityTask.unfilled` |
| [`src/activities/services.py`](../src/activities/services.py) | `schedule` |
| [`src/planning/assignments.py`](../src/planning/assignments.py) | `candidate_list`, `related_names`, `explain` |
| [`src/planning/checks.py`](../src/planning/checks.py) | `PlanningCheck`, `PlanningCheck.total`, `PlanningCheck.location`, `PlanningCheck.items`, `PlanningCheck.categories`, `PlanningCheck.detail`, `show_results`, `check_activities` |
| [`src/planning/models.py`](../src/planning/models.py) | `Assignment` |
| [`src/planning/overview.py`](../src/planning/overview.py) | `review`, `month_key`, `adjacent`, `initial_position` |
| [`src/planning/views.py`](../src/planning/views.py) | `saved_summary` |
| [`src/reporting/views.py`](../src/reporting/views.py) | `review_period` |
| [`src/static/calendar.js`](../src/static/calendar.js) | `selectedDates`, `displayMonth`, `refresh`, `showSelection` |
| [`src/static/planning.js`](../src/static/planning.js) | `pendingScope`, `showScope` |
| [`src/validation/availability.py`](../src/validation/availability.py) | `AvailabilityWarning`, `availability_warnings` |
| [`src/validation/monthly.py`](../src/validation/monthly.py) | `MonthlyComparison`, `MonthlyComparison.exceeded`, `MonthlyComparison.difference` |
| [`src/volunteers/forms.py`](../src/volunteers/forms.py) | `PeriodForm` |
| [`src/volunteers/models.py`](../src/volunteers/models.py) | `AvailableDate`, `MonthLimit` |
| [`src/volunteers/views.py`](../src/volunteers/views.py) | `select_period`, `planning`, `planning_page`, `work` |

**Templates** · [`src/templates/activities/controls.html`](../src/templates/activities/controls.html), [`src/templates/activities/counts.html`](../src/templates/activities/counts.html), [`src/templates/activities/list.html`](../src/templates/activities/list.html), [`src/templates/activities/tasks.html`](../src/templates/activities/tasks.html), [`src/templates/planning/categories.html`](../src/templates/planning/categories.html), [`src/templates/planning/checked.html`](../src/templates/planning/checked.html), [`src/templates/planning/related.html`](../src/templates/planning/related.html), [`src/templates/planning/results.html`](../src/templates/planning/results.html), [`src/templates/planning/saved.html`](../src/templates/planning/saved.html), [`src/templates/planning/warnings.html`](../src/templates/planning/warnings.html), [`src/templates/work.html`](../src/templates/work.html)

**Supporting files** · [`src/config/settings.py`](../src/config/settings.py)

### US-504 acceptance coverage

| Criterion | Coverage | Tests | Evidence |
| --- | --- | --- |
| **AC-01** Missing availability | Covered | [T5](../tests/test_epic4.py#L95), [T6](../tests/test_epic4.py#L117), [T13](../tests/test_epic5.py#L210), [T14](../tests/test_epic5.py#L226), [T20](../tests/test_planning_checks.py#L179) | Checks person and placement references, affected day and retained assignments. |
| **AC-02** Use the start date | Covered | [T3](../tests/test_epic2.py#L121), [T5](../tests/test_epic4.py#L95), [T9](../tests/test_epic5.py#L109) | Availability on the overnight start alone suffices and only January gains a day. |
| **AC-03** Count distinct days across activity types | Covered | [T3](../tests/test_epic2.py#L121), [T8](../tests/test_epic5.py#L73), [T10](../tests/test_epic5.py#L121), [T11](../tests/test_epic5.py#L135), [T28](../tests/test_profile_scenarios.py#L155) | Two types on one day plus another day stay within the maximum of two. A third distinct date triggers the monthly warning. |
| **AC-04** Distinguish zero from no limit | Covered | [T1](../tests/test_assignments.py#L59), [T10](../tests/test_epic5.py#L121), [T22](../tests/test_planning_checks.py#L279) | Tests zero and unset maxima independently, including a one-day assignment. |
| **AC-05** Revalidate current information | Covered | [T5](../tests/test_epic4.py#L95), [T12](../tests/test_epic5.py#L168), [T18](../tests/test_planning_checks.py#L132), [T28](../tests/test_profile_scenarios.py#L155) | Independent corrections remove only the corresponding availability or maximum warning and preserve placements. |
| **AC-06** Keep eligibility checks separate | Covered | [T2](../tests/test_assignments.py#L161), [T12](../tests/test_epic5.py#L168) | Removing eligibility creates no retrospective warning and re-adding the former occupant fails. |
| **AC-07** Refresh automatically | Covered | [T4](../tests/test_epic3.py#L188), [T18](../tests/test_planning_checks.py#L132), [T23](../tests/test_planning_checks.py#L324), [T25](../tests/test_report_review.py#L171), [T29](../tests/test_operations.py#L172), [T31](../tests/test_publication.py#L76) | Moving shifts recalculates both old and new conflict pairs. A swap transfers the working day between Volunteers. |
| **AC-08** Include changes made by others | Covered | [T18](../tests/test_planning_checks.py#L132), [T26](../tests/test_report_review.py#L206), [T28](../tests/test_profile_scenarios.py#L155) | The original Coordinator overview reflects date and limit changes made in a separate owner session. |
| **AC-09** Run the same checks on demand | Covered | [T15](../tests/test_planning_checks.py#L62), [T17](../tests/test_planning_checks.py#L116), [T18](../tests/test_planning_checks.py#L132), [T19](../tests/test_planning_checks.py#L155), [T22](../tests/test_planning_checks.py#L279) | Automatic and requested checks read fresh data, retain external conflicts and leave placement IDs intact. |
| **AC-10** Inspect the results | Covered | [T7](../tests/test_epic5.py#L37), [T15](../tests/test_planning_checks.py#L62), [T16](../tests/test_planning_checks.py#L93), [T20](../tests/test_planning_checks.py#L179), [T21](../tests/test_planning_checks.py#L253), [T30](../tests/test_operations.py#L218) | The Belgian completion time matches the check. Each populated category links to assignment detail. |
| **AC-11** Revalidate before report generation | Covered | [T24](../tests/test_report_review.py#L121), [T25](../tests/test_report_review.py#L171), [T26](../tests/test_report_review.py#L206), [T27](../tests/test_report_review.py#L285) | A fresh final comparison blocks stale results and permits unchanged warned or understaffed schedules to generate. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_assignments.py`](../tests/test_assignments.py) | **T1** `test_assign_with_projected_warnings`<br>**T2** `test_remove_confirm_cancel_and_restore_scope` |
| [`tests/test_epic2.py`](../tests/test_epic2.py) | **T3** `test_us203_live_comparison` |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | **T4** `test_us302_304_removed_sources_and_monthly_counts` |
| [`tests/test_epic4.py`](../tests/test_epic4.py) | **T5** `test_us402_overnight_and_restoration`<br>**T6** `test_br007_groups_by_belgian_day_and_volunteer` |
| [`tests/test_epic5.py`](../tests/test_epic5.py) | **T7** `test_q504_shared_warnings_are_counted_once`<br>**T8** `test_duplicate_references_do_not_multiply_conflicts`<br>**T9** `test_repeated_hour_uses_instants_and_belgian_date`<br>**T10** `test_scope_uses_entire_month_and_counts_people_independently`<br>**T11** `test_preview_tracks_distinct_days_and_independent_changes`<br>**T12** `test_saved_snapshot_and_preview_match_without_writes`<br>**T13** `test_same_day_nonoverlapping_tasks_and_same_task_on_different_dates`<br>**T14** `test_restricted_preview_distinguishes_empty_from_unloaded` |
| [`tests/test_planning_checks.py`](../tests/test_planning_checks.py) | **T15** `test_q504_badges_filter_and_summary`<br>**T16** `test_q503_filter_combinations_no_matches_and_empty_scope`<br>**T17** `test_external_overlap_single_and_range`<br>**T18** `test_recheck_changes_and_failure`<br>**T19** `test_operational_access_only`<br>**T20** `test_hidden_assignment_review_and_shared_issues`<br>**T21** `test_detail_permissions_and_failed_read`<br>**T22** `test_q505_logical_assignment_counts`<br>**T23** `test_replace_from_warning_preserves_other_issues` |
| [`tests/test_report_review.py`](../tests/test_report_review.py) | **T24** `test_fresh_check_shared_warning_and_external_context`<br>**T25** `test_equal_count_replacement_and_repeated_checks`<br>**T26** `test_relevant_external_changes_and_irrelevant_edits`<br>**T27** `test_download_exact_snapshot_and_printable_content` |
| [`tests/test_profile_scenarios.py`](../tests/test_profile_scenarios.py) | **T28** `test_live_workload` |
| [`tests/test_operations.py`](../tests/test_operations.py) | **T29** `test_atomic_staffing`<br>**T30** `test_warning_drilldown` |
| [`tests/test_publication.py`](../tests/test_publication.py) | **T31** `test_move_after_check` |

[Back to index](#user-story-implementation-index)

## US-505

**[Review assignment conflicts](specs/05%20User%20stories/Epic%205%20Planning%20Assign%20volunteers%2C%20validate%20coverage%20and%20identify%20shortages/US-505-review-assignment-conflicts.md)**

Follow conflicts across the review boundary. Distinguish duplicate references, multiple tasks, same-day work and time overlaps.

| Source file | Functions, methods and classes |
| --- | --- |
| [`src/planning/checks.py`](../src/planning/checks.py) | `PlanningCheck.detail`, `PlanningCheck`, `PlanningCheck.total`, `PlanningCheck.location`, `PlanningCheck.items`, `PlanningCheck.categories`, `show_results`, `check_activities` |
| [`src/accounts/access.py`](../src/accounts/access.py) | `protected` |
| [`src/accounts/roles.py`](../src/accounts/roles.py) | `roles`, `permissions` |
| [`src/activities/models.py`](../src/activities/models.py) | `MannedActivityTask.filled`, `MannedActivityTask.occupants`, `MannedActivityTask.repeated`, `Activity`, `MannedActivityTask`, `Activity.total_unfilled`, `MannedActivityTask.unfilled` |
| [`src/activities/services.py`](../src/activities/services.py) | `schedule` |
| [`src/planning/assignments.py`](../src/planning/assignments.py) | `candidate_list`, `related_names`, `explain` |
| [`src/planning/models.py`](../src/planning/models.py) | `Assignment` |
| [`src/planning/overview.py`](../src/planning/overview.py) | `review`, `month_key`, `adjacent`, `initial_position` |
| [`src/planning/views.py`](../src/planning/views.py) | `saved_summary`, `assignment_page` |
| [`src/reporting/views.py`](../src/reporting/views.py) | `review_period` |
| [`src/static/calendar.js`](../src/static/calendar.js) | `selectedDates`, `displayMonth`, `refresh`, `showSelection` |
| [`src/static/planning.js`](../src/static/planning.js) | `pendingScope`, `showScope` |
| [`src/validation/planning.py`](../src/validation/planning.py) | `Category`, `ScheduledTask`, `ScheduledTask.day`, `LogicalAssignment`, `Warning`, `Warning.volunteer_id`, `Validation`, `Validation.counts`, `Validation.for_activities`, `Validation.for_assignment`, `_overlaps`, `Workload`, `Workload.warnings`, `PlanningSnapshot`, `PlanningSnapshot.load`, `PlanningSnapshot.from_rows`, `PlanningSnapshot.validate` |
| [`src/volunteers/forms.py`](../src/volunteers/forms.py) | `PeriodForm` |
| [`src/volunteers/models.py`](../src/volunteers/models.py) | `AvailableDate`, `MonthLimit` |
| [`src/volunteers/views.py`](../src/volunteers/views.py) | `select_period`, `planning`, `planning_page`, `work` |

**Templates** · [`src/templates/activities/controls.html`](../src/templates/activities/controls.html), [`src/templates/activities/counts.html`](../src/templates/activities/counts.html), [`src/templates/activities/interval.html`](../src/templates/activities/interval.html), [`src/templates/activities/list.html`](../src/templates/activities/list.html), [`src/templates/activities/tasks.html`](../src/templates/activities/tasks.html), [`src/templates/planning/categories.html`](../src/templates/planning/categories.html), [`src/templates/planning/checked.html`](../src/templates/planning/checked.html), [`src/templates/planning/related.html`](../src/templates/planning/related.html), [`src/templates/planning/results.html`](../src/templates/planning/results.html), [`src/templates/planning/saved.html`](../src/templates/planning/saved.html), [`src/templates/planning/warnings.html`](../src/templates/planning/warnings.html), [`src/templates/work.html`](../src/templates/work.html)

**Supporting files** · [`src/planning/migrations/0002_initial.py`](../src/planning/migrations/0002_initial.py)

### US-505 acceptance coverage

| Criterion | Coverage | Tests | Evidence |
| --- | --- | --- |
| **AC-01** Two tasks in one activity | Covered | [T3](../tests/test_assignments.py#L206), [T12](../tests/test_epic5.py#L135), [T23](../tests/test_planning_checks.py#L279) | Q-021 supersedes the original two-warning example. One occurrence yields only multiple tasks until a separate same-day activity exists. |
| **AC-02** Same day without overlap | Covered | [T10](../tests/test_epic5.py#L96), [T11](../tests/test_epic5.py#L109), [T14](../tests/test_epic5.py#L210), [T23](../tests/test_planning_checks.py#L279) | Separate non-overlapping activities on one day yield only the daily conflict. |
| **AC-03** Overlap across months | Covered | [T8](../tests/test_epic5.py#L54), [T16](../tests/test_planning_checks.py#L116), [T27](../tests/test_report_review.py#L206) | Crossing a month and year boundary produces overlap without a same-day warning. |
| **AC-04** Duplicate reference | Covered | [T4](../tests/test_assignments.py#L255), [T6](../tests/test_epic3.py#L243), [T9](../tests/test_epic5.py#L73), [T23](../tests/test_planning_checks.py#L279) | Imported duplicates produce one warning and one occupied position. |
| **AC-05** Show simultaneous warnings | Covered | [T7](../tests/test_epic5.py#L37), [T9](../tests/test_epic5.py#L73), [T13](../tests/test_epic5.py#L168), [T15](../tests/test_planning_checks.py#L62), [T19](../tests/test_planning_checks.py#L179) | Four simultaneous categories remain visible with placements and vacancies intact. |
| **AC-06** Review after correction | Covered | [T17](../tests/test_planning_checks.py#L132), [T21](../tests/test_planning_checks.py#L220) | Removing one conflicting placement clears both warnings and creates a vacancy. |
| **AC-07** Restrict validation | Covered | [T18](../tests/test_planning_checks.py#L155), [T22](../tests/test_planning_checks.py#L253) | Volunteers can inspect work but cannot run checks, inspect details or change placements. |
| **AC-08** Explain each warning on the assignment | Covered | [T19](../tests/test_planning_checks.py#L179), [T20](../tests/test_planning_checks.py#L204), [T23](../tests/test_planning_checks.py#L279), [T25](../tests/test_report_review.py#L121), [T28](../tests/test_operations.py#L218) | Checks identity, interval, staffing and all six Dutch explanations including an imported duplicate. |
| **AC-09** Review without acknowledgement | Covered | [T19](../tests/test_planning_checks.py#L179), [T21](../tests/test_planning_checks.py#L220), [T28](../tests/test_operations.py#L218) | Viewing warnings and returning records no acknowledgement or dismissal. |
| **AC-10** Keep unresolved warnings visible to all Coordinators | Covered | [T21](../tests/test_planning_checks.py#L220), [T24](../tests/test_planning_checks.py#L324), [T28](../tests/test_operations.py#L218) | Both reviewers see matching category and activity counts before and after a partial correction. |
| **AC-11** Keep warnings non-blocking | Covered | [T1](../tests/test_assignments.py#L59), [T2](../tests/test_assignments.py#L115), [T24](../tests/test_planning_checks.py#L324), [T26](../tests/test_report_review.py#L171) | Warnings permit assignment, swaps and generation while eligibility and capacity remain mandatory. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_assignments.py`](../tests/test_assignments.py) | **T1** `test_assign_with_projected_warnings`<br>**T2** `test_replace_atomic_and_preserve_original`<br>**T3** `test_same_activity_preview_and_filtered_return`<br>**T4** `test_duplicate_occupants_are_displayed_once`<br>**T5** `test_preview_overlap_across_belgian_midnight` (Supports AC-03) |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | **T6** `test_us306_duplicate_references` |
| [`tests/test_epic5.py`](../tests/test_epic5.py) | **T7** `test_q504_shared_warnings_are_counted_once`<br>**T8** `test_cross_year_overlap_includes_context_without_unrelated_warnings`<br>**T9** `test_duplicate_references_do_not_multiply_conflicts`<br>**T10** `test_each_overlapping_pair_once_and_touching_intervals_are_separate` (Supports AC-03)<br>**T11** `test_repeated_hour_uses_instants_and_belgian_date`<br>**T12** `test_preview_tracks_distinct_days_and_independent_changes`<br>**T13** `test_saved_snapshot_and_preview_match_without_writes`<br>**T14** `test_same_day_nonoverlapping_tasks_and_same_task_on_different_dates` |
| [`tests/test_planning_checks.py`](../tests/test_planning_checks.py) | **T15** `test_q504_badges_filter_and_summary`<br>**T16** `test_external_overlap_single_and_range`<br>**T17** `test_recheck_changes_and_failure`<br>**T18** `test_operational_access_only`<br>**T19** `test_hidden_assignment_review_and_shared_issues`<br>**T20** `test_outside_assignment_has_own_explanations`<br>**T21** `test_correction_returns_to_current_results`<br>**T22** `test_detail_permissions_and_failed_read`<br>**T23** `test_q505_logical_assignment_counts`<br>**T24** `test_replace_from_warning_preserves_other_issues` |
| [`tests/test_report_review.py`](../tests/test_report_review.py) | **T25** `test_fresh_check_shared_warning_and_external_context`<br>**T26** `test_equal_count_replacement_and_repeated_checks`<br>**T27** `test_relevant_external_changes_and_irrelevant_edits` |
| [`tests/test_operations.py`](../tests/test_operations.py) | **T28** `test_warning_drilldown` |

[Back to index](#user-story-implementation-index)

## US-601

**[Generate a planning report](specs/05%20User%20stories/Epic%206%20Publication%20Publish%20schedules%20and%20allow%20volunteers%20to%20consult%20them/US-601-generate-a-planning-report.md)**

Recheck the inclusive period against the signed review. Render a PDF from the final read only when the reviewed details match.

| Source file | Functions, methods and classes |
| --- | --- |
| [`src/reporting/views.py`](../src/reporting/views.py) | `report`, `endpoint`, `ReportPeriod`, `ReportPeriod.clean`, `review_period` |
| [`src/accounts/access.py`](../src/accounts/access.py) | `protected` |
| [`src/accounts/management_views.py`](../src/accounts/management_views.py) | `anonymise`, `remove` |
| [`src/accounts/roles.py`](../src/accounts/roles.py) | `roles`, `permissions` |
| [`src/activities/models.py`](../src/activities/models.py) | `Activity.total_unfilled`, `MannedActivityTask.filled`, `MannedActivityTask.occupants`, `MannedActivityTask.unfilled`, `Activity`, `MannedActivityTask` |
| [`src/activities/services.py`](../src/activities/services.py) | `schedule` |
| [`src/activities/views.py`](../src/activities/views.py) | `coordinator` |
| [`src/planning/assignments.py`](../src/planning/assignments.py) | `related_names`, `explain` |
| [`src/planning/checks.py`](../src/planning/checks.py) | `PlanningCheck`, `PlanningCheck.total`, `PlanningCheck.location`, `PlanningCheck.items`, `PlanningCheck.categories`, `PlanningCheck.detail`, `show_results`, `check_activities` |
| [`src/planning/models.py`](../src/planning/models.py) | `Assignment` |
| [`src/planning/overview.py`](../src/planning/overview.py) | `review` |
| [`src/reporting/pdf.py`](../src/reporting/pdf.py) | `text`, `activity_table`, `render_pdf`, `render_pdf.page` |
| [`src/reporting/review.py`](../src/reporting/review.py) | `interval`, `capture`, `review_salt`, `previous_review`, `label`, `totals`, `active_volunteers`, `task_text`, `warning_text`, `changes`, `compare` |
| [`src/reporting/temporary.py`](../src/reporting/temporary.py) | `Report`, `store`, `discard` |
| [`src/static/calendar.js`](../src/static/calendar.js) | `selectedDates`, `displayMonth`, `refresh`, `showSelection` |
| [`src/validation/monthly.py`](../src/validation/monthly.py) | `MonthlyComparison`, `MonthlyComparison.exceeded`, `MonthlyComparison.difference` |
| [`src/validation/planning.py`](../src/validation/planning.py) | `Category`, `ScheduledTask`, `ScheduledTask.day`, `LogicalAssignment`, `Warning`, `Warning.volunteer_id`, `Validation`, `Validation.counts`, `Validation.for_activities`, `Validation.for_assignment`, `_overlaps`, `Workload`, `Workload.warnings`, `PlanningSnapshot`, `PlanningSnapshot.load`, `PlanningSnapshot.from_rows`, `PlanningSnapshot.validate` |
| [`src/volunteers/views.py`](../src/volunteers/views.py) | `planning_page` |

**Templates** · [`src/templates/activities/interval.html`](../src/templates/activities/interval.html), [`src/templates/calendar.html`](../src/templates/calendar.html), [`src/templates/planning/categories.html`](../src/templates/planning/categories.html), [`src/templates/planning/checked.html`](../src/templates/planning/checked.html), [`src/templates/planning/related.html`](../src/templates/planning/related.html), [`src/templates/planning/warnings.html`](../src/templates/planning/warnings.html), [`src/templates/reporting/comparison.html`](../src/templates/reporting/comparison.html), [`src/templates/reporting/report.html`](../src/templates/reporting/report.html)

**Browser** · [`src/static/planning.js`](../src/static/planning.js), [`src/static/report.js`](../src/static/report.js)

**Supporting files** · [`src/config/formats/nl_BE/formats.py`](../src/config/formats/nl_BE/formats.py), [`src/config/settings.py`](../src/config/settings.py)

### US-601 acceptance coverage

| Criterion | Coverage | Tests | Evidence |
| --- | --- | --- |
| **AC-01** Report the selected period | Covered | [T4](../tests/test_report_review.py#L104), [T12](../tests/test_report_review.py#L285), [T17](../tests/test_publication.py#L137) | PDF output includes work at both endpoints and excludes occurrences just outside the period. |
| **AC-02** Revalidate immediately before generation | Covered | [T8](../tests/test_report_review.py#L206), [T18](../tests/test_publication.py#L180) | Withdrawal after review adds an availability warning and requires a new review before generation. |
| **AC-03** Publish with unresolved issues | Covered | [T5](../tests/test_report_review.py#L121), [T7](../tests/test_report_review.py#L171), [T12](../tests/test_report_review.py#L285), [T17](../tests/test_publication.py#L137) | Overlapping assignments and unstaffed work appear in one report without changing links. |
| **AC-04** Keep planning open | Covered | [T7](../tests/test_report_review.py#L171), [T12](../tests/test_report_review.py#L285), [T19](../tests/test_publication.py#L76) | Generation requires no approval, leaves activities unchanged, sends no notification and allows immediate rescheduling. |
| **AC-05** Restrict publication | Covered | [T1](../tests/test_report_review.py#L53), [T11](../tests/test_report_review.py#L262), [T20](../tests/test_publication.py#L206) | Direct final submissions with a valid review from both restricted roles are refused. |
| **AC-06** Preselect the displayed period | Covered | [T2](../tests/test_report_review.py#L75), [T11](../tests/test_report_review.py#L262), [T23](../tests/test_live_workflows.py#L343) | Calendar changes to both endpoints appear in the generated period and determine included work. |
| **AC-07** Include both boundary dates | Covered | [T4](../tests/test_report_review.py#L104) | Uses local starts on both boundaries and excludes the preceding overnight start and the next day. |
| **AC-08** Allow single-day and longer periods | Covered | [T2](../tests/test_report_review.py#L75), [T4](../tests/test_report_review.py#L104), [T12](../tests/test_report_review.py#L285), [T21](../tests/test_publication.py#L232) | A fixed clock verifies generation for entirely past and entirely future periods alongside single-day and multi-month checks. |
| **AC-09** Validate dates before generation | Covered | [T3](../tests/test_report_review.py#L94) | All three exact field messages are checked before validation proceeds. |
| **AC-10** Handle an empty period | Covered | [T4](../tests/test_report_review.py#L104), [T7](../tests/test_report_review.py#L171), [T22](../tests/test_publication.py#L240) | Empty results keep editable dates and invoke neither rendering nor temporary file storage. |
| **AC-11** Include entirely unstaffed activities | Covered | [T13](../tests/test_report_review.py#L323), [T15](../tests/test_report_review.py#L388) | A lone unstaffed occurrence produces a file and unstaffed rows appear in generated PDFs. |
| **AC-12** Default to the day of a single activity | Covered | [T2](../tests/test_report_review.py#L75), [T23](../tests/test_live_workflows.py#L343) | The single-activity report link starts on the occurrence date and supports calendar adjustment and generation. |
| **AC-13** Refresh a changed review | Covered | [T2](../tests/test_report_review.py#L75), [T7](../tests/test_report_review.py#L171), [T8](../tests/test_report_review.py#L206), [T9](../tests/test_report_review.py#L231), [T10](../tests/test_report_review.py#L246) | Checks successive comparisons, prior and current checks, changed details, retry and the planning return destination. |
| **AC-14** Detect changes with equal totals | Covered | [T7](../tests/test_report_review.py#L171) | Detects replacement by name despite identical totals before releasing the schedule. |
| **AC-15** Check the impact on the selected period | Covered | [T8](../tests/test_report_review.py#L206) | Relevant external warning details trigger review even at equal counts. Irrelevant edits allow generation. |
| **AC-16** Recheck every generation attempt | Covered | [T7](../tests/test_report_review.py#L171), [T14](../tests/test_report_review.py#L373) | Each attempt compares with the latest successful review, including after a rendering failure. |
| **AC-17** Handle an empty period or failed final check | Covered | [T7](../tests/test_report_review.py#L171), [T10](../tests/test_report_review.py#L246), [T22](../tests/test_publication.py#L240) | Empty and failed final checks preserve both endpoints and create no file. Failure retains the prior check time. |
| **AC-18** Generate from the validated snapshot | Covered | [T7](../tests/test_report_review.py#L171), [T12](../tests/test_report_review.py#L285), [T18](../tests/test_publication.py#L180) | Editing during rendering leaves preview and download on the validated snapshot. The next report sees the edit. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_report_review.py`](../tests/test_report_review.py) | **T1** `test_coordinator_only_access_and_revocation`<br>**T2** `test_preselection_and_origin`<br>**T3** `test_field_errors_before_check`<br>**T4** `test_inclusive_belgian_starts_and_unstaffed_activities`<br>**T5** `test_fresh_check_shared_warning_and_external_context`<br>**T6** `test_failed_check_retains_period_and_retry` (Supports AC-17)<br>**T7** `test_equal_count_replacement_and_repeated_checks`<br>**T8** `test_relevant_external_changes_and_irrelevant_edits`<br>**T9** `test_anonymised_identity_is_masked_in_former_review`<br>**T10** `test_final_failure_retries_against_last_success`<br>**T11** `test_period_session_and_invalid_baselines_require_fresh_review`<br>**T12** `test_download_exact_snapshot_and_printable_content`<br>**T13** `test_reload_rotates_credentials_and_leave_only_ends_one_tab`<br>**T14** `test_render_failure_rechecks_before_retry`<br>**T15** `test_long_schedule_uses_whole_activity_page_breaks`<br>**T16** `test_replacement_is_local_to_originating_flow` (Supports AC-16) |
| [`tests/test_publication.py`](../tests/test_publication.py) | **T17** `test_pdf_boundaries`<br>**T18** `test_withdrawal_and_render_race`<br>**T19** `test_move_after_check`<br>**T20** `test_direct_generation`<br>**T21** `test_non_current_period`<br>**T22** `test_no_report_without_check` |
| [`tests/test_live_workflows.py`](../tests/test_live_workflows.py) | **T23** `test_report_lifetime` |

[Back to index](#user-story-implementation-index)

## US-602

**[Download a planning report](specs/05%20User%20stories/Epic%206%20Publication%20Publish%20schedules%20and%20allow%20volunteers%20to%20consult%20them/US-602-download-a-planning-report.md)**

Authorize file actions per session and tab. Preview and download serve the same temporary PDF.

| Source file | Functions, methods and classes |
| --- | --- |
| [`src/reporting/views.py`](../src/reporting/views.py) | `file_action`, `endpoint`, `ReportPeriod`, `ReportPeriod.clean`, `report`, `ready_page`, `ready`, `metadata`, `review_period` |
| [`src/accounts/access.py`](../src/accounts/access.py) | `protected` |
| [`src/accounts/management_views.py`](../src/accounts/management_views.py) | `anonymise`, `remove` |
| [`src/accounts/roles.py`](../src/accounts/roles.py) | `roles`, `permissions`, `revoke` |
| [`src/accounts/views.py`](../src/accounts/views.py) | `sign_out` |
| [`src/activities/views.py`](../src/activities/views.py) | `coordinator` |
| [`src/reporting/pdf.py`](../src/reporting/pdf.py) | `text`, `activity_table`, `render_pdf`, `render_pdf.page` |
| [`src/reporting/review.py`](../src/reporting/review.py) | `capture`, `compare`, `previous_review`, `review_salt` |
| [`src/reporting/temporary.py`](../src/reporting/temporary.py) | `Report`, `Report.filename`, `discard`, `clear_session`, `store`, `lookup` |
| [`src/static/report.js`](../src/static/report.js) | `find`, `api`, `body`, `closePreview`, `unavailable`, `request`, `run` |

**Templates** · [`src/templates/reporting/ready.html`](../src/templates/reporting/ready.html), [`src/templates/reporting/report.html`](../src/templates/reporting/report.html)

### US-602 acceptance coverage

| Criterion | Coverage | Tests | Evidence |
| --- | --- | --- |
| **AC-01** Download the snapshot | Covered | [T2](../tests/test_report_review.py#L285), [T11](../tests/test_publication.py#L137) | The PDF has no forms, annotations or active document actions. |
| **AC-02** Preserve previous copies | Covered | [T2](../tests/test_report_review.py#L285), [T9](../tests/test_report_review.py#L458), [T12](../tests/test_publication.py#L262) | The next PDF shows the replacement and omits the deleted activity. The earlier downloaded bytes remain unchanged. |
| **AC-03** Use scheduled data | Covered | [T8](../tests/test_report_review.py#L437) | After source renaming or deletion, checks retained IDs and the copied names, assigned Volunteer and vacancy count in a new PDF. |
| **AC-04** Protect personal information | Covered | [T2](../tests/test_report_review.py#L285), [T11](../tests/test_publication.py#L137) | Printed output excludes private dates, maxima, email addresses and a distinct internal Volunteer ID. |
| **AC-05** Restrict download access | Covered | [T4](../tests/test_report_review.py#L342) | A former coordinator with Volunteer access cannot preview or download. Volunteers retain read access to planning. |
| **AC-06** Produce a printable Dutch PDF | Covered | [T2](../tests/test_report_review.py#L285), [T6](../tests/test_report_review.py#L388), [T11](../tests/test_publication.py#L137) | Checks the logo image, Belgian-local timestamp, PDF-only output, Dutch labels, page layout and filename. |
| **AC-07** Organise the schedule by date, activity and task | Covered | [T2](../tests/test_report_review.py#L285), [T6](../tests/test_report_review.py#L388), [T11](../tests/test_publication.py#L137) | Printed activities follow chronological order across days and a shared task lists both names. |
| **AC-08** Show shortages and keep warnings in the application | Covered | [T1](../tests/test_report_review.py#L171), [T2](../tests/test_report_review.py#L285), [T11](../tests/test_publication.py#L137) | Full, partially occupied and empty rows show zero, one and two openings. Warning text stays outside the PDF. |
| **AC-09** Download exactly what was previewed | Covered | [T2](../tests/test_report_review.py#L285) | Preview and download are byte-identical after a schedule change with rendering explicitly disabled. |
| **AC-10** Allow immediate download | Covered | [T2](../tests/test_report_review.py#L285), [T11](../tests/test_publication.py#L137) | Direct download works before preview and leaves the mail outbox empty. |
| **AC-11** Keep no report archive | Covered | [T3](../tests/test_report_review.py#L323), [T7](../tests/test_report_review.py#L410), [T13](../tests/test_publication.py#L290) | Departure releases temporary storage and both credentials. Neither Coordinator can retrieve the file and no archive row is written. |
| **AC-12** Keep the same PDF through a refresh | Covered | [T2](../tests/test_report_review.py#L285), [T3](../tests/test_report_review.py#L323), [T14](../tests/test_live_workflows.py#L343) | Browser preview opens and closes. Downloads before and after reload match despite a scheduling edit. |
| **AC-13** End access on departure or replacement | Covered | [T3](../tests/test_report_review.py#L323), [T7](../tests/test_report_review.py#L410), [T15](../tests/test_live_workflows.py#L410) | Returning to planning, leaving for another screen or closing the tab requires no confirmation. Reopening the URL cannot recover the file. |
| **AC-14** End access when authorisation ends | Covered | [T4](../tests/test_report_review.py#L342), [T14](../tests/test_live_workflows.py#L343) | Session expiry clears an open PDF preview and returns to login. Separate tests cover role and session loss. |
| **AC-15** Retry a failed download | Covered | [T10](../tests/test_browser.py#L130) | Interrupts the first browser download. Retry saves identical bytes, keeps the displayed timestamp and calls the renderer only once overall. |
| **AC-16** Recover from an unavailable PDF | Covered | [T3](../tests/test_report_review.py#L323), [T4](../tests/test_report_review.py#L342), [T14](../tests/test_live_workflows.py#L343) | A lost file displays the unavailable notice and both recovery actions without silent regeneration. |
| **AC-17** Review current planning before regenerating | Covered | [T4](../tests/test_report_review.py#L342), [T14](../tests/test_live_workflows.py#L343) | Restart preserves editable endpoints and displays fresh results. Changing dates invalidates generation until another review. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_report_review.py`](../tests/test_report_review.py) | **T1** `test_equal_count_replacement_and_repeated_checks`<br>**T2** `test_download_exact_snapshot_and_printable_content`<br>**T3** `test_reload_rotates_credentials_and_leave_only_ends_one_tab`<br>**T4** `test_access_ends_on_role_loss_logout_or_anonymisation`<br>**T5** `test_render_failure_rechecks_before_retry` (Supports AC-17)<br>**T6** `test_long_schedule_uses_whole_activity_page_breaks`<br>**T7** `test_replacement_is_local_to_originating_flow`<br>**T8** `test_pdf_uses_scheduled_copies`<br>**T9** `test_full_planning_after_publication` |
| [`tests/test_browser.py`](../tests/test_browser.py) | **T10** `test_retry_download_keeps_original_pdf` |
| [`tests/test_publication.py`](../tests/test_publication.py) | **T11** `test_pdf_boundaries`<br>**T12** `test_publication_changes`<br>**T13** `test_no_archive` |
| [`tests/test_live_workflows.py`](../tests/test_live_workflows.py) | **T14** `test_report_lifetime`<br>**T15** `test_report_departure` |

[Back to index](#user-story-implementation-index)

## US-603

**[Consult the full current planning](specs/05%20User%20stories/Epic%206%20Publication%20Publish%20schedules%20and%20allow%20volunteers%20to%20consult%20them/US-603-consult-the-full-current-planning.md)**

Display the full schedule using local start dates and selected filters. Restrict management actions to coordinators outside assistance.

| Source file | Functions, methods and classes |
| --- | --- |
| [`src/planning/overview.py`](../src/planning/overview.py) | `review`, `month_key`, `adjacent`, `initial_position` |
| [`src/accounts/access.py`](../src/accounts/access.py) | `protected` |
| [`src/accounts/roles.py`](../src/accounts/roles.py) | `roles`, `permissions` |
| [`src/accounts/views.py`](../src/accounts/views.py) | `access_state` |
| [`src/activities/models.py`](../src/activities/models.py) | `Activity.total_unfilled`, `MannedActivityTask.filled`, `MannedActivityTask.occupants`, `MannedActivityTask.unfilled`, `Activity`, `MannedActivityTask` |
| [`src/activities/services.py`](../src/activities/services.py) | `schedule` |
| [`src/planning/checks.py`](../src/planning/checks.py) | `check_activities`, `PlanningCheck`, `PlanningCheck.total` |
| [`src/planning/models.py`](../src/planning/models.py) | `Assignment` |
| [`src/static/calendar.js`](../src/static/calendar.js) | `selectedDates`, `displayMonth`, `refresh`, `showSelection` |
| [`src/static/planning.js`](../src/static/planning.js) | `showScope`, `pendingScope` |
| [`src/volunteers/forms.py`](../src/volunteers/forms.py) | `PeriodForm` |
| [`src/volunteers/models.py`](../src/volunteers/models.py) | `Volunteer.current` |
| [`src/volunteers/views.py`](../src/volunteers/views.py) | `select_period`, `work`, `planning`, `planning_page` |

**Templates** · [`src/templates/activities/controls.html`](../src/templates/activities/controls.html), [`src/templates/activities/counts.html`](../src/templates/activities/counts.html), [`src/templates/activities/interval.html`](../src/templates/activities/interval.html), [`src/templates/activities/list.html`](../src/templates/activities/list.html), [`src/templates/activities/tasks.html`](../src/templates/activities/tasks.html), [`src/templates/overview.html`](../src/templates/overview.html), [`src/templates/section_link.html`](../src/templates/section_link.html), [`src/templates/sections.html`](../src/templates/sections.html), [`src/templates/work.html`](../src/templates/work.html)

**Supporting files** · [`src/config/settings.py`](../src/config/settings.py)

### US-603 acceptance coverage

| Criterion | Coverage | Tests | Evidence |
| --- | --- | --- |
| **AC-01** See the full schedule | Covered | [T6](../tests/test_epic3.py#L378), [T7](../tests/test_epic3.py#L421), [T10](../tests/test_epic6.py#L47), [T21](../tests/test_operations.py#L91) | An unassigned reader sees multiple activity types, occupied tasks and unstaffed work together. |
| **AC-02** See changes after publication | Covered | [T18](../tests/test_report_review.py#L458) | Reopening full planning shows the replacement and one of three positions filled. The deleted activity disappears while the earlier PDF stays unchanged. |
| **AC-03** Keep Volunteer access read-only | Covered | [T1](../tests/test_assignments.py#L182), [T5](../tests/test_epic3.py#L310), [T15](../tests/test_planning_checks.py#L155), [T17](../tests/test_report_review.py#L53), [T20](../tests/test_volunteers.py#L260) | Volunteer access is read-only across activity, assignment, validation and reporting paths. |
| **AC-04** Apply cumulative permissions | Covered | [T7](../tests/test_epic3.py#L421), [T8](../tests/test_epic3.py#L449) | A Coordinator alone can manage the full schedule while an Administrator alone receives 403. |
| **AC-05** Protect contact information | Covered | [T13](../tests/test_planning_checks.py#L62), [T21](../tests/test_operations.py#L91) | The full Volunteer schedule shows names and excludes other people’s login addresses. |
| **AC-06** Open the full schedule for the selected month | Covered | [T2](../tests/test_epic2.py#L247), [T6](../tests/test_epic3.py#L378), [T9](../tests/test_epic3.py#L486), [T22](../tests/test_live_workflows.py#L224) | Checks current-month defaults, chronological local rows and initial position after both tab switches. |
| **AC-07** Navigate between months | Covered | [T3](../tests/test_epic2.py#L293), [T8](../tests/test_epic3.py#L449), [T9](../tests/test_epic3.py#L486), [T22](../tests/test_live_workflows.py#L224) | Browser navigation exercises both arrows, direct month input and Vandaag with position checks. |
| **AC-08** Find activities with vacancies | Covered | [T7](../tests/test_epic3.py#L421), [T11](../tests/test_epic6.py#L98), [T14](../tests/test_planning_checks.py#L93), [T22](../tests/test_live_workflows.py#L224) | The Volunteer tab starts with all types and the open-positions filter unchecked. |
| **AC-09** Inspect staffing by activity and task | Covered | [T4](../tests/test_epic3.py#L218), [T6](../tests/test_epic3.py#L378), [T13](../tests/test_planning_checks.py#L62), [T23](../tests/test_live_workflows.py#L189) | Expanded tasks, occurrence summaries and totals agree on ratios, shortage text and status colours. |
| **AC-10** Explain empty results | Covered | [T7](../tests/test_epic3.py#L421), [T14](../tests/test_planning_checks.py#L93), [T21](../tests/test_operations.py#L91) | Checks complete messages for an empty month and filters with no matches. |
| **AC-11** Enforce role permissions in the shared overview | Covered | [T1](../tests/test_assignments.py#L182), [T15](../tests/test_planning_checks.py#L155), [T16](../tests/test_planning_checks.py#L253), [T17](../tests/test_report_review.py#L53), [T24](../tests/test_publication.py#L206) | Volunteer HTML omits conflict data and generation is denied. Adding Coordinator enables checks and generation. |
| **AC-12** Keep full-schedule filters within Planning | Covered | [T11](../tests/test_epic6.py#L98), [T12](../tests/test_epic6.py#L121), [T22](../tests/test_live_workflows.py#L224) | Both filters survive navigation on either tab, an empty month and Vandaag without limiting personal work. |
| **AC-13** Reset filters on a new visit | Covered | [T11](../tests/test_epic6.py#L98), [T22](../tests/test_live_workflows.py#L224) | Both filters reset on leaving and re-entering planning and after sign-out and login. |
| **AC-14** Position the monthly list using visible activities | Covered | [T7](../tests/test_epic3.py#L421), [T9](../tests/test_epic3.py#L486), [T22](../tests/test_live_workflows.py#L224) | Checks filtered scrolling to today, earlier rows, empty months and return via Vandaag. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_assignments.py`](../tests/test_assignments.py) | **T1** `test_access_and_self_assignment` |
| [`tests/test_epic2.py`](../tests/test_epic2.py) | **T2** `test_ux203_profile_to_personal_planning`<br>**T3** `test_planning_tabs_share_month_picker_and_styles` |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | **T4** `test_us306_307_coverage`<br>**T5** `test_epic3_unauthorized_requests`<br>**T6** `test_us307_folded_summary_per_occurrence`<br>**T7** `test_ux307_scope_filters_and_totals`<br>**T8** `test_ux307_roles_and_full_coverage`<br>**T9** `test_ux307_initial_position` |
| [`tests/test_epic6.py`](../tests/test_epic6.py) | **T10** `test_one_disclosure_per_occurrence_and_one_day_across_overnight_tasks`<br>**T11** `test_full_filters_restored_without_hiding_personal_work`<br>**T12** `test_empty_shortcut_opens_month_while_tab_restores_range` |
| [`tests/test_planning_checks.py`](../tests/test_planning_checks.py) | **T13** `test_q504_badges_filter_and_summary`<br>**T14** `test_q503_filter_combinations_no_matches_and_empty_scope`<br>**T15** `test_operational_access_only`<br>**T16** `test_detail_permissions_and_failed_read` |
| [`tests/test_report_review.py`](../tests/test_report_review.py) | **T17** `test_coordinator_only_access_and_revocation`<br>**T18** `test_full_planning_after_publication` |
| [`tests/test_setup.py`](../tests/test_setup.py) | **T19** `test_belgian_formats` (Supports AC-06) |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | **T20** `test_assisted_planning` |
| [`tests/test_operations.py`](../tests/test_operations.py) | **T21** `test_visible_shortfalls` |
| [`tests/test_live_workflows.py`](../tests/test_live_workflows.py) | **T22** `test_navigation_and_scroll`<br>**T23** `test_expanded_colours` |
| [`tests/test_publication.py`](../tests/test_publication.py) | **T24** `test_direct_generation` |

[Back to index](#user-story-implementation-index)

## US-604

**[Consult my current assignments](specs/05%20User%20stories/Epic%206%20Publication%20Publish%20schedules%20and%20allow%20volunteers%20to%20consult%20them/US-604-consult-my-current-assignments.md)**

Group a volunteer’s tasks by occurrence and count each local working day once, including for overnight work.

| Source file | Functions, methods and classes |
| --- | --- |
| [`src/planning/overview.py`](../src/planning/overview.py) | `personal_schedule`, `month_key`, `adjacent`, `initial_position`, `review` |
| [`src/accounts/access.py`](../src/accounts/access.py) | `protected` |
| [`src/accounts/roles.py`](../src/accounts/roles.py) | `roles`, `permissions` |
| [`src/accounts/views.py`](../src/accounts/views.py) | `access_state` |
| [`src/activities/models.py`](../src/activities/models.py) | `MannedActivityTask.filled`, `MannedActivityTask.occupants`, `MannedActivityTask.unfilled`, `Activity`, `MannedActivityTask` |
| [`src/activities/services.py`](../src/activities/services.py) | `schedule` |
| [`src/planning/models.py`](../src/planning/models.py) | `Assignment` |
| [`src/planning/monthly.py`](../src/planning/monthly.py) | `assigned_days` |
| [`src/static/planning.js`](../src/static/planning.js) | `showScope`, `pendingScope` |
| [`src/volunteers/forms.py`](../src/volunteers/forms.py) | `PeriodForm` |
| [`src/volunteers/models.py`](../src/volunteers/models.py) | `Volunteer.current` |
| [`src/volunteers/views.py`](../src/volunteers/views.py) | `select_period`, `work`, `planning`, `planning_page` |

**Templates** · [`src/templates/activities/controls.html`](../src/templates/activities/controls.html), [`src/templates/activities/tasks.html`](../src/templates/activities/tasks.html), [`src/templates/overview.html`](../src/templates/overview.html), [`src/templates/planning/personal.html`](../src/templates/planning/personal.html), [`src/templates/section_link.html`](../src/templates/section_link.html), [`src/templates/sections.html`](../src/templates/sections.html), [`src/templates/work.html`](../src/templates/work.html)

**Supporting files** · [`src/config/settings.py`](../src/config/settings.py)

### US-604 acceptance coverage

| Criterion | Coverage | Tests | Evidence |
| --- | --- | --- |
| **AC-01** Identify my work | Covered | [T2](../tests/test_epic2.py#L247), [T8](../tests/test_epic6.py#L47) | Personal rows distinguish assigned tasks and intervals from team details. |
| **AC-02** Show all assignments | Covered | [T8](../tests/test_epic6.py#L47) | Both personal tasks and the overnight Belgian dates and times appear in the summary. |
| **AC-03** Reflect changes | Covered | [T9](../tests/test_epic6.py#L79), [T16](../tests/test_publication.py#L262) | A replacement and a new placement change the personal list while the earlier report retains the former placement. |
| **AC-04** Consult on behalf of a Volunteer | Covered | [T9](../tests/test_epic6.py#L79), [T14](../tests/test_volunteers.py#L51), [T15](../tests/test_volunteers.py#L260), [T18](../tests/test_live_workflows.py#L50) | Assisted planning keeps the Coordinator in the account menu and the target in the banner. |
| **AC-05** Keep roles distinct | Covered | [T3](../tests/test_epic2.py#L276), [T5](../tests/test_epic3.py#L421), [T15](../tests/test_volunteers.py#L260) | Coordinator access includes assisted schedules but excludes a personal assignment view without Volunteer membership. |
| **AC-06** Open the personal tab and retain the month | Covered | [T2](../tests/test_epic2.py#L247), [T6](../tests/test_epic3.py#L449), [T10](../tests/test_epic6.py#L98) | Checks the current month, personal default for Volunteer membership and round-trip selection. |
| **AC-07** Navigate personal assignments | Covered | [T2](../tests/test_epic2.py#L247), [T4](../tests/test_epic2.py#L293), [T7](../tests/test_epic3.py#L486), [T10](../tests/test_epic6.py#L98), [T19](../tests/test_live_workflows.py#L224) | Both arrows, month input and Vandaag move the personal view without exposing full-schedule filters. |
| **AC-08** Read the schedule without expanding activities | Covered | [T8](../tests/test_epic6.py#L47), [T20](../tests/test_live_workflows.py#L304) | Each personal row carries the activity, date, endpoints and task before team expansion. |
| **AC-09** Summarise distinct working days | Covered | [T8](../tests/test_epic6.py#L47), [T9](../tests/test_epic6.py#L79) | Checks distinct local days, absent, zero and positive maxima, the empty count and hidden validation warnings. |
| **AC-10** Recognise personal assignments in the full schedule | Covered | [T2](../tests/test_epic2.py#L247), [T6](../tests/test_epic3.py#L449), [T15](../tests/test_volunteers.py#L260), [T20](../tests/test_live_workflows.py#L304) | Collapsed summaries and all owner marks use the same highlight with a textual cue. |
| **AC-11** Show an empty month | Covered | [T8](../tests/test_epic6.py#L47), [T12](../tests/test_epic6.py#L121) | Checks the empty text and same-month shortcut even when a wider range is retained. |
| **AC-12** Identify the assisted Volunteer | Covered | [T9](../tests/test_epic6.py#L79), [T15](../tests/test_volunteers.py#L260) | Both tabs use the assisted identity, banner, stop control, summary and highlights without the owner suffix. |
| **AC-13** Keep the personal view read-only | Covered | [T2](../tests/test_epic2.py#L247), [T9](../tests/test_epic6.py#L79), [T17](../tests/test_publication.py#L206) | Personal schedules contain no participation or management actions, including for a dual-role reader. |
| **AC-14** Position the month using personal assignments | Covered | [T7](../tests/test_epic3.py#L486), [T10](../tests/test_epic6.py#L98), [T19](../tests/test_live_workflows.py#L224) | The personal list scrolls to the selected Volunteer’s work and allows earlier rows and return via Vandaag. |
| **AC-15** Open my schedule from my profile | Covered | [T2](../tests/test_epic2.py#L247) | Checks the month-specific profile link, current-month fallback and read-only personal endpoint. |
| **AC-16** Use the planning shortcuts during assistance | Covered | [T1](../tests/test_epic2.py#L231), [T9](../tests/test_epic6.py#L79), [T15](../tests/test_volunteers.py#L260), [T18](../tests/test_live_workflows.py#L50) | Both assistance shortcuts default to the current Belgian month and preserve the target and read-only access. |
| **AC-17** Show one shared detail section per occurrence | Covered | [T8](../tests/test_epic6.py#L47), [T20](../tests/test_live_workflows.py#L304) | Collapsing the shared disclosure hides team details and retains the personal rows. |
| **AC-18** Expand separate occurrences independently | Covered | [T8](../tests/test_epic6.py#L47), [T20](../tests/test_live_workflows.py#L304) | Two same-name occurrences have separate disclosure targets and independent expansion states. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic2.py`](../tests/test_epic2.py) | **T1** `test_assisted_period_navigation`<br>**T2** `test_ux203_profile_to_personal_planning`<br>**T3** `test_ux203_comparison_does_not_grant_personal_access`<br>**T4** `test_planning_tabs_share_month_picker_and_styles` |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | **T5** `test_ux307_scope_filters_and_totals`<br>**T6** `test_ux307_roles_and_full_coverage`<br>**T7** `test_ux307_initial_position` |
| [`tests/test_epic6.py`](../tests/test_epic6.py) | **T8** `test_one_disclosure_per_occurrence_and_one_day_across_overnight_tasks`<br>**T9** `test_assisted_month_uses_target_and_current_data`<br>**T10** `test_full_filters_restored_without_hiding_personal_work`<br>**T11** `test_month_failure_offers_retry_without_false_zero` (Supports AC-09)<br>**T12** `test_empty_shortcut_opens_month_while_tab_restores_range` |
| [`tests/test_setup.py`](../tests/test_setup.py) | **T13** `test_belgian_formats` (Supports AC-08) |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | **T14** `test_us110`<br>**T15** `test_assisted_planning` |
| [`tests/test_publication.py`](../tests/test_publication.py) | **T16** `test_publication_changes`<br>**T17** `test_direct_generation` |
| [`tests/test_live_workflows.py`](../tests/test_live_workflows.py) | **T18** `test_directory_and_assisted_shortcuts`<br>**T19** `test_navigation_and_scroll`<br>**T20** `test_independent_teams` |

[Back to index](#user-story-implementation-index)
