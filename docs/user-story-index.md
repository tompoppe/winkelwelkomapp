# User story implementation index

Use the story ID to jump to the implementation and tests. Each story links to its local specification. Paths are relative to the repository root.

## Acceptance coverage

**285 criteria across 35 stories** · 134 covered · 151 partially covered · 0 missing.

The audit compares each numbered criterion with assertions in the automated tests. It includes the three retained scenarios from retired US-109. The [decision log](questions.md) resolves differences in the copied specifications. Q-019 governs removed profiles and Q-021 governs same-day conflicts.

- **Covered** means the tests assert the required behavior, sometimes across several tests or with equivalent example values.
- **Partial** means at least one outcome or condition still needs a check. A rendered control alone does not demonstrate browser interaction.
- **Missing** means no test was found for the scenario. A gap describes missing evidence, not a confirmed application defect.

Each story’s coverage table links directly to the test definitions. T1, T2 and subsequent labels refer to the test list within that story. The list also includes supporting tests outside the numbered criteria. Parameterized cases count once per function.

| Story | User story | First place to look | Covered | Partial | Missing |
| --- | --- | --- | ---: | ---: | ---: |
| [US-101](#us-101) | Create my account | [`accounts.views.register`](../src/accounts/views.py) | 2 | 2 | 0 |
| [US-102](#us-102) | Approve or reject a registration | [`accounts.management_views.registrations`](../src/accounts/management_views.py) | 3 | 3 | 0 |
| [US-103](#us-103) | Delete or anonymise a user account | [`accounts.management_views.remove`](../src/accounts/management_views.py) | 1 | 7 | 0 |
| [US-104](#us-104) | Assign a role | [`accounts.management_views.manage`](../src/accounts/management_views.py) | 4 | 3 | 0 |
| [US-105](#us-105) | Remove a role | [`accounts.management_views.manage`](../src/accounts/management_views.py) | 5 | 3 | 0 |
| [US-106](#us-106) | View my Volunteer profile | [`volunteers.views.work`](../src/volunteers/views.py) | 5 | 1 | 0 |
| [US-107](#us-107) | Find users and view their profiles | [`volunteers.views.directory`](../src/volunteers/views.py) | 2 | 6 | 0 |
| [US-108](#us-108) | View my account details | [`accounts.views.account`](../src/accounts/views.py) | 0 | 3 | 0 |
| [US-109](#us-109) | Apply permissions across roles (retired) | [`accounts.roles.permissions`](../src/accounts/roles.py) | 1 | 2 | 0 |
| [US-110](#us-110) | Act on behalf of a Volunteer | [`volunteers.views.work`](../src/volunteers/views.py) | 2 | 5 | 0 |
| [US-111](#us-111) | Log in to the shared landing page | [`accounts.views.sign_in`](../src/accounts/views.py) | 2 | 7 | 0 |
| [US-112](#us-112) | Reset my forgotten password | [`accounts.views.recovery`](../src/accounts/views.py) | 1 | 7 | 0 |
| [US-201](#us-201) | Maintain task eligibility | [`volunteers.forms.TasksForm`](../src/volunteers/forms.py) | 4 | 3 | 0 |
| [US-202](#us-202) | Maintain monthly commitment | [`volunteers.forms.AvailabilityForm.clean_changes`](../src/volunteers/forms.py) | 7 | 2 | 0 |
| [US-203](#us-203) | View monthly assignment comparison | [`volunteers.views.load_month`](../src/volunteers/views.py) | 10 | 0 | 0 |
| [US-301](#us-301) | Create an activity | [`activities.views.create`](../src/activities/views.py) | 3 | 1 | 0 |
| [US-302](#us-302) | Maintain an activity | [`activities.views.detail`](../src/activities/views.py) | 2 | 2 | 0 |
| [US-303](#us-303) | Schedule activity dates | [`activities.services.create_batch`](../src/activities/services.py) | 3 | 2 | 0 |
| [US-304](#us-304) | Maintain scheduled dates | [`activities.views.move`](../src/activities/views.py) | 2 | 2 | 0 |
| [US-305](#us-305) | Define required tasks | [`activities.services.configuration`](../src/activities/services.py) | 2 | 2 | 0 |
| [US-306](#us-306) | Define staffing requirements | [`activities.services.change_staffing`](../src/activities/services.py) | 4 | 1 | 0 |
| [US-307](#us-307) | View activity overview | [`planning.overview.review`](../src/planning/overview.py) | 2 | 2 | 0 |
| [US-308](#us-308) | Delete an activity | [`activities.views.remove`](../src/activities/views.py) | 4 | 3 | 0 |
| [US-401](#us-401) | Register available dates | [`volunteers.forms.AvailabilityForm.clean`](../src/volunteers/forms.py) | 5 | 4 | 0 |
| [US-402](#us-402) | Withdraw available dates | [`volunteers.views.update`](../src/volunteers/views.py) | 6 | 1 | 0 |
| [US-403](#us-403) | Maintain availability for a Volunteer | [`volunteers.views.work`](../src/volunteers/views.py) | 3 | 7 | 0 |
| [US-501](#us-501) | Assign a Volunteer to a task | [`planning.views.assignment_page`](../src/planning/views.py) | 6 | 3 | 0 |
| [US-502](#us-502) | Remove or replace a Volunteer | [`planning.assignments.apply_change`](../src/planning/assignments.py) | 3 | 8 | 0 |
| [US-503](#us-503) | Check task coverage and identify shortages | [`planning.checks.check_activities`](../src/planning/checks.py) | 4 | 6 | 0 |
| [US-504](#us-504) | Check availability and monthly commitments | [`validation.planning.Workload.warnings`](../src/validation/planning.py) | 6 | 5 | 0 |
| [US-505](#us-505) | Review assignment conflicts | [`planning.checks.PlanningCheck.detail`](../src/planning/checks.py) | 8 | 3 | 0 |
| [US-601](#us-601) | Generate a planning report | [`reporting.views.report`](../src/reporting/views.py) | 7 | 11 | 0 |
| [US-602](#us-602) | Download a planning report | [`reporting.views.file_action`](../src/reporting/views.py) | 4 | 13 | 0 |
| [US-603](#us-603) | Consult the full current planning | [`planning.overview.review`](../src/planning/overview.py) | 3 | 11 | 0 |
| [US-604](#us-604) | Consult my current assignments | [`planning.overview.personal_schedule`](../src/planning/overview.py) | 8 | 10 | 0 |

## Missing criteria

Every criterion has at least one test. Each **Partial** row identifies the checks still needed.

## Shared code

- [URL routing](../src/config/urls.py) connects the views below. [Base layout](../src/templates/base.html), [shared browser behavior](../src/static/app.js) and [styles](../src/static/landing.css) apply across screens.
- Private routes use [`protected`](../src/accounts/access.py) and its nested `decorate` and `checked` functions. [`roles` and `permissions`](../src/accounts/roles.py) resolve the actor’s current grants. [`access_state`](../src/accounts/views.py) and [`checkAccess`](../src/static/app.js) detect changes on open pages.
- [`coordinator`](../src/activities/views.py) and its nested `decorate` and `checked` functions guard activity management, assignment changes and reports.
- [Shared pytest fixtures](../tests/conftest.py) provide `person`, `admin` and `task`. Test lists group collected test functions by file. Parameterized cases share one entry. A test can exercise several stories.

The [browser tests](../tests/test_browser.py) use Playwright and headless Chromium against Django’s isolated live server. See the [installation instructions](../README.md).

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

| Criterion | Coverage | Tests | Evidence and remaining checks |
| --- | --- | --- |
| **AC-01** Create my account | Covered | [T1](../tests/test_accounts.py#L40) | Checks the submitted identity, pending queue, unique account count and empty roles. |
| **AC-02** Invalid or duplicate details | Partial | [T1](../tests/test_accounts.py#L40), [T4](../tests/test_setup.py#L40) | Duplicate names, duplicate emails and invalid addresses are tested. Submit the registration form with the email omitted. |
| **AC-03** Login before role assignment | Partial | [T1](../tests/test_accounts.py#L40) | The response contains the first sentence. Check the full notice and denial of a subsequent protected request. |
| **AC-04** Register a volunteer who never uses the application | Covered | [T5](../tests/test_accounts.py#L228) | Checks duplicate and invalid details, one pending account with no roles and the original Coordinator session. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_accounts.py`](../tests/test_accounts.py) | **T1** `test_us101_102_registration`<br>**T2** `test_us103_reconfirm_and_reserve`<br>**T3** `test_us103_self_removal`<br>**T5** `test_coordinator_registers_volunteer` |
| [`tests/test_setup.py`](../tests/test_setup.py) | **T4** `test_local_accounts` |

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

| Criterion | Coverage | Tests | Evidence and remaining checks |
| --- | --- | --- |
| **AC-01** Reject a pending registration | Partial | [T1](../tests/test_accounts.py#L40) | Checks rejection and queue removal. Verify no reason is retained or sent, no subsequent access and no changes to another application. |
| **AC-02** Unauthorised decision | Partial | [T3](../tests/test_accounts.py#L126) | The non-admin POST is denied. Submit both decisions for a pending target and assert its status is unchanged. |
| **AC-03** Approve a pending registration | Covered | [T1](../tests/test_accounts.py#L40) | Approval changes the status and removes the queue entry. |
| **AC-04** Approval is final | Covered | [T1](../tests/test_accounts.py#L40) | A stale rejection after approval leaves the approved status intact. |
| **AC-05** Reapply after rejection | Covered | [T5](../tests/test_accounts.py#L247) | Only the new application appears in the pending queue. The earlier account remains rejected. |
| **AC-06** Reuse a name or email after rejection | Partial | [T1](../tests/test_accounts.py#L40), [T2](../tests/test_accounts.py#L84) | Rejected duplicates and reuse after a different deletion are tested separately. Delete the rejected account and retry each identifier. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_accounts.py`](../tests/test_accounts.py) | **T1** `test_us101_102_registration`<br>**T2** `test_us103_self_removal`<br>**T3** `test_us109_111_combined`<br>**T5** `test_reapply_after_rejection` |
| [`tests/test_domain.py`](../tests/test_domain.py) | **T4** `test_q004_pending` |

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

| Criterion | Coverage | Tests | Evidence and remaining checks |
| --- | --- | --- |
| **AC-01** Delete an account without assignments | Partial | [T2](../tests/test_accounts.py#L84) | Self-deletion releases identifiers and ends access. Check the full cascade for a populated account and unchanged permissions for others. |
| **AC-02** Deny unauthorised removal | Partial | [T3](../tests/test_accounts.py#L126) | Denial is asserted. Try both confirmed actions and verify all target records and links survive. |
| **AC-03** Protect the last Administrator | Partial | [T2](../tests/test_accounts.py#L84) | Covers the unassigned last administrator. Repeat with assignments and assert data and access survive. |
| **AC-04** Anonymise an account with assignments | Partial | [T1](../tests/test_accounts.py#L64) | Checks replacement values, disabled credentials and retained assignment. Check dummy uniqueness, email validity, assignment periods and other users’ access. |
| **AC-05** Preserve planning links without displaying the original identity | Partial | [T1](../tests/test_accounts.py#L64), [T8](../tests/test_volunteers.py#L178), [T6](../tests/test_report_review.py#L225), [T7](../tests/test_report_review.py#L331) | Checks retained links, hidden profiles and masked prior names. Verify past and future planning, new reports, email privacy and previously downloaded bytes. |
| **AC-06** Remove one’s own account | Partial | [T2](../tests/test_accounts.py#L84) | Self-deletion ends the session. Exercise self-anonymisation with assignments and a second administrator. |
| **AC-07** Confirm the specific action | Partial | [T1](../tests/test_accounts.py#L64) | Covers a stale action changing to anonymisation. Check the displayed identity, consequences and cancellation without writes. |
| **AC-08** Reuse the original name or login email | Covered | [T1](../tests/test_accounts.py#L64), [T2](../tests/test_accounts.py#L84), [T8](../tests/test_volunteers.py#L178) | Deletion releases both identifiers. Anonymisation reserves each value and hides the profile. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_accounts.py`](../tests/test_accounts.py) | **T1** `test_us103_reconfirm_and_reserve`<br>**T2** `test_us103_self_removal`<br>**T3** `test_us109_111_combined` |
| [`tests/test_domain.py`](../tests/test_domain.py) | **T4** `test_us104_105_profile_restoration_and_assignment_protection` |
| [`tests/test_epic4.py`](../tests/test_epic4.py) | **T5** `test_us403_anonymisation_clears_target` |
| [`tests/test_report_review.py`](../tests/test_report_review.py) | **T6** `test_anonymised_identity_is_masked_in_former_review`<br>**T7** `test_access_ends_on_role_loss_logout_or_anonymisation` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | **T8** `test_us107_anonymised_profiles` |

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

| Criterion | Coverage | Tests | Evidence and remaining checks |
| --- | --- | --- |
| **AC-01** Assign a role | Partial | [T2](../tests/test_accounts.py#L96), [T3](../tests/test_accounts.py#L126) | Checks combined grants after a service-level grant. Exercise the administrator’s add-Coordinator flow and verify shared identity and private email. |
| **AC-02** Independent roles | Covered | [T10](../tests/test_accounts.py#L273) | The Coordinator gains account management and keeps coordination rights. Both personal profile routes still deny access. |
| **AC-03** Assign the first role | Partial | [T2](../tests/test_accounts.py#L96), [T1](../tests/test_accounts.py#L26) | Covers an initial Volunteer grant and administrator bootstrap. Check all three first-role choices via administration, including restoration from zero roles and the resulting tabs. |
| **AC-04** Add a role to my own account | Covered | [T11](../tests/test_accounts.py#L287) | The only Administrator adds Volunteer or Coordinator on the same account and retains all original permissions and the active session. |
| **AC-05** Create a Volunteer profile without additional input | Covered | [T2](../tests/test_accounts.py#L96), [T6](../tests/test_domain.py#L29) | The grant needs no profile fields and creates an empty profile linked to the existing account. |
| **AC-06** Apply the initial planning rules | Covered | [T6](../tests/test_domain.py#L29), [T5](../tests/test_assignments.py#L178), [T4](../tests/test_assignments.py#L58), [T8](../tests/test_epic5.py#L117) | Checks initial ineligibility, later eligibility and the absence of a warning for an unset maximum. |
| **AC-07** Exclude anonymised accounts from role assignment | Partial | [T9](../tests/test_volunteers.py#L178) | The directory excludes both names. Check the administration list and reject a stale grant without modifying the account. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_accounts.py`](../tests/test_accounts.py) | **T1** `test_bootstrap`<br>**T2** `test_us104_105_111`<br>**T3** `test_us109_111_combined`<br>**T10** `test_administrator_and_coordinator_are_independent`<br>**T11** `test_sole_administrator_adds_own_role` |
| [`tests/test_assignments.py`](../tests/test_assignments.py) | **T4** `test_assign_with_projected_warnings`<br>**T5** `test_access_and_self_assignment` |
| [`tests/test_domain.py`](../tests/test_domain.py) | **T6** `test_us104_105_profile_restoration_and_assignment_protection`<br>**T7** `test_q004_pending` |
| [`tests/test_epic5.py`](../tests/test_epic5.py) | **T8** `test_scope_uses_entire_month_and_counts_people_independently` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | **T9** `test_us107_anonymised_profiles` |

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

| Criterion | Coverage | Tests | Evidence and remaining checks |
| --- | --- | --- |
| **AC-01** Remove one role and keep the others | Covered | [T2](../tests/test_accounts.py#L205) | Self-demotion keeps Volunteer access and denies administration. |
| **AC-02** Remove the account’s last role | Partial | [T4](../tests/test_domain.py#L29), [T1](../tests/test_accounts.py#L96) | Regrant and revoked access are checked. Attempt a fresh login during the zero-role interval and assert the full notice. |
| **AC-03** Retain and restore the role profile | Covered | [T4](../tests/test_domain.py#L29), [T6](../tests/test_epic2.py#L150) | Checks loss of access, restored identity, tasks, dates and maximum. |
| **AC-04** Keep scheduled duties | Partial | [T4](../tests/test_domain.py#L29) | Checks a retained assignment after service-level revocation and restoration. Verify past, current and future links immediately after confirmed last-role removal. |
| **AC-05** Protect the last Administrator | Covered | [T5](../tests/test_domain.py#L54), [T2](../tests/test_accounts.py#L205) | The write guard rejects losing the final administrator and preserves combined permissions. |
| **AC-06** Remove a role from one’s own account | Partial | [T2](../tests/test_accounts.py#L205) | Confirms giving up administration. Also remove a different role from oneself and verify continued administration. |
| **AC-07** Cancel removal | Covered | [T15](../tests/test_accounts.py#L302) | Following Cancel for self and another account preserves grants, permissions, profile identity, eligibility, dates, monthly limit and assignment. |
| **AC-08** Keep retained profiles visible after role removal | Covered | [T11](../tests/test_volunteers.py#L120), [T12](../tests/test_volunteers.py#L178), [T13](../tests/test_volunteers.py#L277), [T14](../tests/test_volunteers.py#L295) | Q-019 supersedes retained-profile readability. Roleless names remain searchable, revoked links fail and anonymised accounts disappear. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_accounts.py`](../tests/test_accounts.py) | **T1** `test_us104_105_111`<br>**T2** `test_us105_self_demotion`<br>**T15** `test_cancel_role_removal` |
| [`tests/test_assignments.py`](../tests/test_assignments.py) | **T3** `test_stale_interval_role_loss_and_unavailable_list` |
| [`tests/test_domain.py`](../tests/test_domain.py) | **T4** `test_us104_105_profile_restoration_and_assignment_protection`<br>**T5** `test_us105_last_administrator` |
| [`tests/test_epic2.py`](../tests/test_epic2.py) | **T6** `test_us203_retained_profile`<br>**T7** `test_assistance_access_ends_on_role_loss` |
| [`tests/test_report_review.py`](../tests/test_report_review.py) | **T8** `test_coordinator_only_access_and_revocation`<br>**T9** `test_access_ends_on_role_loss_logout_or_anonymisation` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | **T10** `test_us106_107_108`<br>**T11** `test_us107_search_all_accounts`<br>**T12** `test_us107_anonymised_profiles`<br>**T13** `test_directory_does_not_present_removed_volunteer_role_as_current`<br>**T14** `test_removed_staff_profile_links` |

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

| Criterion | Coverage | Tests | Evidence and remaining checks |
| --- | --- | --- |
| **AC-01** View my Volunteer profile | Partial | [T7](../tests/test_volunteers.py#L15), [T5](../tests/test_profile_panel.py#L26), [T2](../tests/test_accounts.py#L126) | Profile fields and dual-role navigation are tested separately. Assert the dual-role owner’s name, eligible tasks and maximum together. |
| **AC-02** Coordinator without a Volunteer role | Covered | [T7](../tests/test_volunteers.py#L15), [T1](../tests/test_accounts.py#L96) | Personal access is denied without an active Volunteer role, including after revocation. |
| **AC-03** No eligible tasks | Covered | [T7](../tests/test_volunteers.py#L15), [T3](../tests/test_epic2.py#L27) | Checks the empty eligibility message. |
| **AC-04** No monthly maximum set | Covered | [T7](../tests/test_volunteers.py#L15), [T4](../tests/test_epic2.py#L119) | Checks the unset maximum message. |
| **AC-05** Monthly maximum set to zero | Covered | [T7](../tests/test_volunteers.py#L15) | Checks the explicit zero display. |
| **AC-06** Profile unavailable | Covered | [T8](../tests/test_volunteers.py#L353) | A failed profile lookup hides tasks and limits on both tabs. Checks the notice, retry link and restored data after retry. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_accounts.py`](../tests/test_accounts.py) | **T1** `test_us104_105_111`<br>**T2** `test_us109_111_combined` |
| [`tests/test_epic2.py`](../tests/test_epic2.py) | **T3** `test_us201_configuration_changes`<br>**T4** `test_us203_live_comparison` |
| [`tests/test_profile_panel.py`](../tests/test_profile_panel.py) | **T5** `test_tasks_tab`<br>**T6** `test_combined_months` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | **T7** `test_us106_107_108`<br>**T8** `test_owner_profile_unavailable` |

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

| Criterion | Coverage | Tests | Evidence and remaining checks |
| --- | --- | --- |
| **AC-01** View any existing profile | Covered | [T4](../tests/test_volunteers.py#L15), [T7](../tests/test_volunteers.py#L157), [T11](../tests/test_volunteers.py#L308) | Covers current profiles across viewer roles, read-only task and limit data, and email privacy under Q-019. |
| **AC-02** Exclude anonymised former users | Partial | [T8](../tests/test_volunteers.py#L178) | Checks searches and saved links. Verify a previously open profile clears its details after anonymisation. |
| **AC-03** Find other users by name | Covered | [T6](../tests/test_volunteers.py#L120), [T9](../tests/test_volunteers.py#L277), [T10](../tests/test_volunteers.py#L295) | Checks ordering, partial names, self-exclusion, one row per account and current links under Q-019. |
| **AC-04** Clear a filter with no matches | Partial | [T6](../tests/test_volunteers.py#L120) | Empty and unfiltered results are checked separately. Clear the live no-match filter and verify the restored list. |
| **AC-05** Return to the directory | Partial | [T4](../tests/test_volunteers.py#L15), [T7](../tests/test_volunteers.py#L157) | The return query and autofocus target are asserted. Verify actual keyboard focus after navigating back in a browser. |
| **AC-06** Distinguish an empty list from unavailable information | Partial | [T1](../tests/test_epic2.py#L27), [T5](../tests/test_volunteers.py#L98) | Checks empty tasks and a failed task read with the limit still visible. Fail the limit query on the directory profile and verify the other values remain available. |
| **AC-07** Show the monthly maximum | Partial | [T4](../tests/test_volunteers.py#L15), [T5](../tests/test_volunteers.py#L98), [T11](../tests/test_volunteers.py#L308) | Checks zero and positive values. Assert the unset text on another person’s profile. |
| **AC-08** Handle an unavailable profile | Partial | [T8](../tests/test_volunteers.py#L178) | Covers missing anonymised profiles. Simulate failure loading an existing profile and check retry and clearing of all prior details. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic2.py`](../tests/test_epic2.py) | **T1** `test_us201_configuration_changes`<br>**T2** `test_us203_retained_profile`<br>**T3** `test_ux203_comparison_does_not_grant_personal_access` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | **T4** `test_us106_107_108`<br>**T5** `test_us107_independent_fields`<br>**T6** `test_us107_search_all_accounts`<br>**T7** `test_us107_profile_links`<br>**T8** `test_us107_anonymised_profiles`<br>**T9** `test_directory_does_not_present_removed_volunteer_role_as_current`<br>**T10** `test_removed_staff_profile_links`<br>**T11** `test_readonly_volunteer_tabs` |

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

| Criterion | Coverage | Tests | Evidence and remaining checks |
| --- | --- | --- |
| **AC-01** View my account details | Partial | [T2](../tests/test_volunteers.py#L15), [T3](../tests/test_volunteers.py#L49) | Checks the owner’s email. Open the header action and assert name, all roles and read-only presentation for a multi-role owner. |
| **AC-02** Restrict account details to the signed-in user | Partial | [T3](../tests/test_volunteers.py#L49), [T1](../tests/test_accounts.py#L96) | Checks email isolation during assistance and management. Verify all account fields during management and with each permitted role combination. |
| **AC-03** Keep the login email read-only in the first release | Partial | [T2](../tests/test_volunteers.py#L15), [T3](../tests/test_volunteers.py#L49) | The email is displayed. Assert the absence of edit controls and rejection of an attempted update. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_accounts.py`](../tests/test_accounts.py) | **T1** `test_us104_105_111` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | **T2** `test_us106_107_108`<br>**T3** `test_us110` |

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

| Criterion | Coverage | Tests | Evidence and remaining checks |
| --- | --- | --- |
| **AC-01** Apply permissions across roles | Partial | [T2](../tests/test_assignments.py#L178), [T3](../tests/test_volunteers.py#L84) | A dual-role coordinator can change assignments. Exercise a personal availability save and assignment in the same dual-role session. |
| **AC-02** No role grants access | Covered | [T1](../tests/test_accounts.py#L126) | Self-elevation returns 403 and leaves both existing roles intact. |
| **AC-03** Combined access on one landing page | Partial | [T1](../tests/test_accounts.py#L126) | The combined page shows personal links and hides administration. Verify the assignment route is available from that page after login. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_accounts.py`](../tests/test_accounts.py) | **T1** `test_us109_111_combined` |
| [`tests/test_assignments.py`](../tests/test_assignments.py) | **T2** `test_access_and_self_assignment` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | **T3** `test_personal_isolation` |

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

| Criterion | Coverage | Tests | Evidence and remaining checks |
| --- | --- | --- |
| **AC-01** Act on behalf of a Volunteer | Partial | [T12](../tests/test_volunteers.py#L49), [T10](../tests/test_profile_panel.py#L101) | Checks target and actor isolation with a multi-role actor. Repeat with a Coordinator-only actor and a volunteer who never signs in. |
| **AC-02** Limits of delegated access | Partial | [T12](../tests/test_volunteers.py#L49), [T1](../tests/test_accounts.py#L126) | Tests privacy and denied self-elevation separately. Try changing the assisted person’s roles without administrator rights and check their grants. |
| **AC-03** Identify the Volunteer throughout the session | Partial | [T12](../tests/test_volunteers.py#L49), [T16](../tests/test_volunteers.py#L254) | Both names and the banner are present across sections. Verify the account menu and banner separately after selecting a search result. |
| **AC-04** Confirm a save without notifying the Volunteer | Partial | [T12](../tests/test_volunteers.py#L49), [T15](../tests/test_volunteers.py#L214), [T10](../tests/test_profile_panel.py#L101) | Changes and no mail are checked. Verify named confirmations and isolation for task and limit saves as well as dates. |
| **AC-05** Keep current values only | Partial | [T12](../tests/test_volunteers.py#L49) | Tests replacement of current values and preserved assignments. Check that assisted reads and edits leave no separate history. |
| **AC-06** Switch Volunteers or stop assisting | Covered | [T19](../tests/test_browser.py#L60), [T20](../tests/test_browser.py#L77), [T21](../tests/test_browser.py#L110) | Checks both names and saved limits, isolated drafts, the unchanged signed-in user and directory return with assistance cleared. |
| **AC-07** Restrict assistance to current Volunteers | Covered | [T3](../tests/test_epic2.py#L205), [T14](../tests/test_volunteers.py#L178), [T15](../tests/test_volunteers.py#L214), [T17](../tests/test_volunteers.py#L277), [T7](../tests/test_epic4.py#L168) | Stale saves are refused after role loss or anonymisation. Q-019 also blocks reading a revoked profile. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_accounts.py`](../tests/test_accounts.py) | **T1** `test_us109_111_combined` |
| [`tests/test_assignments.py`](../tests/test_assignments.py) | **T2** `test_access_and_self_assignment` |
| [`tests/test_epic2.py`](../tests/test_epic2.py) | **T3** `test_assistance_access_ends_on_role_loss`<br>**T4** `test_assisted_period_navigation`<br>**T5** `test_ux203_comparison_does_not_grant_personal_access` |
| [`tests/test_epic4.py`](../tests/test_epic4.py) | **T6** `test_us403_failure_retry_and_access`<br>**T7** `test_us403_anonymisation_clears_target` |
| [`tests/test_epic6.py`](../tests/test_epic6.py) | **T8** `test_assisted_month_uses_target_and_current_data` |
| [`tests/test_planning_checks.py`](../tests/test_planning_checks.py) | **T9** `test_operational_access_only` |
| [`tests/test_profile_panel.py`](../tests/test_profile_panel.py) | **T10** `test_assisted_combined_draft` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | **T11** `test_us106_107_108`<br>**T12** `test_us110`<br>**T13** `test_personal_isolation`<br>**T14** `test_us107_anonymised_profiles`<br>**T15** `test_assisted_calendar`<br>**T16** `test_assisted_planning`<br>**T17** `test_directory_does_not_present_removed_volunteer_role_as_current`<br>**T18** `test_readonly_volunteer_tabs` |
| [`tests/test_browser.py`](../tests/test_browser.py) | **T19** `test_switch_volunteer_and_stop`<br>**T20** `test_switch_discards_only_after_confirmation`<br>**T21** `test_stop_without_saving` |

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

| Criterion | Coverage | Tests | Evidence and remaining checks |
| --- | --- | --- |
| **AC-01** One assigned role | Partial | [T1](../tests/test_accounts.py#L26), [T4](../tests/test_accounts.py#L96), [T15](../tests/test_volunteers.py#L15) | Checks selected redirects and access restrictions. Verify login, common destination and complete menu for each single role, especially Coordinator. |
| **AC-02** Multiple assigned roles | Partial | [T5](../tests/test_accounts.py#L126), [T4](../tests/test_accounts.py#L96) | Combined grants are sampled. Verify all permitted tabs and restrictions after credential login for the other combinations. |
| **AC-03** No assigned role | Partial | [T2](../tests/test_accounts.py#L40), [T4](../tests/test_accounts.py#L96) | Check the full message and closed landing page after registration and after final-role removal. |
| **AC-04** Invalid credentials | Covered | [T6](../tests/test_accounts.py#L145) | Incorrect and unknown credentials return the same error on the login form without echoing the password. |
| **AC-05** Navigate by task | Partial | [T5](../tests/test_accounts.py#L126), [T16](../tests/test_volunteers.py#L120) | Tests selected links and counts. Check complete navigation order, deduplication, omitted tabs and account-menu placement. |
| **AC-06** Apply permission changes immediately | Partial | [T4](../tests/test_accounts.py#L96), [T8](../tests/test_accounts.py#L205) | Repeated requests enforce changed grants. Verify automatic refresh of already-open pages on both gain and loss. |
| **AC-07** Recheck every action | Partial | [T10](../tests/test_assignments.py#L226), [T11](../tests/test_profile_panel.py#L101), [T5](../tests/test_accounts.py#L126) | Checks stale write denial, no new assignment and direct denial text separately. Assert the notice after a stale submission by a user who remains signed in. |
| **AC-08** Sign out after removal of the last role | Partial | [T4](../tests/test_accounts.py#L96) | An old session stays invalid after regrant. Check every open session, automatic page clearing and fresh login before restoration. |
| **AC-09** Give every signed-in user directory access | Covered | [T16](../tests/test_volunteers.py#L120), [T17](../tests/test_volunteers.py#L157), [T18](../tests/test_volunteers.py#L178), [T19](../tests/test_volunteers.py#L308) | Covers directory access across roles, profile privacy and hidden anonymised identities under Q-019. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_accounts.py`](../tests/test_accounts.py) | **T1** `test_bootstrap`<br>**T2** `test_us101_102_registration`<br>**T3** `test_us103_self_removal`<br>**T4** `test_us104_105_111`<br>**T5** `test_us109_111_combined`<br>**T6** `test_us111_invalid`<br>**T7** `test_us112`<br>**T8** `test_us105_self_demotion`<br>**T9** `test_us111_missing_fields` |
| [`tests/test_assignments.py`](../tests/test_assignments.py) | **T10** `test_stale_interval_role_loss_and_unavailable_list` |
| [`tests/test_profile_panel.py`](../tests/test_profile_panel.py) | **T11** `test_assisted_combined_draft` |
| [`tests/test_report_review.py`](../tests/test_report_review.py) | **T12** `test_access_ends_on_role_loss_logout_or_anonymisation` |
| [`tests/test_setup.py`](../tests/test_setup.py) | **T13** `test_landing`<br>**T14** `test_local_accounts` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | **T15** `test_us106_107_108`<br>**T16** `test_us107_search_all_accounts`<br>**T17** `test_us107_profile_links`<br>**T18** `test_us107_anonymised_profiles`<br>**T19** `test_readonly_volunteer_tabs` |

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

| Criterion | Coverage | Tests | Evidence and remaining checks |
| --- | --- | --- |
| **AC-01** Request a reset | Partial | [T1](../tests/test_accounts.py#L152), [T2](../tests/test_accounts.py#L175) | Valid requests omit the password. Follow the recovery link and submit missing and malformed email values. |
| **AC-02** Receive the email | Partial | [T1](../tests/test_accounts.py#L152), [T2](../tests/test_accounts.py#L175) | Tests expiry, reuse and existing access. Verify recipient, unsolicited-request instructions and unchanged password before saving. |
| **AC-03** Choose a new password | Partial | [T1](../tests/test_accounts.py#L152) | Valid exchange, weak-password errors and retry are asserted. Verify actionable correction text through the emailed link. |
| **AC-04** Save and sign in | Partial | [T1](../tests/test_accounts.py#L152) | Checks password replacement, reuse rejection and session loss. Verify the entire confirmation and application login with current role restrictions. |
| **AC-05** Protect account privacy | Partial | [T2](../tests/test_accounts.py#L175), [T3](../tests/test_accounts.py#L192) | Checks mail count and a common response. Match the complete notice for known and unknown addresses. |
| **AC-06** Recover from an unusable link | Partial | [T1](../tests/test_accounts.py#L152), [T2](../tests/test_accounts.py#L175) | Expiry and reuse return the expired screen. Test a malformed token, the message and retry link, and preservation of existing sessions and credentials. |
| **AC-07** Link expires while the reset form is open | Partial | [T2](../tests/test_accounts.py#L175) | Expiry after opening blocks save and preserves the password. Verify unchanged sessions and the full AC-06 recovery presentation. |
| **AC-08** Require a fresh login on every device | Covered | [T1](../tests/test_accounts.py#L152) | Both sessions of the affected account lose protected access while a different account remains signed in. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_accounts.py`](../tests/test_accounts.py) | **T1** `test_us112`<br>**T2** `test_us112_expiry_and_q004`<br>**T3** `test_q003_delivery_failure` |
| [`tests/test_mail.py`](../tests/test_mail.py) | **T4** `test_preview_stays_local_with_gmail_configured`<br>**T5** `test_gmail_self_send`<br>**T6** `test_gmail_rejection`<br>**T7** `test_gmail_diagnostics`<br>**T8** `test_dns_failure`<br>**T9** `test_local_error_is_separate`<br>**T10** `test_quit_failure_after_acceptance`<br>**T11** `test_implicit_tls`<br>**T12** `test_no_credentials_without_tls`<br>**T13** `test_external_recipient`<br>**T14** `test_invalid_recipient_rejected_before_connection`<br>**T15** `test_recipient_requires_explicit_send` |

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

| Criterion | Coverage | Tests | Evidence and remaining checks |
| --- | --- | --- |
| **AC-01** Maintain my eligible task types | Covered | [T5](../tests/test_epic2.py#L27), [T8](../tests/test_profile_panel.py#L26), [T12](../tests/test_volunteers.py#L308) | Tests exact task identity, duplicate submissions, retained links and selected values on both views. |
| **AC-02** Allow an empty current eligibility selection | Covered | [T5](../tests/test_epic2.py#L27), [T9](../tests/test_volunteers.py#L15), [T4](../tests/test_domain.py#L29) | Clearing current choices preserves unresolved links. Empty choices display correctly and eligibility still gates assignment. |
| **AC-03** Maintain eligibility on behalf of a Volunteer | Partial | [T10](../tests/test_volunteers.py#L49) | Checks the target’s task change and actor identity. Verify the named task receipt and an unaffected second profile. |
| **AC-04** Enforce editing permissions | Partial | [T5](../tests/test_epic2.py#L27), [T10](../tests/test_volunteers.py#L49), [T12](../tests/test_volunteers.py#L308) | Read-only and revoked assisted writes are refused. Check a direct personal task POST without Volunteer membership and compare stored links. |
| **AC-05** Preserve existing assignments | Covered | [T10](../tests/test_volunteers.py#L49), [T2](../tests/test_assignments.py#L113), [T4](../tests/test_domain.py#L29) | Existing work survives removal and new or changed placements require eligibility. |
| **AC-06** Respect changes to task configuration | Covered | [T5](../tests/test_epic2.py#L27), [T1](../tests/test_assignments.py#L87) | Tests missing, renamed and retired definitions, unchanged retained IDs and eligibility by identity. |
| **AC-07** Reject unauthorised or invalid saves | Partial | [T5](../tests/test_epic2.py#L27), [T10](../tests/test_volunteers.py#L49), [T11](../tests/test_volunteers.py#L178) | Invalid choices and revoked access preserve links. Check the user-facing errors for both lost authority and unavailable targets. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_assignments.py`](../tests/test_assignments.py) | **T1** `test_retained_identity_and_empty_states`<br>**T2** `test_replace_atomic_and_preserve_original` |
| [`tests/test_domain.py`](../tests/test_domain.py) | **T3** `test_default_provisioning`<br>**T4** `test_us104_105_profile_restoration_and_assignment_protection` |
| [`tests/test_epic2.py`](../tests/test_epic2.py) | **T5** `test_us201_configuration_changes`<br>**T6** `test_failed_writes`<br>**T7** `test_us201_atomic_replacement` |
| [`tests/test_profile_panel.py`](../tests/test_profile_panel.py) | **T8** `test_tasks_tab` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | **T9** `test_us106_107_108`<br>**T10** `test_us110`<br>**T11** `test_us107_anonymised_profiles`<br>**T12** `test_readonly_volunteer_tabs` |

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

| Criterion | Coverage | Tests | Evidence and remaining checks |
| --- | --- | --- |
| **AC-01** Set a monthly maximum | Covered | [T1](../tests/test_epic2.py#L64), [T3](../tests/test_epic2.py#L119) | January saves four and reloads the value in the editor and comparison. |
| **AC-02** Modify an existing monthly maximum | Covered | [T1](../tests/test_epic2.py#L64) | Updating January to three leaves February at two. |
| **AC-03** Distinguish zero from no maximum | Covered | [T1](../tests/test_epic2.py#L64), [T8](../tests/test_profile_panel.py#L58) | Zero persists and displays as a real maximum. |
| **AC-04** Remove a monthly maximum | Covered | [T1](../tests/test_epic2.py#L64), [T8](../tests/test_profile_panel.py#L58) | Removing zero deletes the entry and displays the unset state. |
| **AC-05** Maintain a monthly commitment on behalf of a Volunteer | Covered | [T1](../tests/test_epic2.py#L64), [T12](../tests/test_volunteers.py#L49), [T11](../tests/test_profile_panel.py#L101) | Checks target isolation, month, named removal confirmation and authenticated actor. |
| **AC-06** Validate input | Covered | [T2](../tests/test_epic2.py#L93), [T9](../tests/test_profile_panel.py#L80) | Invalid numbers and months produce errors without changing saved values. |
| **AC-07** Preserve assignments and revalidate the monthly limit | Partial | [T3](../tests/test_epic2.py#L119), [T7](../tests/test_planning_checks.py#L127) | Tests reduction without losing work and a separate recheck. Verify the planning warning after reducing three days to two and its removal after raising or deleting the limit. |
| **AC-08** Enforce editing permissions | Covered | [T1](../tests/test_epic2.py#L64), [T5](../tests/test_epic2.py#L205), [T11](../tests/test_profile_panel.py#L101), [T13](../tests/test_volunteers.py#L308) | Tests administrator denial, stale authority, read-only writes and retained data. |
| **AC-09** Keep current values | Partial | [T1](../tests/test_epic2.py#L64), [T8](../tests/test_profile_panel.py#L58) | The latest value and single current row are tested. Check that no separate history is written. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic2.py`](../tests/test_epic2.py) | **T1** `test_us202_period_and_removal`<br>**T2** `test_us202_invalid_input`<br>**T3** `test_us203_live_comparison`<br>**T4** `test_failed_writes`<br>**T5** `test_assistance_access_ends_on_role_loss`<br>**T6** `test_assisted_period_navigation` |
| [`tests/test_planning_checks.py`](../tests/test_planning_checks.py) | **T7** `test_recheck_changes_and_failure` |
| [`tests/test_profile_panel.py`](../tests/test_profile_panel.py) | **T8** `test_combined_months`<br>**T9** `test_bad_limit_rejects_all_edits`<br>**T10** `test_stale_month_and_failed_write`<br>**T11** `test_assisted_combined_draft` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | **T12** `test_us110`<br>**T13** `test_readonly_volunteer_tabs` |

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

| Criterion | Coverage | Tests | Evidence and remaining checks |
| --- | --- | --- |
| **AC-01** View the monthly comparison | Covered | [T2](../tests/test_epic2.py#L119) | Three distinct days against four leaves one day. |
| **AC-02** Monthly maximum met | Covered | [T2](../tests/test_epic2.py#L119) | Exact equality is tested at three days against three with the limit-met status. |
| **AC-03** Monthly maximum exceeded | Covered | [T2](../tests/test_epic2.py#L119) | Three against two produces a one-day excess and preserves all assignments. |
| **AC-04** No monthly maximum | Covered | [T2](../tests/test_epic2.py#L119) | A missing maximum leaves the actual count and no comparison. |
| **AC-05** Explicit zero maximum | Covered | [T1](../tests/test_epic2.py#L64), [T2](../tests/test_epic2.py#L119) | Zero is met with no assignments and exceeded by one after the schedule is reduced. |
| **AC-06** Count distinct Belgian-local activity start dates | Covered | [T2](../tests/test_epic2.py#L119), [T11](../tests/test_epic6.py#L46) | Checks same-day deduplication, Belgian midnight and overnight month boundaries. |
| **AC-07** Reflect current operational planning | Covered | [T2](../tests/test_epic2.py#L119), [T8](../tests/test_epic3.py#L184), [T9](../tests/test_epic3.py#L285) | Changes to limits, assignments and occurrences update live day counts. |
| **AC-08** No assignments | Covered | [T2](../tests/test_epic2.py#L119), [T3](../tests/test_epic2.py#L150), [T5](../tests/test_epic2.py#L228) | Checks empty months and remaining capacity with and without a maximum. |
| **AC-09** Restrict access and isolate selection | Covered | [T3](../tests/test_epic2.py#L150), [T7](../tests/test_epic2.py#L272), [T14](../tests/test_volunteers.py#L178), [T15](../tests/test_volunteers.py#L308) | Tests selection isolation, hidden email, administrator restrictions and anonymised profile denial. |
| **AC-10** Distinguish unavailable data from zero | Covered | [T4](../tests/test_epic2.py#L174) | Independent query failures show unavailable values and retry instead of a misleading balance. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic2.py`](../tests/test_epic2.py) | **T1** `test_us202_period_and_removal`<br>**T2** `test_us203_live_comparison`<br>**T3** `test_us203_retained_profile`<br>**T4** `test_us203_partial_failure`<br>**T5** `test_assisted_period_navigation`<br>**T6** `test_ux203_profile_to_personal_planning`<br>**T7** `test_ux203_comparison_does_not_grant_personal_access` |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | **T8** `test_us302_304_removed_sources_and_monthly_counts`<br>**T9** `test_us308_same_day` |
| [`tests/test_epic4.py`](../tests/test_epic4.py) | **T10** `test_us402_overnight_and_restoration` |
| [`tests/test_epic6.py`](../tests/test_epic6.py) | **T11** `test_one_disclosure_per_occurrence_and_one_day_across_overnight_tasks`<br>**T12** `test_month_failure_offers_retry_without_false_zero` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | **T13** `test_us107_independent_fields`<br>**T14** `test_us107_anonymised_profiles`<br>**T15** `test_readonly_volunteer_tabs` |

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

| Criterion | Coverage | Tests | Evidence and remaining checks |
| --- | --- | --- |
| **AC-01** Create one occurrence | Covered | [T2](../tests/test_epic3.py#L75), [T4](../tests/test_epic3.py#L124) | Checks occurrence identities, retained type, copied text and complete task snapshots. |
| **AC-02** Reject incomplete configuration | Covered | [T3](../tests/test_epic3.py#L101) | Handles empty configuration and dangling links without partial rows. |
| **AC-03** Prevent simultaneous duplicates | Covered | [T10](../tests/test_epic3_concurrency.py#L10) | Two concurrent requests create just one batch with the expected task count. |
| **AC-04** Enforce Coordinator permissions | Partial | [T8](../tests/test_epic3.py#L302) | Both restricted roles receive 403 and one activity remains. Submit an otherwise valid new interval so an existing duplicate cannot mask an unauthorized write. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_domain.py`](../tests/test_domain.py) | **T1** `test_default_provisioning` |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | **T2** `test_us301_303_305_batch_preview_and_snapshots`<br>**T3** `test_us301_q010_configuration_blocked_at_save`<br>**T4** `test_us301_q011_review_again`<br>**T5** `test_us305_tampering_and_batch_rollback`<br>**T6** `test_us303_clock_changes`<br>**T7** `test_us303_exact_duplicate_only`<br>**T8** `test_epic3_unauthorized_requests`<br>**T9** `test_us301_broken_configuration_retry_keeps_batch` |
| [`tests/test_epic3_concurrency.py`](../tests/test_epic3_concurrency.py) | **T10** `test_competing_coordinators` |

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

| Criterion | Coverage | Tests | Evidence and remaining checks |
| --- | --- | --- |
| **AC-01** Keep the same occurrence | Covered | [T1](../tests/test_epic3.py#L184), [T2](../tests/test_epic3.py#L214) | Only the selected copy changes and the shared staffing default stays intact. |
| **AC-02** Maintain an activity after configuration changes | Partial | [T1](../tests/test_epic3.py#L184) | Checks copied task fields and successful staffing after deletion. Compare the entire occurrence, task set and retained IDs after rename as well. |
| **AC-03** Maintain planning after reporting | Covered | [T6](../tests/test_report_review.py#L275), [T2](../tests/test_epic3.py#L214), [T7](../tests/test_report_review.py#L445) | The live schedule reflects edits to a reported occurrence while the original PDF remains byte-for-byte identical. |
| **AC-04** Enforce Coordinator permissions | Partial | [T3](../tests/test_epic3.py#L302) | Direct edits are denied and staffing is unchanged. Reload both timestamps to exclude a date change. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | **T1** `test_us302_304_removed_sources_and_monthly_counts`<br>**T2** `test_us306_307_coverage`<br>**T3** `test_epic3_unauthorized_requests`<br>**T4** `test_us302_306_308_identity_and_stale_routes`<br>**T5** `test_ux307_return_after_management` |
| [`tests/test_report_review.py`](../tests/test_report_review.py) | **T6** `test_download_exact_snapshot_and_printable_content`<br>**T7** `test_full_planning_after_publication` |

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

| Criterion | Coverage | Tests | Evidence and remaining checks |
| --- | --- | --- |
| **AC-01** Schedule across a month boundary | Covered | [T2](../tests/test_epic3.py#L75), [T9](../tests/test_epic4.py#L92), [T1](../tests/test_epic2.py#L119) | Checks the overnight interval and attribution to the Belgian start date for availability and monthly counts. |
| **AC-02** Reject an invalid interval | Covered | [T5](../tests/test_epic3.py#L168) | Equal and reversed times both fail without creating an occurrence. |
| **AC-03** Allow distinct overlapping occurrences | Covered | [T5](../tests/test_epic3.py#L168) | Permits overlapping starts and a different type at the same interval. |
| **AC-04** Block an exact duplicate | Partial | [T5](../tests/test_epic3.py#L168), [T8](../tests/test_epic3_concurrency.py#L10) | A renamed type and concurrent duplicates cannot bypass uniqueness. Retry after changing staffing and check for partial rows. |
| **AC-05** Enforce Coordinator permissions | Partial | [T6](../tests/test_epic3.py#L302) | Both roles are denied. Use a valid unused interval and assert no new occurrence or tasks. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic2.py`](../tests/test_epic2.py) | **T1** `test_us203_live_comparison` |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | **T2** `test_us301_303_305_batch_preview_and_snapshots`<br>**T3** `test_us305_tampering_and_batch_rollback`<br>**T4** `test_us303_clock_changes`<br>**T5** `test_us303_exact_duplicate_only`<br>**T6** `test_epic3_unauthorized_requests`<br>**T7** `test_us301_broken_configuration_retry_keeps_batch` |
| [`tests/test_epic3_concurrency.py`](../tests/test_epic3_concurrency.py) | **T8** `test_competing_coordinators` |
| [`tests/test_epic4.py`](../tests/test_epic4.py) | **T9** `test_us402_overnight_and_restoration` |
| [`tests/test_setup.py`](../tests/test_setup.py) | **T10** `test_belgian_formats` |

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

| Criterion | Coverage | Tests | Evidence and remaining checks |
| --- | --- | --- |
| **AC-01** Reschedule an occurrence | Partial | [T1](../tests/test_epic3.py#L184) | Checks identity, placement and month transfer. Assert both revised endpoints, daily validation and unchanged prior report bytes. |
| **AC-02** Exclude the current activity | Covered | [T1](../tests/test_epic3.py#L184) | Saving the initial times unchanged succeeds after source removal. |
| **AC-03** Reject a conflicting change | Covered | [T1](../tests/test_epic3.py#L184), [T3](../tests/test_epic3_concurrency.py#L10) | Invalid intervals and duplicate moves leave the original start intact. Concurrent moves with a removed type cannot both win. |
| **AC-04** Enforce Coordinator permissions | Partial | [T2](../tests/test_epic3.py#L302) | Both POSTs are denied. Assert persisted start and end values after a different proposed interval. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | **T1** `test_us302_304_removed_sources_and_monthly_counts`<br>**T2** `test_epic3_unauthorized_requests` |
| [`tests/test_epic3_concurrency.py`](../tests/test_epic3_concurrency.py) | **T3** `test_competing_coordinators` |
| [`tests/test_setup.py`](../tests/test_setup.py) | **T4** `test_belgian_formats` |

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

| Criterion | Coverage | Tests | Evidence and remaining checks |
| --- | --- | --- |
| **AC-01** Include every configured task once | Covered | [T2](../tests/test_epic3.py#L75) | Verifies the exact identity, text and default staffing of each copied task across several occurrences. |
| **AC-02** Enforce the complete set | Partial | [T3](../tests/test_epic3.py#L101), [T5](../tests/test_epic3.py#L137) | Injected duplicates and incomplete configuration fail atomically. Exercise explicit omission, removal and unrelated task injection. |
| **AC-03** Keep existing tasks intact | Covered | [T2](../tests/test_epic3.py#L75) | An association change affects only subsequently created task sets. |
| **AC-04** Enforce Coordinator permissions | Partial | [T6](../tests/test_epic3.py#L302) | Checks denied creation for both roles. Use a fresh interval and compare the complete scheduled task set before and after. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_domain.py`](../tests/test_domain.py) | **T1** `test_default_provisioning` |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | **T2** `test_us301_303_305_batch_preview_and_snapshots`<br>**T3** `test_us301_q010_configuration_blocked_at_save`<br>**T4** `test_us301_q011_review_again`<br>**T5** `test_us305_tampering_and_batch_rollback`<br>**T6** `test_epic3_unauthorized_requests` |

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

| Criterion | Coverage | Tests | Evidence and remaining checks |
| --- | --- | --- |
| **AC-01** Adjust a single requirement | Covered | [T4](../tests/test_epic3.py#L184), [T5](../tests/test_epic3.py#L214), [T10](../tests/test_report_review.py#L445) | Raising one requirement from two to three leaves the other occurrence, shared default and earlier PDF unchanged. |
| **AC-02** Reject invalid counts | Partial | [T5](../tests/test_epic3.py#L214) | Invalid values are rejected on an occupied task. Repeat on an empty task to isolate the positive-integer rule. |
| **AC-03** Prevent overstaffing | Covered | [T5](../tests/test_epic3.py#L214), [T7](../tests/test_epic3.py#L246) | Rejects a reduction below distinct occupancy and accepts equality. Also checks a stale assignment against reduced capacity. |
| **AC-04** Count actual coverage | Covered | [T6](../tests/test_epic3.py#L238) | Two references yield one occupant, two vacancies and a duplicate flag. |
| **AC-05** Enforce Coordinator permissions | Covered | [T8](../tests/test_epic3.py#L302) | Both restricted roles are denied and the stored requirement is unchanged. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_domain.py`](../tests/test_domain.py) | **T1** `test_default_provisioning` |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | **T2** `test_us301_303_305_batch_preview_and_snapshots`<br>**T3** `test_us301_q011_review_again`<br>**T4** `test_us302_304_removed_sources_and_monthly_counts`<br>**T5** `test_us306_307_coverage`<br>**T6** `test_us306_duplicate_references`<br>**T7** `test_us306_stale_assignment`<br>**T8** `test_epic3_unauthorized_requests`<br>**T9** `test_us302_306_308_identity_and_stale_routes` |
| [`tests/test_report_review.py`](../tests/test_report_review.py) | **T10** `test_full_planning_after_publication` |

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

| Criterion | Coverage | Tests | Evidence and remaining checks |
| --- | --- | --- |
| **AC-01** Distinguish occurrences | Partial | [T7](../tests/test_epic3.py#L368), [T4](../tests/test_epic3.py#L285) | Per-row dates, times and tasks are checked on different days. Render same-name occurrences on one day and distinguish both intervals and task lists. |
| **AC-02** Identify shortages | Partial | [T2](../tests/test_epic3.py#L214), [T7](../tests/test_epic3.py#L368), [T8](../tests/test_epic3.py#L402) | Checks totals and full coverage. Verify individual task shortages of two, two and zero in one overview. |
| **AC-03** Show current planning | Covered | [T1](../tests/test_epic3.py#L184), [T4](../tests/test_epic3.py#L285) | Orphaned copies remain readable and deleted occurrences disappear from the month. |
| **AC-04** Enforce Coordinator permissions | Covered | [T5](../tests/test_epic3.py#L302) | The direct staffing request is denied for both roles and preserves the requirement. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | **T1** `test_us302_304_removed_sources_and_monthly_counts`<br>**T2** `test_us306_307_coverage`<br>**T3** `test_us306_duplicate_references`<br>**T4** `test_us308_same_day`<br>**T5** `test_epic3_unauthorized_requests`<br>**T6** `test_us307_read_failure_is_not_empty`<br>**T7** `test_us307_folded_summary_per_occurrence`<br>**T8** `test_us307_folded_fully_staffed`<br>**T9** `test_ux307_scope_filters_and_totals`<br>**T10** `test_ux307_roles_and_full_coverage`<br>**T11** `test_ux307_return_after_management`<br>**T12** `test_ux307_initial_position` |
| [`tests/test_report_review.py`](../tests/test_report_review.py) | **T13** `test_preselection_and_origin` |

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

| Criterion | Coverage | Tests | Evidence and remaining checks |
| --- | --- | --- |
| **AC-01** Delete any scheduled occurrence | Partial | [T1](../tests/test_epic3.py#L256), [T2](../tests/test_epic3.py#L285), [T5](../tests/test_report_review.py#L275) | Assigned occurrences can be removed. Cover past, in-progress and future deletions via the view and verify refreshed validation after reporting. |
| **AC-02** Delete dependent records together | Covered | [T1](../tests/test_epic3.py#L256) | Injected failure preserves the dependent rows and a successful retry removes them together. |
| **AC-03** Preserve unrelated data | Covered | [T1](../tests/test_epic3.py#L256), [T2](../tests/test_epic3.py#L285) | Other work, reusable configuration, availability, eligibility and limits survive deletion. |
| **AC-04** Recalculate monthly working days | Covered | [T2](../tests/test_epic3.py#L285) | Only the person without another same-day placement loses a working day. |
| **AC-05** Preserve earlier reports | Partial | [T5](../tests/test_report_review.py#L275), [T6](../tests/test_report_review.py#L445) | The previous PDF retains the deleted occurrence unchanged. Inspect a fresh PDF for the absence of that occurrence and its placements. |
| **AC-06** Release the interval | Covered | [T1](../tests/test_epic3.py#L256) | Recreating the released interval succeeds. |
| **AC-07** Enforce Coordinator permissions | Partial | [T3](../tests/test_epic3.py#L302) | Covers both denied roles and the surviving occurrence. Include assigned tasks and compare all dependent rows. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | **T1** `test_us308_rollback_then_delete`<br>**T2** `test_us308_same_day`<br>**T3** `test_epic3_unauthorized_requests`<br>**T4** `test_us302_306_308_identity_and_stale_routes` |
| [`tests/test_report_review.py`](../tests/test_report_review.py) | **T5** `test_download_exact_snapshot_and_printable_content`<br>**T6** `test_full_planning_after_publication` |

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

| Criterion | Coverage | Tests | Evidence and remaining checks |
| --- | --- | --- |
| **AC-01** Start with no dates | Covered | [T1](../tests/test_domain.py#L29), [T2](../tests/test_epic4.py#L38), [T5](../tests/test_epic4.py#L92) | A new list is empty and an unlisted start triggers an unavailable warning. |
| **AC-02** Register a day across activity types | Partial | [T2](../tests/test_epic4.py#L38), [T6](../tests/test_epic4.py#L113) | Dates persist once across months. Verify visible selection after reopening and the same-day effect across activity types. |
| **AC-03** Prevent duplicates per Volunteer | Partial | [T2](../tests/test_epic4.py#L38), [T12](../tests/test_volunteers.py#L214) | Retry uniqueness and independent lists are tested. Exercise toggling a selected day in the widget without duplicate feedback. |
| **AC-04** Reject invalid dates | Covered | [T3](../tests/test_epic4.py#L60) | An impossible date rejects the whole batch and leaves the prior selection intact. |
| **AC-05** Keep availability separate from planning | Covered | [T5](../tests/test_epic4.py#L92) | Registration preserves maximum, eligibility, assignment and day count. |
| **AC-06** Protect personal availability | Partial | [T11](../tests/test_volunteers.py#L84) | The assisted route denies a Volunteer and the target stays unchanged. Compare both lists immediately around the denied request, separately from the successful personal POST. |
| **AC-07** Register today or a future date independently of scheduled activities | Covered | [T2](../tests/test_epic4.py#L38) | Registers today and a future date without scheduled work. |
| **AC-08** Reject registration of past dates | Covered | [T3](../tests/test_epic4.py#L60), [T4](../tests/test_epic4.py#L77) | Past dates and dates that became past during editing are rejected atomically. |
| **AC-09** Reuse the calendar widget and show registered dates | Partial | [T2](../tests/test_epic4.py#L38), [T4](../tests/test_epic4.py#L77), [T8](../tests/test_profile_panel.py#L58) | The saved selection and server restrictions are tested. Exercise cross-month navigation, disabled past buttons, toggles and reopening in the browser. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_domain.py`](../tests/test_domain.py) | **T1** `test_us104_105_profile_restoration_and_assignment_protection` |
| [`tests/test_epic4.py`](../tests/test_epic4.py) | **T2** `test_us401_402_empty_register_and_withdraw_last`<br>**T3** `test_us401_invalid_batch_is_atomic`<br>**T4** `test_us401_402_midnight_revalidation`<br>**T5** `test_us402_overnight_and_restoration`<br>**T6** `test_br007_groups_by_belgian_day_and_volunteer`<br>**T7** `test_us401_load_failure_is_not_an_empty_calendar` |
| [`tests/test_profile_panel.py`](../tests/test_profile_panel.py) | **T8** `test_combined_months`<br>**T9** `test_bad_limit_rejects_all_edits`<br>**T10** `test_stale_month_and_failed_write` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | **T11** `test_personal_isolation`<br>**T12** `test_assisted_calendar` |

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

| Criterion | Coverage | Tests | Evidence and remaining checks |
| --- | --- | --- |
| **AC-01** Withdraw one date | Partial | [T1](../tests/test_epic4.py#L38), [T3](../tests/test_epic4.py#L92) | Checks stored withdrawals and unchanged limits and tasks. Verify the reloaded selection after a single withdrawal and absence of separate history. |
| **AC-02** Withdraw the last date | Covered | [T1](../tests/test_epic4.py#L38), [T3](../tests/test_epic4.py#L92) | The last withdrawal empties the list and an unlisted start is unavailable. |
| **AC-03** Keep an existing assignment | Covered | [T3](../tests/test_epic4.py#L92), [T5](../tests/test_planning_checks.py#L59) | A withdrawn start retains the placement and count, raises BR-007 and has a coordinator-facing warning category. |
| **AC-04** Check only the Belgian start date | Covered | [T3](../tests/test_epic4.py#L92) | Removing the overnight end date alone causes no warning. |
| **AC-05** Restore availability | Covered | [T3](../tests/test_epic4.py#L92), [T6](../tests/test_planning_checks.py#L127) | Re-registering the start clears its warning and revalidation runs the other checks. |
| **AC-06** Withdraw today or a future date independently of scheduled activities | Covered | [T1](../tests/test_epic4.py#L38) | Removes dates without scheduled activities. |
| **AC-07** Reject withdrawal of past dates | Covered | [T2](../tests/test_epic4.py#L77) | A day that passed during editing cannot be withdrawn. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic4.py`](../tests/test_epic4.py) | **T1** `test_us401_402_empty_register_and_withdraw_last`<br>**T2** `test_us401_402_midnight_revalidation`<br>**T3** `test_us402_overnight_and_restoration`<br>**T4** `test_br007_groups_by_belgian_day_and_volunteer` |
| [`tests/test_planning_checks.py`](../tests/test_planning_checks.py) | **T5** `test_q504_badges_filter_and_summary`<br>**T6** `test_recheck_changes_and_failure` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | **T7** `test_assisted_calendar` |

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

| Criterion | Coverage | Tests | Evidence and remaining checks |
| --- | --- | --- |
| **AC-01** Register a date on behalf of someone else | Partial | [T6](../tests/test_volunteers.py#L49), [T2](../tests/test_epic4.py#L133) | The coordinator acts without Volunteer membership but also has Administrator access. Repeat with Coordinator as the sole role. |
| **AC-02** Withdraw a date without changing my own list | Partial | [T8](../tests/test_volunteers.py#L214) | Checks same-day isolation and retained placement. Check the day count and next availability warning after the assisted withdrawal. |
| **AC-03** Confirm the saved change | Partial | [T2](../tests/test_epic4.py#L133), [T8](../tests/test_volunteers.py#L214), [T4](../tests/test_epic4.py#L193) | Checks named, dated feedback and no email. Verify that assistance creates no separate history. |
| **AC-04** Keep unsaved edits separate | Covered | [T9](../tests/test_browser.py#L77) | Dismissing the prompt keeps the draft. Confirming loads the other profile without transferring or saving dates or limits. |
| **AC-05** Handle a failed save | Partial | [T2](../tests/test_epic4.py#L133), [T8](../tests/test_volunteers.py#L214) | Database failure, retries and stale selection are checked. Interrupt the network after submission and verify retry stays bound to the target. |
| **AC-06** Recheck access | Partial | [T3](../tests/test_epic4.py#L168), [T8](../tests/test_volunteers.py#L214), [T1](../tests/test_epic2.py#L205) | Stale saves are denied and restricted responses omit details. Verify the open browser clears the selection and rendered data. |
| **AC-07** Enforce Coordinator access | Covered | [T2](../tests/test_epic4.py#L133), [T7](../tests/test_volunteers.py#L84) | Administrator-only and Volunteer-only requests are denied and the target dates are preserved. |
| **AC-08** End assistance | Covered | [T10](../tests/test_browser.py#L110) | Stopping returns to the directory and clears the selection. Reopening shows the original dates and limit. |
| **AC-09** Apply the same permitted-date rules during assistance | Partial | [T8](../tests/test_volunteers.py#L214), [T2](../tests/test_epic4.py#L133) | Covers today, future dates and past withdrawal. Submit an added past date through assistance and verify atomic refusal. |
| **AC-10** Reuse the calendar for assisted availability | Partial | [T8](../tests/test_volunteers.py#L214), [T5](../tests/test_profile_panel.py#L101) | Tests saved dates and target isolation. Navigate the assisted calendar in a browser and check existing, past and repeated selections. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic2.py`](../tests/test_epic2.py) | **T1** `test_assistance_access_ends_on_role_loss` |
| [`tests/test_epic4.py`](../tests/test_epic4.py) | **T2** `test_us403_failure_retry_and_access`<br>**T3** `test_us403_anonymisation_clears_target`<br>**T4** `test_us403_confirmation_escapes_display_name` |
| [`tests/test_profile_panel.py`](../tests/test_profile_panel.py) | **T5** `test_assisted_combined_draft` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | **T6** `test_us110`<br>**T7** `test_personal_isolation`<br>**T8** `test_assisted_calendar` |
| [`tests/test_browser.py`](../tests/test_browser.py) | **T9** `test_switch_discards_only_after_confirmation`<br>**T10** `test_stop_without_saving` |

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

| Criterion | Coverage | Tests | Evidence and remaining checks |
| --- | --- | --- |
| **AC-01** Manual choice | Covered | [T1](../tests/test_assignments.py#L58) | Selecting one of two candidates creates only that placement. |
| **AC-02** Eligibility is mandatory | Covered | [T2](../tests/test_assignments.py#L87), [T3](../tests/test_assignments.py#L178), [T7](../tests/test_domain.py#L29) | Rejects absent eligibility and allows the same person once eligible. |
| **AC-03** Match the original definition | Covered | [T2](../tests/test_assignments.py#L87) | Matching retained IDs qualify after rename and removal. Reusing the name with another ID fails. |
| **AC-04** Prevent overstaffing | Covered | [T1](../tests/test_assignments.py#L58), [T8](../tests/test_epic3.py#L246) | A distinct extra person is rejected on a full task and existing staffing survives. |
| **AC-05** Warnings allow a decision | Covered | [T1](../tests/test_assignments.py#L58) | Unavailability and monthly excess appear before and after the accepted assignment. |
| **AC-06** Apply role permissions | Partial | [T1](../tests/test_assignments.py#L58), [T3](../tests/test_assignments.py#L178) | Tests a Coordinator-only actor, self-eligibility and Volunteer denial. Exercise a direct assignment by an Administrator-only user. |
| **AC-07** Show only eligible Volunteers | Partial | [T2](../tests/test_assignments.py#L87), [T5](../tests/test_assignments.py#L226) | The list filters by retained eligibility. Include a specifically available but ineligible person and verify omission. |
| **AC-08** Show candidate details and warnings before selection | Partial | [T1](../tests/test_assignments.py#L58), [T4](../tests/test_assignments.py#L202), [T6](../tests/test_assignments.py#L260) | Covers several warnings and projected days. Assert each candidate’s displayed name, local availability, current days, maximum and selectability for same-day and overlap cases. |
| **AC-09** No eligible Volunteers | Covered | [T2](../tests/test_assignments.py#L87) | Distinguishes no eligible people from all eligible people already being placed. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_assignments.py`](../tests/test_assignments.py) | **T1** `test_assign_with_projected_warnings`<br>**T2** `test_retained_identity_and_empty_states`<br>**T3** `test_access_and_self_assignment`<br>**T4** `test_same_activity_preview_and_filtered_return`<br>**T5** `test_stale_interval_role_loss_and_unavailable_list`<br>**T6** `test_preview_overlap_across_belgian_midnight` |
| [`tests/test_domain.py`](../tests/test_domain.py) | **T7** `test_us104_105_profile_restoration_and_assignment_protection` |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | **T8** `test_us306_stale_assignment` |
| [`tests/test_epic3_concurrency.py`](../tests/test_epic3_concurrency.py) | **T9** `test_competing_coordinators` |
| [`tests/test_epic5.py`](../tests/test_epic5.py) | **T10** `test_preview_tracks_distinct_days_and_independent_changes`<br>**T11** `test_saved_snapshot_and_preview_match_without_writes`<br>**T12** `test_same_day_nonoverlapping_tasks_and_same_task_on_different_dates`<br>**T13** `test_restricted_preview_distinguishes_empty_from_unloaded` |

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

| Criterion | Coverage | Tests | Evidence and remaining checks |
| --- | --- | --- |
| **AC-01** Leave a position open | Partial | [T4](../tests/test_assignments.py#L158), [T6](../tests/test_assignments.py#L202) | Checks vacancy, remaining occupant and another assignment. Explicitly compare the original task and required count after removal. |
| **AC-02** Change the Volunteer | Partial | [T2](../tests/test_assignments.py#L113), [T16](../tests/test_planning_checks.py#L314), [T10](../tests/test_epic3_concurrency.py#L10) | Checks rollback, final occupancy, both workloads and warnings. Verify the swap cannot expose an intermediate vacancy or surplus. |
| **AC-03** Check eligibility again | Partial | [T1](../tests/test_assignments.py#L87), [T4](../tests/test_assignments.py#L158), [T18](../tests/test_volunteers.py#L49) | Current placement survives eligibility loss and re-adding fails. Also validate the unchanged placement and try a move to an ineligible task. |
| **AC-04** Recount working days | Partial | [T6](../tests/test_assignments.py#L202), [T9](../tests/test_epic3.py#L285) | The first removal preserves one day. The last is tested by deleting an activity. Remove the last placement via the assignment editor and assert the resulting count. |
| **AC-05** Adjust previously reported work | Partial | [T4](../tests/test_assignments.py#L158), [T17](../tests/test_report_review.py#L275), [T19](../tests/test_report_review.py#L445) | Replacement updates the live schedule and preserves the earlier PDF. Check removal without replacement against a previous download. |
| **AC-06** Protect changes | Partial | [T5](../tests/test_assignments.py#L178) | Denials are tested. Attempt valid removal and replacement as Administrator alone and compare saved placements after each refusal. |
| **AC-07** Confirm removal | Covered | [T4](../tests/test_assignments.py#L158), [T15](../tests/test_planning_checks.py#L213) | Checks explicit confirmation, an unconfirmed POST and cancellation back to unchanged placements. |
| **AC-08** Select a replacement and review warnings | Partial | [T1](../tests/test_assignments.py#L87), [T2](../tests/test_assignments.py#L113), [T16](../tests/test_planning_checks.py#L314) | Covers filtered candidates, intact original and accepted unavailability. Check replacement-specific candidate fields, no eligible people, monthly excess and conflicts. |
| **AC-09** Cancel a replacement | Covered | [T15](../tests/test_planning_checks.py#L213), [T2](../tests/test_assignments.py#L113) | Following the replacement return path retains the original task and assignment count. |
| **AC-10** Recheck eligibility at confirmation | Covered | [T2](../tests/test_assignments.py#L113) | Revocation after selection rejects the swap with eligibility feedback and retains the original occupant. |
| **AC-11** Preserve the original assignment on failure | Partial | [T2](../tests/test_assignments.py#L113) | A forced post-write failure restores the occupant. Compare coverage, monthly counts and warnings before and after rollback. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_assignments.py`](../tests/test_assignments.py) | **T1** `test_retained_identity_and_empty_states`<br>**T2** `test_replace_atomic_and_preserve_original`<br>**T3** `test_replace_stale_candidate_and_mismatched_confirmation`<br>**T4** `test_remove_confirm_cancel_and_restore_scope`<br>**T5** `test_access_and_self_assignment`<br>**T6** `test_same_activity_preview_and_filtered_return`<br>**T7** `test_stale_interval_role_loss_and_unavailable_list`<br>**T8** `test_duplicate_occupants_are_displayed_once` |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | **T9** `test_us308_same_day` |
| [`tests/test_epic3_concurrency.py`](../tests/test_epic3_concurrency.py) | **T10** `test_competing_coordinators` |
| [`tests/test_epic5.py`](../tests/test_epic5.py) | **T11** `test_preview_tracks_distinct_days_and_independent_changes`<br>**T12** `test_saved_snapshot_and_preview_match_without_writes`<br>**T13** `test_same_day_nonoverlapping_tasks_and_same_task_on_different_dates`<br>**T14** `test_restricted_preview_distinguishes_empty_from_unloaded` |
| [`tests/test_planning_checks.py`](../tests/test_planning_checks.py) | **T15** `test_correction_returns_to_current_results`<br>**T16** `test_replace_from_warning_preserves_other_issues` |
| [`tests/test_report_review.py`](../tests/test_report_review.py) | **T17** `test_download_exact_snapshot_and_printable_content`<br>**T19** `test_full_planning_after_publication` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | **T18** `test_us110` |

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

| Criterion | Coverage | Tests | Evidence and remaining checks |
| --- | --- | --- |
| **AC-01** Find every vacancy | Partial | [T11](../tests/test_planning_checks.py#L89), [T4](../tests/test_epic3.py#L214), [T6](../tests/test_epic3.py#L368) | Checks shortages and totals separately. Assert the three task shortfalls of two, one and zero and the activity total of three together. |
| **AC-02** Use the scheduled requirement | Partial | [T4](../tests/test_epic3.py#L214), [T3](../tests/test_epic3.py#L184) | Checks a scheduled override against a different default. Change the default afterwards and verify the same shortfall. |
| **AC-03** Count people once per task | Partial | [T5](../tests/test_epic3.py#L238), [T16](../tests/test_planning_checks.py#L270) | Legacy duplicates count once and trigger warnings. Test a second distinct occupant alongside the duplicate and verify two filled and one open. |
| **AC-04** Separate shortages from warnings | Covered | [T1](../tests/test_assignments.py#L58), [T10](../tests/test_planning_checks.py#L59), [T11](../tests/test_planning_checks.py#L89) | A warned placement counts toward coverage and vacancies on other tasks stay separate. |
| **AC-05** Recheck current planning | Covered | [T1](../tests/test_assignments.py#L58), [T13](../tests/test_planning_checks.py#L127) | A saved placement fills a vacancy and a fresh review excludes deleted work. |
| **AC-06** Choose the review scope | Partial | [T8](../tests/test_epic3.py#L409), [T12](../tests/test_planning_checks.py#L111), [T2](../tests/test_epic2.py#L243) | Checks the scope choices, cross-month range and local dates. Assert the coordinator’s default scope and month on an unparameterized visit. |
| **AC-07** Review activity totals and expand tasks | Partial | [T6](../tests/test_epic3.py#L368), [T8](../tests/test_epic3.py#L409), [T10](../tests/test_planning_checks.py#L59) | Checks summary text, counts and totals. Expand a row and compare every task’s displayed staffing with the activity and total rows. |
| **AC-08** Filter the overview | Covered | [T10](../tests/test_planning_checks.py#L59), [T11](../tests/test_planning_checks.py#L89) | Checks combined filters including a fully staffed occurrence with warnings and an entirely empty one. |
| **AC-09** Distinguish staffing levels from warnings | Partial | [T10](../tests/test_planning_checks.py#L59), [T11](../tests/test_planning_checks.py#L89), [T7](../tests/test_epic3.py#L402) | Staffing and warning data are independent. Verify rendered green, orange and red at both levels and the separate warning marker on a full task. |
| **AC-10** Validate beyond the displayed scope | Covered | [T10](../tests/test_planning_checks.py#L59), [T12](../tests/test_planning_checks.py#L111), [T9](../tests/test_epic5.py#L117), [T15](../tests/test_planning_checks.py#L173) | Full-month and cross-boundary conflicts retain hidden context without counting hidden staffing. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_assignments.py`](../tests/test_assignments.py) | **T1** `test_assign_with_projected_warnings` |
| [`tests/test_epic2.py`](../tests/test_epic2.py) | **T2** `test_ux203_profile_to_personal_planning` |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | **T3** `test_us302_304_removed_sources_and_monthly_counts`<br>**T4** `test_us306_307_coverage`<br>**T5** `test_us306_duplicate_references`<br>**T6** `test_us307_folded_summary_per_occurrence`<br>**T7** `test_us307_folded_fully_staffed`<br>**T8** `test_ux307_scope_filters_and_totals` |
| [`tests/test_epic5.py`](../tests/test_epic5.py) | **T9** `test_scope_uses_entire_month_and_counts_people_independently` |
| [`tests/test_planning_checks.py`](../tests/test_planning_checks.py) | **T10** `test_q504_badges_filter_and_summary`<br>**T11** `test_q503_filter_combinations_no_matches_and_empty_scope`<br>**T12** `test_external_overlap_single_and_range`<br>**T13** `test_recheck_changes_and_failure`<br>**T14** `test_operational_access_only`<br>**T15** `test_hidden_assignment_review_and_shared_issues`<br>**T16** `test_q505_logical_assignment_counts` |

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

| Criterion | Coverage | Tests | Evidence and remaining checks |
| --- | --- | --- |
| **AC-01** Missing availability | Covered | [T5](../tests/test_epic4.py#L92), [T6](../tests/test_epic4.py#L113), [T20](../tests/test_planning_checks.py#L173) | Checks person and placement references, affected day and retained assignments. |
| **AC-02** Use the start date | Covered | [T5](../tests/test_epic4.py#L92), [T3](../tests/test_epic2.py#L119) | Availability on the overnight start alone suffices and only January gains a day. |
| **AC-03** Count distinct days across activity types | Partial | [T10](../tests/test_epic5.py#L117), [T11](../tests/test_epic5.py#L131), [T3](../tests/test_epic2.py#L119) | Distinct days and thresholds are exercised separately. Combine two types on one day, a second day and a third day against a maximum of two. |
| **AC-04** Distinguish zero from no limit | Covered | [T1](../tests/test_assignments.py#L58), [T10](../tests/test_epic5.py#L117), [T22](../tests/test_planning_checks.py#L270) | Tests zero and unset maxima independently, including a one-day assignment. |
| **AC-05** Revalidate current information | Partial | [T5](../tests/test_epic4.py#L92), [T18](../tests/test_planning_checks.py#L127), [T12](../tests/test_epic5.py#L164) | Rechecks saved changes. Withdraw and reduce together, then restore each independently and assert the exact remaining categories and unchanged placements. |
| **AC-06** Keep eligibility checks separate | Covered | [T12](../tests/test_epic5.py#L164), [T2](../tests/test_assignments.py#L158) | Removing eligibility creates no retrospective warning and re-adding the former occupant fails. |
| **AC-07** Refresh automatically | Partial | [T18](../tests/test_planning_checks.py#L127), [T23](../tests/test_planning_checks.py#L314), [T4](../tests/test_epic3.py#L184), [T25](../tests/test_report_review.py#L165) | Several refresh and change paths run checks. Verify automatic conflict recalculation across old and new times after a move and both affected workloads after a swap. |
| **AC-08** Include changes made by others | Partial | [T18](../tests/test_planning_checks.py#L127), [T26](../tests/test_report_review.py#L200) | Reloads pick up direct database changes. Save availability and limits in a second user’s session and recheck from the original overview. |
| **AC-09** Run the same checks on demand | Covered | [T15](../tests/test_planning_checks.py#L59), [T17](../tests/test_planning_checks.py#L111), [T18](../tests/test_planning_checks.py#L127), [T22](../tests/test_planning_checks.py#L270) | Automatic and requested checks read fresh data, retain external conflicts and leave placement IDs intact. |
| **AC-10** Inspect the results | Partial | [T15](../tests/test_planning_checks.py#L59), [T16](../tests/test_planning_checks.py#L89), [T20](../tests/test_planning_checks.py#L173) | Category totals, zeroes and related links are exercised. Assert the exact Belgian check timestamp and navigate from each populated category. |
| **AC-11** Revalidate before report generation | Covered | [T25](../tests/test_report_review.py#L165), [T26](../tests/test_report_review.py#L200), [T27](../tests/test_report_review.py#L275) | A fresh final comparison blocks stale results and permits unchanged warned or understaffed schedules to generate. |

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

| Criterion | Coverage | Tests | Evidence and remaining checks |
| --- | --- | --- |
| **AC-01** Two tasks in one activity | Covered | [T24](../tests/test_planning_checks.py#L270), [T13](../tests/test_epic5.py#L131), [T4](../tests/test_assignments.py#L202) | Q-021 supersedes the original two-warning example. One occurrence yields only multiple tasks until a separate same-day activity exists. |
| **AC-02** Same day without overlap | Covered | [T15](../tests/test_epic5.py#L206), [T24](../tests/test_planning_checks.py#L270) | Separate non-overlapping activities on one day yield only the daily conflict. |
| **AC-03** Overlap across months | Covered | [T9](../tests/test_epic5.py#L53), [T17](../tests/test_planning_checks.py#L111) | Crossing a month and year boundary produces overlap without a same-day warning. |
| **AC-04** Duplicate reference | Covered | [T24](../tests/test_planning_checks.py#L270), [T7](../tests/test_epic3.py#L238) | Imported duplicates produce one warning and one occupied position. |
| **AC-05** Show simultaneous warnings | Covered | [T16](../tests/test_planning_checks.py#L59), [T20](../tests/test_planning_checks.py#L173), [T14](../tests/test_epic5.py#L164) | Four simultaneous categories remain visible with placements and vacancies intact. |
| **AC-06** Review after correction | Covered | [T22](../tests/test_planning_checks.py#L213) | Removing one conflicting placement clears both warnings and creates a vacancy. |
| **AC-07** Restrict validation | Covered | [T19](../tests/test_planning_checks.py#L150), [T23](../tests/test_planning_checks.py#L245), [T3](../tests/test_assignments.py#L178) | Volunteers can inspect work but cannot run checks, inspect details or change placements. |
| **AC-08** Explain each warning on the assignment | Partial | [T20](../tests/test_planning_checks.py#L173), [T21](../tests/test_planning_checks.py#L198), [T24](../tests/test_planning_checks.py#L270) | Covers timing, linked conflicts, monthly figures and duplicate text. Verify the complete identity header and Dutch explanations for every category. |
| **AC-09** Review without acknowledgement | Partial | [T20](../tests/test_planning_checks.py#L173), [T22](../tests/test_planning_checks.py#L213) | Review and return require no acknowledgement and offer both actions. Verify no acknowledgement record is retained. |
| **AC-10** Keep unresolved warnings visible to all Coordinators | Partial | [T22](../tests/test_planning_checks.py#L213), [T25](../tests/test_planning_checks.py#L314), [T16](../tests/test_planning_checks.py#L59) | Two coordinators see the same unresolved detail and corrections update counts. Compare both users’ category and activity counts before and after a partial correction. |
| **AC-11** Keep warnings non-blocking | Covered | [T1](../tests/test_assignments.py#L58), [T2](../tests/test_assignments.py#L113), [T25](../tests/test_planning_checks.py#L314), [T27](../tests/test_report_review.py#L165) | Warnings permit assignment, swaps and generation while eligibility and capacity remain mandatory. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_assignments.py`](../tests/test_assignments.py) | **T1** `test_assign_with_projected_warnings`<br>**T2** `test_replace_atomic_and_preserve_original`<br>**T3** `test_access_and_self_assignment`<br>**T4** `test_same_activity_preview_and_filtered_return`<br>**T5** `test_duplicate_occupants_are_displayed_once`<br>**T6** `test_preview_overlap_across_belgian_midnight` |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | **T7** `test_us306_duplicate_references` |
| [`tests/test_epic5.py`](../tests/test_epic5.py) | **T8** `test_q504_shared_warnings_are_counted_once`<br>**T9** `test_cross_year_overlap_includes_context_without_unrelated_warnings`<br>**T10** `test_duplicate_references_do_not_multiply_conflicts`<br>**T11** `test_each_overlapping_pair_once_and_touching_intervals_are_separate`<br>**T12** `test_repeated_hour_uses_instants_and_belgian_date`<br>**T13** `test_preview_tracks_distinct_days_and_independent_changes`<br>**T14** `test_saved_snapshot_and_preview_match_without_writes`<br>**T15** `test_same_day_nonoverlapping_tasks_and_same_task_on_different_dates` |
| [`tests/test_planning_checks.py`](../tests/test_planning_checks.py) | **T16** `test_q504_badges_filter_and_summary`<br>**T17** `test_external_overlap_single_and_range`<br>**T18** `test_recheck_changes_and_failure`<br>**T19** `test_operational_access_only`<br>**T20** `test_hidden_assignment_review_and_shared_issues`<br>**T21** `test_outside_assignment_has_own_explanations`<br>**T22** `test_correction_returns_to_current_results`<br>**T23** `test_detail_permissions_and_failed_read`<br>**T24** `test_q505_logical_assignment_counts`<br>**T25** `test_replace_from_warning_preserves_other_issues` |
| [`tests/test_report_review.py`](../tests/test_report_review.py) | **T26** `test_fresh_check_shared_warning_and_external_context`<br>**T27** `test_equal_count_replacement_and_repeated_checks`<br>**T28** `test_relevant_external_changes_and_irrelevant_edits` |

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

| Criterion | Coverage | Tests | Evidence and remaining checks |
| --- | --- | --- |
| **AC-01** Report the selected period | Partial | [T4](../tests/test_report_review.py#L101), [T12](../tests/test_report_review.py#L275) | Scope and PDF contents are checked separately. Generate with both in-period and out-of-period work and check actual PDF inclusion and exclusion. |
| **AC-02** Revalidate immediately before generation | Partial | [T8](../tests/test_report_review.py#L200) | A changed warning refreshes review and restored availability clears one. Withdraw availability after review and assert a new warning before generation. |
| **AC-03** Publish with unresolved issues | Partial | [T5](../tests/test_report_review.py#L117), [T7](../tests/test_report_review.py#L165), [T12](../tests/test_report_review.py#L275) | Shortages and warnings permit generation. Generate with an overlap and an unstaffed task together and verify both entries and unchanged assignments. |
| **AC-04** Keep planning open | Partial | [T7](../tests/test_report_review.py#L165), [T12](../tests/test_report_review.py#L275) | Later database edits are possible. Exercise planning controls after generation and verify no publication state, approval or notification. |
| **AC-05** Restrict publication | Partial | [T1](../tests/test_report_review.py#L51), [T11](../tests/test_report_review.py#L255), [T12](../tests/test_report_review.py#L275) | Both restricted roles are denied review and lost authority blocks final POST. Directly POST generation as each restricted role. |
| **AC-06** Preselect the displayed period | Partial | [T2](../tests/test_report_review.py#L72), [T11](../tests/test_report_review.py#L255) | Defaults and changed-period invalidation are checked. Edit each calendar endpoint and verify the generated PDF uses the final dates. |
| **AC-07** Include both boundary dates | Covered | [T4](../tests/test_report_review.py#L101) | Uses local starts on both boundaries and excludes the preceding overnight start and the next day. |
| **AC-08** Allow single-day and longer periods | Partial | [T2](../tests/test_report_review.py#L72), [T4](../tests/test_report_review.py#L101), [T12](../tests/test_report_review.py#L275) | Single-day and multi-month periods are exercised. Submit wholly past and wholly future ranges against a fixed clock. |
| **AC-09** Validate dates before generation | Covered | [T3](../tests/test_report_review.py#L91) | All three exact field messages are checked before validation proceeds. |
| **AC-10** Handle an empty period | Partial | [T4](../tests/test_report_review.py#L101), [T7](../tests/test_report_review.py#L165) | Checks exact empty text and an empty final result. Assert no render or file creation and editable dates on the empty response. |
| **AC-11** Include entirely unstaffed activities | Covered | [T13](../tests/test_report_review.py#L312), [T15](../tests/test_report_review.py#L376) | A lone unstaffed occurrence produces a file and unstaffed rows appear in generated PDFs. |
| **AC-12** Default to the day of a single activity | Partial | [T2](../tests/test_report_review.py#L72), [T12](../tests/test_report_review.py#L275) | Checks the overnight start-day defaults and multiple same-day entries. Follow the single-activity link through calendar adjustment and generation. |
| **AC-13** Refresh a changed review | Covered | [T7](../tests/test_report_review.py#L165), [T8](../tests/test_report_review.py#L200), [T10](../tests/test_report_review.py#L240), [T2](../tests/test_report_review.py#L72) | Checks successive comparisons, prior and current checks, changed details, retry and the planning return destination. |
| **AC-14** Detect changes with equal totals | Covered | [T7](../tests/test_report_review.py#L165) | Detects replacement by name despite identical totals before releasing the schedule. |
| **AC-15** Check the impact on the selected period | Covered | [T8](../tests/test_report_review.py#L200) | Relevant external warning details trigger review even at equal counts. Irrelevant edits allow generation. |
| **AC-16** Recheck every generation attempt | Covered | [T7](../tests/test_report_review.py#L165), [T14](../tests/test_report_review.py#L362) | Each attempt compares with the latest successful review, including after a rendering failure. |
| **AC-17** Handle an empty period or failed final check | Partial | [T7](../tests/test_report_review.py#L165), [T10](../tests/test_report_review.py#L240) | Checks empty results, retry, the previous time and no checked schedule on failure. Assert retained dates and no file for both final outcomes. |
| **AC-18** Generate from the validated snapshot | Partial | [T7](../tests/test_report_review.py#L165), [T12](../tests/test_report_review.py#L275) | The detached schedule survives later edits and preview matches download. Mutate planning during rendering and inspect the resulting PDF against the final check. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_report_review.py`](../tests/test_report_review.py) | **T1** `test_coordinator_only_access_and_revocation`<br>**T2** `test_preselection_and_origin`<br>**T3** `test_field_errors_before_check`<br>**T4** `test_inclusive_belgian_starts_and_unstaffed_activities`<br>**T5** `test_fresh_check_shared_warning_and_external_context`<br>**T6** `test_failed_check_retains_period_and_retry`<br>**T7** `test_equal_count_replacement_and_repeated_checks`<br>**T8** `test_relevant_external_changes_and_irrelevant_edits`<br>**T9** `test_anonymised_identity_is_masked_in_former_review`<br>**T10** `test_final_failure_retries_against_last_success`<br>**T11** `test_period_session_and_invalid_baselines_require_fresh_review`<br>**T12** `test_download_exact_snapshot_and_printable_content`<br>**T13** `test_reload_rotates_credentials_and_leave_only_ends_one_tab`<br>**T14** `test_render_failure_rechecks_before_retry`<br>**T15** `test_long_schedule_uses_whole_activity_page_breaks`<br>**T16** `test_replacement_is_local_to_originating_flow` |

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

| Criterion | Coverage | Tests | Evidence and remaining checks |
| --- | --- | --- |
| **AC-01** Download the snapshot | Partial | [T4](../tests/test_report_review.py#L275) | Checks PDF content and its persistence after changes. Inspect the PDF for interactive actions that could edit planning. |
| **AC-02** Preserve previous copies | Partial | [T4](../tests/test_report_review.py#L275), [T12](../tests/test_report_review.py#L445) | The earlier download remains identical after replacement and deletion. Check both changes in a new PDF for the same period. |
| **AC-03** Use scheduled data | Covered | [T10](../tests/test_report_review.py#L424) | After source renaming or deletion, checks retained IDs and the copied names, assigned Volunteer and vacancy count in a new PDF. |
| **AC-04** Protect personal information | Partial | [T4](../tests/test_report_review.py#L275) | Checks one email and selected private labels. Seed identifiable availability, limits and internal IDs and verify their values are excluded for multiple people. |
| **AC-05** Restrict download access | Covered | [T6](../tests/test_report_review.py#L331), [T1](../tests/test_planning_checks.py#L150) | A former coordinator with Volunteer access cannot preview or download. Volunteers retain read access to planning. |
| **AC-06** Produce a printable Dutch PDF | Partial | [T4](../tests/test_report_review.py#L275), [T8](../tests/test_report_review.py#L376) | Checks Dutch content, A4 dimensions, filename, notice, page numbers and grouping. Verify the exact local generation timestamp, logo and absence of alternate formats. |
| **AC-07** Organise the schedule by date, activity and task | Partial | [T4](../tests/test_report_review.py#L275), [T8](../tests/test_report_review.py#L376) | Tests same-day order, overnight labels and task content. Verify chronological grouping across dates and a task with multiple assigned names. |
| **AC-08** Show shortages and keep warnings in the application | Partial | [T4](../tests/test_report_review.py#L275), [T3](../tests/test_report_review.py#L165) | Checks full and empty task text and warning exclusion. Inspect a partially filled PDF row and its distinct-occupant shortfall. |
| **AC-09** Download exactly what was previewed | Covered | [T4](../tests/test_report_review.py#L275) | Preview and download are byte-identical after a schedule change with rendering explicitly disabled. |
| **AC-10** Allow immediate download | Partial | [T4](../tests/test_report_review.py#L275) | Download succeeds before preview. Check that generation and download trigger no automatic distribution. |
| **AC-11** Keep no report archive | Partial | [T5](../tests/test_report_review.py#L312), [T9](../tests/test_report_review.py#L397) | Old tokens stop working. Check that no persistent PDF or history remains accessible to any coordinator after the flow ends. |
| **AC-12** Keep the same PDF through a refresh | Partial | [T5](../tests/test_report_review.py#L312), [T4](../tests/test_report_review.py#L275) | Resume preserves bytes without rendering. Exercise real refresh, preview toggling, repeated downloads and continued access throughout the valid session. |
| **AC-13** End access on departure or replacement | Partial | [T5](../tests/test_report_review.py#L312), [T9](../tests/test_report_review.py#L397) | API release and per-flow replacement are tested. Exercise actual navigation and tab closure, including before download, and verify no confirmation or restored access. |
| **AC-14** End access when authorisation ends | Partial | [T6](../tests/test_report_review.py#L331) | Covers role loss, sign-out, new sessions and direct denials. Expire the session and verify an open preview is cleared. |
| **AC-15** Retry a failed download | Covered | [T11](../tests/test_browser.py#L130) | Interrupts the first browser download. Retry saves identical bytes, keeps the displayed timestamp and calls the renderer only once overall. |
| **AC-16** Recover from an unavailable PDF | Partial | [T5](../tests/test_report_review.py#L312), [T6](../tests/test_report_review.py#L331) | Missing credentials yield 410. Verify the visible unavailable notice, both recovery actions and no silent regeneration. |
| **AC-17** Review current planning before regenerating | Partial | [T6](../tests/test_report_review.py#L331), [T4](../tests/test_report_review.py#L275) | Restart can lead to a fresh report. Assert retained endpoints, editable dates and a new review before generation. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_planning_checks.py`](../tests/test_planning_checks.py) | **T1** `test_operational_access_only` |
| [`tests/test_report_review.py`](../tests/test_report_review.py) | **T2** `test_coordinator_only_access_and_revocation`<br>**T3** `test_equal_count_replacement_and_repeated_checks`<br>**T4** `test_download_exact_snapshot_and_printable_content`<br>**T5** `test_reload_rotates_credentials_and_leave_only_ends_one_tab`<br>**T6** `test_access_ends_on_role_loss_logout_or_anonymisation`<br>**T7** `test_render_failure_rechecks_before_retry`<br>**T8** `test_long_schedule_uses_whole_activity_page_breaks`<br>**T9** `test_replacement_is_local_to_originating_flow`<br>**T10** `test_pdf_uses_scheduled_copies`<br>**T12** `test_full_planning_after_publication` |
| [`tests/test_browser.py`](../tests/test_browser.py) | **T11** `test_retry_download_keeps_original_pdf` |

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

| Criterion | Coverage | Tests | Evidence and remaining checks |
| --- | --- | --- |
| **AC-01** See the full schedule | Partial | [T6](../tests/test_epic3.py#L368), [T7](../tests/test_epic3.py#L409), [T10](../tests/test_epic6.py#L46) | Covers activity details and team data in separate views. As an unassigned Volunteer, inspect multiple types, other occupants and unstaffed tasks together in full planning. |
| **AC-02** See changes after publication | Covered | [T20](../tests/test_report_review.py#L445) | Reopening full planning shows the replacement and one of three positions filled. The deleted activity disappears while the earlier PDF stays unchanged. |
| **AC-03** Keep Volunteer access read-only | Covered | [T5](../tests/test_epic3.py#L302), [T1](../tests/test_assignments.py#L178), [T15](../tests/test_planning_checks.py#L150), [T17](../tests/test_report_review.py#L51) | Volunteer access is read-only across activity, assignment, validation and reporting paths. |
| **AC-04** Apply cumulative permissions | Covered | [T7](../tests/test_epic3.py#L409), [T8](../tests/test_epic3.py#L436) | A Coordinator alone can manage the full schedule while an Administrator alone receives 403. |
| **AC-05** Protect contact information | Partial | [T4](../tests/test_epic3.py#L214), [T13](../tests/test_planning_checks.py#L59) | Names appear in full planning and review hides email. Explicitly exclude other people’s addresses in the Volunteer full-schedule response. |
| **AC-06** Open the full schedule for the selected month | Partial | [T2](../tests/test_epic2.py#L243), [T6](../tests/test_epic3.py#L368), [T9](../tests/test_epic3.py#L473) | Month links, row details and position calculations are checked. Verify the default month, ordered local intervals and initial scroll after both tab switches. |
| **AC-07** Navigate between months | Partial | [T3](../tests/test_epic2.py#L289), [T9](../tests/test_epic3.py#L473), [T8](../tests/test_epic3.py#L436) | Checks controls, year boundaries and restricted scope options. Operate both arrows, direct selection and Vandaag and verify month and scroll. |
| **AC-08** Find activities with vacancies | Partial | [T7](../tests/test_epic3.py#L409), [T14](../tests/test_planning_checks.py#L89), [T11](../tests/test_epic6.py#L95) | Tests combined filters and unstaffed matches. Assert initial all-types selection and unchecked vacancy control on the Volunteer tab. |
| **AC-09** Inspect staffing by activity and task | Partial | [T4](../tests/test_epic3.py#L214), [T6](../tests/test_epic3.py#L368), [T13](../tests/test_planning_checks.py#L59) | Visible staffing counts and totals are sampled. Verify all levels, colour and text for full, partial and unstaffed tasks after expansion. |
| **AC-10** Explain empty results | Partial | [T7](../tests/test_epic3.py#L409), [T14](../tests/test_planning_checks.py#L89) | Empty-month text and a no-match fragment are checked. Match both complete messages on the Volunteer view. |
| **AC-11** Enforce role permissions in the shared overview | Partial | [T15](../tests/test_planning_checks.py#L150), [T16](../tests/test_planning_checks.py#L245), [T1](../tests/test_assignments.py#L178), [T17](../tests/test_report_review.py#L51) | Checks hidden controls and direct review denial. Inspect a Volunteer response for conflict data and test direct report generation while preserving dual-role access. |
| **AC-12** Keep full-schedule filters within Planning | Partial | [T11](../tests/test_epic6.py#L95), [T12](../tests/test_epic6.py#L117) | The selected filters survive a tab round trip and do not limit personal work. Change months on both tabs and use Vandaag after an empty result. |
| **AC-13** Reset filters on a new visit | Partial | [T11](../tests/test_epic6.py#L95) | A fresh unfiltered URL resets results. Leave and re-enter via navigation and repeat after sign-out and login to verify both control defaults. |
| **AC-14** Position the monthly list using visible activities | Partial | [T9](../tests/test_epic3.py#L473), [T7](../tests/test_epic3.py#L409) | Checks date-position calculations. Verify filtered browser scrolling, earlier row reachability and no automatic month advance, including Vandaag. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_assignments.py`](../tests/test_assignments.py) | **T1** `test_access_and_self_assignment` |
| [`tests/test_epic2.py`](../tests/test_epic2.py) | **T2** `test_ux203_profile_to_personal_planning`<br>**T3** `test_planning_tabs_share_month_picker_and_styles` |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | **T4** `test_us306_307_coverage`<br>**T5** `test_epic3_unauthorized_requests`<br>**T6** `test_us307_folded_summary_per_occurrence`<br>**T7** `test_ux307_scope_filters_and_totals`<br>**T8** `test_ux307_roles_and_full_coverage`<br>**T9** `test_ux307_initial_position` |
| [`tests/test_epic6.py`](../tests/test_epic6.py) | **T10** `test_one_disclosure_per_occurrence_and_one_day_across_overnight_tasks`<br>**T11** `test_full_filters_restored_without_hiding_personal_work`<br>**T12** `test_empty_shortcut_opens_month_while_tab_restores_range` |
| [`tests/test_planning_checks.py`](../tests/test_planning_checks.py) | **T13** `test_q504_badges_filter_and_summary`<br>**T14** `test_q503_filter_combinations_no_matches_and_empty_scope`<br>**T15** `test_operational_access_only`<br>**T16** `test_detail_permissions_and_failed_read` |
| [`tests/test_report_review.py`](../tests/test_report_review.py) | **T17** `test_coordinator_only_access_and_revocation`<br>**T20** `test_full_planning_after_publication` |
| [`tests/test_setup.py`](../tests/test_setup.py) | **T18** `test_belgian_formats` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | **T19** `test_assisted_planning` |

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

| Criterion | Coverage | Tests | Evidence and remaining checks |
| --- | --- | --- |
| **AC-01** Identify my work | Covered | [T8](../tests/test_epic6.py#L46), [T2](../tests/test_epic2.py#L243) | Personal rows distinguish assigned tasks and intervals from team details. |
| **AC-02** Show all assignments | Covered | [T8](../tests/test_epic6.py#L46) | Both personal tasks and the overnight Belgian dates and times appear in the summary. |
| **AC-03** Reflect changes | Partial | [T9](../tests/test_epic6.py#L77) | Removal updates the assisted view. Replace the signed-in person on one task, assign another and check their refreshed list against an earlier report. |
| **AC-04** Consult on behalf of a Volunteer | Partial | [T14](../tests/test_volunteers.py#L49), [T15](../tests/test_volunteers.py#L254), [T9](../tests/test_epic6.py#L77) | Checks the target’s name and current work alongside the signed-in actor. Verify the coordinator’s name specifically in the account menu. |
| **AC-05** Keep roles distinct | Covered | [T3](../tests/test_epic2.py#L272), [T15](../tests/test_volunteers.py#L254), [T5](../tests/test_epic3.py#L409) | Coordinator access includes assisted schedules but excludes a personal assignment view without Volunteer membership. |
| **AC-06** Open the personal tab and retain the month | Covered | [T2](../tests/test_epic2.py#L243), [T6](../tests/test_epic3.py#L436), [T10](../tests/test_epic6.py#L95) | Checks the current month, personal default for Volunteer membership and round-trip selection. |
| **AC-07** Navigate personal assignments | Partial | [T4](../tests/test_epic2.py#L289), [T2](../tests/test_epic2.py#L243), [T10](../tests/test_epic6.py#L95), [T7](../tests/test_epic3.py#L473) | Checks controls, month-specific data and filter isolation. Exercise all navigation controls and inspect position and absence of personal filters. |
| **AC-08** Read the schedule without expanding activities | Partial | [T8](../tests/test_epic6.py#L46) | The ordered groups separate personal rows from the team. Check each row’s activity, endpoints and task, then expand it in the browser. |
| **AC-09** Summarise distinct working days | Covered | [T8](../tests/test_epic6.py#L46), [T9](../tests/test_epic6.py#L77) | Checks distinct local days, absent, zero and positive maxima, the empty count and hidden validation warnings. |
| **AC-10** Recognise personal assignments in the full schedule | Partial | [T6](../tests/test_epic3.py#L436), [T2](../tests/test_epic2.py#L243), [T15](../tests/test_volunteers.py#L254) | Checks the personal cue and name text. Verify highlighted collapsed and expanded markup for the owner on every assigned task and the visual treatment. |
| **AC-11** Show an empty month | Covered | [T8](../tests/test_epic6.py#L46), [T12](../tests/test_epic6.py#L117) | Checks the empty text and same-month shortcut even when a wider range is retained. |
| **AC-12** Identify the assisted Volunteer | Covered | [T15](../tests/test_volunteers.py#L254), [T9](../tests/test_epic6.py#L77) | Both tabs use the assisted identity, banner, stop control, summary and highlights without the owner suffix. |
| **AC-13** Keep the personal view read-only | Partial | [T2](../tests/test_epic2.py#L243), [T9](../tests/test_epic6.py#L77) | POST is denied and management is absent. Assert no accept, decline, replacement, swap or sign-up controls, including for a dual-role viewer. |
| **AC-14** Position the month using personal assignments | Partial | [T7](../tests/test_epic3.py#L473), [T10](../tests/test_epic6.py#L95) | Checks the shared position algorithm and filter independence. Verify scrolling for the selected person, earlier rows, Vandaag and no month advance. |
| **AC-15** Open my schedule from my profile | Covered | [T2](../tests/test_epic2.py#L243) | Checks the month-specific profile link, current-month fallback and read-only personal endpoint. |
| **AC-16** Use the planning shortcuts during assistance | Partial | [T1](../tests/test_epic2.py#L228), [T15](../tests/test_volunteers.py#L254), [T9](../tests/test_epic6.py#L77) | Checks month-specific links, identities and read-only responses. Follow both shortcuts without a month and assert the current Belgian month. |
| **AC-17** Show one shared detail section per occurrence | Partial | [T8](../tests/test_epic6.py#L46) | Checks one team section, two personal tasks, both highlights and one day. Toggle it and verify collapsing hides only the team section. |
| **AC-18** Expand separate occurrences independently | Partial | [T8](../tests/test_epic6.py#L46) | Two same-name groups count as one day. Expand both, collapse one and verify independent state and stable occurrence identity. |

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic2.py`](../tests/test_epic2.py) | **T1** `test_assisted_period_navigation`<br>**T2** `test_ux203_profile_to_personal_planning`<br>**T3** `test_ux203_comparison_does_not_grant_personal_access`<br>**T4** `test_planning_tabs_share_month_picker_and_styles` |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | **T5** `test_ux307_scope_filters_and_totals`<br>**T6** `test_ux307_roles_and_full_coverage`<br>**T7** `test_ux307_initial_position` |
| [`tests/test_epic6.py`](../tests/test_epic6.py) | **T8** `test_one_disclosure_per_occurrence_and_one_day_across_overnight_tasks`<br>**T9** `test_assisted_month_uses_target_and_current_data`<br>**T10** `test_full_filters_restored_without_hiding_personal_work`<br>**T11** `test_month_failure_offers_retry_without_false_zero`<br>**T12** `test_empty_shortcut_opens_month_while_tab_restores_range` |
| [`tests/test_setup.py`](../tests/test_setup.py) | **T13** `test_belgian_formats` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | **T14** `test_us110`<br>**T15** `test_assisted_planning` |

[Back to index](#user-story-implementation-index)
