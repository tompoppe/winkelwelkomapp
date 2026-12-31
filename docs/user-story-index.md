# User story implementation index

Use the story ID to jump to the implementation and tests. Each story links to its local specification. Paths are relative to the repository root.

| Story | User story | First place to look |
| --- | --- | --- |
| [US-101](#us-101) | Create my account | [`accounts.views.register`](../src/accounts/views.py) |
| [US-102](#us-102) | Approve or reject a registration | [`accounts.management_views.registrations`](../src/accounts/management_views.py) |
| [US-103](#us-103) | Delete or anonymise a user account | [`accounts.management_views.remove`](../src/accounts/management_views.py) |
| [US-104](#us-104) | Assign a role | [`accounts.management_views.manage`](../src/accounts/management_views.py) |
| [US-105](#us-105) | Remove a role | [`accounts.management_views.manage`](../src/accounts/management_views.py) |
| [US-106](#us-106) | View my Volunteer profile | [`volunteers.views.work`](../src/volunteers/views.py) |
| [US-107](#us-107) | Find users and view their profiles | [`volunteers.views.directory`](../src/volunteers/views.py) |
| [US-108](#us-108) | View my account details | [`accounts.views.account`](../src/accounts/views.py) |
| [US-109](#us-109) | Apply permissions across roles (retired) | [`accounts.roles.permissions`](../src/accounts/roles.py) |
| [US-110](#us-110) | Act on behalf of a Volunteer | [`volunteers.views.work`](../src/volunteers/views.py) |
| [US-111](#us-111) | Log in to the shared landing page | [`accounts.views.sign_in`](../src/accounts/views.py) |
| [US-112](#us-112) | Reset my forgotten password | [`accounts.views.recovery`](../src/accounts/views.py) |
| [US-201](#us-201) | Maintain task eligibility | [`volunteers.forms.TasksForm`](../src/volunteers/forms.py) |
| [US-202](#us-202) | Maintain monthly commitment | [`volunteers.forms.AvailabilityForm.clean_changes`](../src/volunteers/forms.py) |
| [US-203](#us-203) | View monthly assignment comparison | [`volunteers.views.load_month`](../src/volunteers/views.py) |
| [US-301](#us-301) | Create an activity | [`activities.views.create`](../src/activities/views.py) |
| [US-302](#us-302) | Maintain an activity | [`activities.views.detail`](../src/activities/views.py) |
| [US-303](#us-303) | Schedule activity dates | [`activities.services.create_batch`](../src/activities/services.py) |
| [US-304](#us-304) | Maintain scheduled dates | [`activities.views.move`](../src/activities/views.py) |
| [US-305](#us-305) | Define required tasks | [`activities.services.configuration`](../src/activities/services.py) |
| [US-306](#us-306) | Define staffing requirements | [`activities.services.change_staffing`](../src/activities/services.py) |
| [US-307](#us-307) | View activity overview | [`planning.overview.review`](../src/planning/overview.py) |
| [US-308](#us-308) | Delete an activity | [`activities.views.remove`](../src/activities/views.py) |
| [US-401](#us-401) | Register available dates | [`volunteers.forms.AvailabilityForm.clean`](../src/volunteers/forms.py) |
| [US-402](#us-402) | Withdraw available dates | [`volunteers.views.update`](../src/volunteers/views.py) |
| [US-403](#us-403) | Maintain availability for a Volunteer | [`volunteers.views.work`](../src/volunteers/views.py) |
| [US-501](#us-501) | Assign a Volunteer to a task | [`planning.views.assignment_page`](../src/planning/views.py) |
| [US-502](#us-502) | Remove or replace a Volunteer | [`planning.assignments.apply_change`](../src/planning/assignments.py) |
| [US-503](#us-503) | Check task coverage and identify shortages | [`planning.checks.check_activities`](../src/planning/checks.py) |
| [US-504](#us-504) | Check availability and monthly commitments | [`validation.planning.Workload.warnings`](../src/validation/planning.py) |
| [US-505](#us-505) | Review assignment conflicts | [`planning.checks.PlanningCheck.detail`](../src/planning/checks.py) |
| [US-601](#us-601) | Generate a planning report | [`reporting.views.report`](../src/reporting/views.py) |
| [US-602](#us-602) | Download a planning report | [`reporting.views.file_action`](../src/reporting/views.py) |
| [US-603](#us-603) | Consult the full current planning | [`planning.overview.review`](../src/planning/overview.py) |
| [US-604](#us-604) | Consult my current assignments | [`planning.overview.personal_schedule`](../src/planning/overview.py) |

## Shared code

- [URL routing](../src/config/urls.py) connects the views below. [Base layout](../src/templates/base.html), [shared browser behavior](../src/static/app.js) and [styles](../src/static/landing.css) apply across screens.
- Private routes use [`protected`](../src/accounts/access.py) and its nested `decorate` and `checked` functions. [`roles` and `permissions`](../src/accounts/roles.py) resolve the actor’s current grants. [`access_state`](../src/accounts/views.py) and [`checkAccess`](../src/static/app.js) detect changes on open pages.
- [`coordinator`](../src/activities/views.py) and its nested `decorate` and `checked` functions guard activity management, assignment changes and reports.
- [Shared pytest fixtures](../tests/conftest.py) provide `person`, `admin` and `task`. Test lists group collected test functions by file. Parameterized cases share one entry. A test can exercise several stories.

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

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_accounts.py`](../tests/test_accounts.py) | `test_us101_102_registration`<br>`test_us103_reconfirm_and_reserve`<br>`test_us103_self_removal` |
| [`tests/test_setup.py`](../tests/test_setup.py) | `test_local_accounts` |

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

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_accounts.py`](../tests/test_accounts.py) | `test_us101_102_registration` |
| [`tests/test_domain.py`](../tests/test_domain.py) | `test_q004_pending` |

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

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_accounts.py`](../tests/test_accounts.py) | `test_us103_reconfirm_and_reserve`<br>`test_us103_self_removal` |
| [`tests/test_domain.py`](../tests/test_domain.py) | `test_us104_105_profile_restoration_and_assignment_protection` |
| [`tests/test_epic4.py`](../tests/test_epic4.py) | `test_us403_anonymisation_clears_target` |
| [`tests/test_report_review.py`](../tests/test_report_review.py) | `test_anonymised_identity_is_masked_in_former_review`<br>`test_access_ends_on_role_loss_logout_or_anonymisation` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | `test_us107_anonymised_profiles` |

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

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_accounts.py`](../tests/test_accounts.py) | `test_bootstrap`<br>`test_us104_105_111` |
| [`tests/test_domain.py`](../tests/test_domain.py) | `test_us104_105_profile_restoration_and_assignment_protection`<br>`test_q004_pending` |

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

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_accounts.py`](../tests/test_accounts.py) | `test_us104_105_111`<br>`test_us105_self_demotion` |
| [`tests/test_assignments.py`](../tests/test_assignments.py) | `test_stale_interval_role_loss_and_unavailable_list` |
| [`tests/test_domain.py`](../tests/test_domain.py) | `test_us104_105_profile_restoration_and_assignment_protection`<br>`test_us105_last_administrator` |
| [`tests/test_epic2.py`](../tests/test_epic2.py) | `test_us203_retained_profile`<br>`test_assistance_access_ends_on_role_loss` |
| [`tests/test_report_review.py`](../tests/test_report_review.py) | `test_coordinator_only_access_and_revocation`<br>`test_access_ends_on_role_loss_logout_or_anonymisation` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | `test_directory_does_not_present_removed_volunteer_role_as_current`<br>`test_removed_staff_profile_links`<br>`test_us106_107_108` |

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

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic2.py`](../tests/test_epic2.py) | `test_us203_live_comparison` |
| [`tests/test_profile_panel.py`](../tests/test_profile_panel.py) | `test_tasks_tab`<br>`test_combined_months` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | `test_us106_107_108` |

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

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic2.py`](../tests/test_epic2.py) | `test_us203_retained_profile`<br>`test_ux203_comparison_does_not_grant_personal_access` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | `test_us106_107_108`<br>`test_us107_independent_fields`<br>`test_us107_search_all_accounts`<br>`test_us107_profile_links`<br>`test_us107_anonymised_profiles`<br>`test_directory_does_not_present_removed_volunteer_role_as_current`<br>`test_removed_staff_profile_links`<br>`test_readonly_volunteer_tabs` |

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

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | `test_us106_107_108`<br>`test_us110` |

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

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_accounts.py`](../tests/test_accounts.py) | `test_us109_111_combined` |
| [`tests/test_assignments.py`](../tests/test_assignments.py) | `test_access_and_self_assignment` |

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

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_assignments.py`](../tests/test_assignments.py) | `test_access_and_self_assignment` |
| [`tests/test_epic2.py`](../tests/test_epic2.py) | `test_assistance_access_ends_on_role_loss`<br>`test_assisted_period_navigation`<br>`test_ux203_comparison_does_not_grant_personal_access` |
| [`tests/test_epic4.py`](../tests/test_epic4.py) | `test_us403_failure_retry_and_access`<br>`test_us403_anonymisation_clears_target` |
| [`tests/test_epic6.py`](../tests/test_epic6.py) | `test_assisted_month_uses_target_and_current_data` |
| [`tests/test_planning_checks.py`](../tests/test_planning_checks.py) | `test_operational_access_only` |
| [`tests/test_profile_panel.py`](../tests/test_profile_panel.py) | `test_assisted_combined_draft` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | `test_us110`<br>`test_personal_isolation`<br>`test_us107_anonymised_profiles`<br>`test_assisted_calendar`<br>`test_assisted_planning`<br>`test_readonly_volunteer_tabs`<br>`test_us106_107_108` |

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

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_accounts.py`](../tests/test_accounts.py) | `test_bootstrap`<br>`test_us101_102_registration`<br>`test_us103_self_removal`<br>`test_us104_105_111`<br>`test_us109_111_combined`<br>`test_us111_invalid`<br>`test_us105_self_demotion`<br>`test_us111_missing_fields`<br>`test_us112` |
| [`tests/test_report_review.py`](../tests/test_report_review.py) | `test_access_ends_on_role_loss_logout_or_anonymisation` |
| [`tests/test_setup.py`](../tests/test_setup.py) | `test_landing`<br>`test_local_accounts` |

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

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_accounts.py`](../tests/test_accounts.py) | `test_us112`<br>`test_us112_expiry_and_q004`<br>`test_q003_delivery_failure` |
| [`tests/test_mail.py`](../tests/test_mail.py) | `test_preview_stays_local_with_gmail_configured`<br>`test_gmail_self_send`<br>`test_gmail_rejection`<br>`test_gmail_diagnostics`<br>`test_dns_failure`<br>`test_local_error_is_separate`<br>`test_quit_failure_after_acceptance`<br>`test_implicit_tls`<br>`test_no_credentials_without_tls`<br>`test_external_recipient`<br>`test_invalid_recipient_rejected_before_connection`<br>`test_recipient_requires_explicit_send` |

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

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_assignments.py`](../tests/test_assignments.py) | `test_retained_identity_and_empty_states` |
| [`tests/test_domain.py`](../tests/test_domain.py) | `test_default_provisioning` |
| [`tests/test_epic2.py`](../tests/test_epic2.py) | `test_us201_configuration_changes`<br>`test_failed_writes`<br>`test_us201_atomic_replacement` |
| [`tests/test_profile_panel.py`](../tests/test_profile_panel.py) | `test_tasks_tab` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | `test_us110` |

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

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic2.py`](../tests/test_epic2.py) | `test_us202_period_and_removal`<br>`test_us202_invalid_input`<br>`test_failed_writes`<br>`test_assistance_access_ends_on_role_loss`<br>`test_assisted_period_navigation` |
| [`tests/test_profile_panel.py`](../tests/test_profile_panel.py) | `test_combined_months`<br>`test_bad_limit_rejects_all_edits`<br>`test_stale_month_and_failed_write`<br>`test_assisted_combined_draft` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | `test_us110` |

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

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic2.py`](../tests/test_epic2.py) | `test_us203_live_comparison`<br>`test_us203_retained_profile`<br>`test_us203_partial_failure`<br>`test_assisted_period_navigation`<br>`test_ux203_profile_to_personal_planning`<br>`test_ux203_comparison_does_not_grant_personal_access` |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | `test_us302_304_removed_sources_and_monthly_counts`<br>`test_us308_same_day` |
| [`tests/test_epic4.py`](../tests/test_epic4.py) | `test_us402_overnight_and_restoration` |
| [`tests/test_epic6.py`](../tests/test_epic6.py) | `test_one_disclosure_per_occurrence_and_one_day_across_overnight_tasks`<br>`test_month_failure_offers_retry_without_false_zero` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | `test_us107_independent_fields`<br>`test_readonly_volunteer_tabs` |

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

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_domain.py`](../tests/test_domain.py) | `test_default_provisioning` |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | `test_us301_303_305_batch_preview_and_snapshots`<br>`test_us301_q010_configuration_blocked_at_save`<br>`test_us301_q011_review_again`<br>`test_us305_tampering_and_batch_rollback`<br>`test_epic3_unauthorized_requests`<br>`test_us301_broken_configuration_retry_keeps_batch`<br>`test_us303_clock_changes`<br>`test_us303_exact_duplicate_only` |
| [`tests/test_epic3_concurrency.py`](../tests/test_epic3_concurrency.py) | `test_competing_coordinators` |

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

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | `test_us302_304_removed_sources_and_monthly_counts`<br>`test_epic3_unauthorized_requests`<br>`test_us302_306_308_identity_and_stale_routes`<br>`test_ux307_return_after_management`<br>`test_us306_307_coverage` |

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

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | `test_us301_303_305_batch_preview_and_snapshots`<br>`test_us305_tampering_and_batch_rollback`<br>`test_us303_clock_changes`<br>`test_us303_exact_duplicate_only`<br>`test_epic3_unauthorized_requests`<br>`test_us301_broken_configuration_retry_keeps_batch` |
| [`tests/test_setup.py`](../tests/test_setup.py) | `test_belgian_formats` |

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

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | `test_us302_304_removed_sources_and_monthly_counts`<br>`test_epic3_unauthorized_requests` |
| [`tests/test_epic3_concurrency.py`](../tests/test_epic3_concurrency.py) | `test_competing_coordinators` |
| [`tests/test_setup.py`](../tests/test_setup.py) | `test_belgian_formats` |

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

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_domain.py`](../tests/test_domain.py) | `test_default_provisioning` |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | `test_us301_303_305_batch_preview_and_snapshots`<br>`test_us301_q010_configuration_blocked_at_save`<br>`test_us301_q011_review_again`<br>`test_us305_tampering_and_batch_rollback`<br>`test_epic3_unauthorized_requests` |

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

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_domain.py`](../tests/test_domain.py) | `test_default_provisioning` |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | `test_us301_303_305_batch_preview_and_snapshots`<br>`test_us301_q011_review_again`<br>`test_us306_307_coverage`<br>`test_us306_duplicate_references`<br>`test_us306_stale_assignment`<br>`test_epic3_unauthorized_requests`<br>`test_us302_306_308_identity_and_stale_routes` |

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

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | `test_us306_307_coverage`<br>`test_us306_duplicate_references`<br>`test_epic3_unauthorized_requests`<br>`test_us307_read_failure_is_not_empty`<br>`test_us307_folded_summary_per_occurrence`<br>`test_us307_folded_fully_staffed`<br>`test_ux307_scope_filters_and_totals`<br>`test_ux307_roles_and_full_coverage`<br>`test_ux307_return_after_management`<br>`test_ux307_initial_position` |
| [`tests/test_report_review.py`](../tests/test_report_review.py) | `test_preselection_and_origin` |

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

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | `test_us308_rollback_then_delete`<br>`test_us308_same_day`<br>`test_epic3_unauthorized_requests`<br>`test_us302_306_308_identity_and_stale_routes` |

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

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic4.py`](../tests/test_epic4.py) | `test_us401_402_empty_register_and_withdraw_last`<br>`test_us401_invalid_batch_is_atomic`<br>`test_us401_402_midnight_revalidation`<br>`test_us402_overnight_and_restoration`<br>`test_us401_load_failure_is_not_an_empty_calendar` |
| [`tests/test_profile_panel.py`](../tests/test_profile_panel.py) | `test_combined_months`<br>`test_bad_limit_rejects_all_edits`<br>`test_stale_month_and_failed_write` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | `test_personal_isolation`<br>`test_assisted_calendar` |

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

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic4.py`](../tests/test_epic4.py) | `test_us401_402_empty_register_and_withdraw_last`<br>`test_us401_402_midnight_revalidation`<br>`test_us402_overnight_and_restoration`<br>`test_br007_groups_by_belgian_day_and_volunteer` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | `test_assisted_calendar` |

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

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic4.py`](../tests/test_epic4.py) | `test_us403_failure_retry_and_access`<br>`test_us403_anonymisation_clears_target`<br>`test_us403_confirmation_escapes_display_name` |
| [`tests/test_profile_panel.py`](../tests/test_profile_panel.py) | `test_assisted_combined_draft` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | `test_us110`<br>`test_assisted_calendar` |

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

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_assignments.py`](../tests/test_assignments.py) | `test_assign_with_projected_warnings`<br>`test_retained_identity_and_empty_states`<br>`test_access_and_self_assignment`<br>`test_same_activity_preview_and_filtered_return`<br>`test_stale_interval_role_loss_and_unavailable_list`<br>`test_preview_overlap_across_belgian_midnight` |
| [`tests/test_epic3_concurrency.py`](../tests/test_epic3_concurrency.py) | `test_competing_coordinators` |
| [`tests/test_epic5.py`](../tests/test_epic5.py) | `test_preview_tracks_distinct_days_and_independent_changes`<br>`test_saved_snapshot_and_preview_match_without_writes`<br>`test_restricted_preview_distinguishes_empty_from_unloaded`<br>`test_same_day_nonoverlapping_tasks_and_same_task_on_different_dates` |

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

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_assignments.py`](../tests/test_assignments.py) | `test_replace_atomic_and_preserve_original`<br>`test_replace_stale_candidate_and_mismatched_confirmation`<br>`test_remove_confirm_cancel_and_restore_scope`<br>`test_access_and_self_assignment`<br>`test_stale_interval_role_loss_and_unavailable_list`<br>`test_duplicate_occupants_are_displayed_once` |
| [`tests/test_epic3_concurrency.py`](../tests/test_epic3_concurrency.py) | `test_competing_coordinators` |
| [`tests/test_epic5.py`](../tests/test_epic5.py) | `test_preview_tracks_distinct_days_and_independent_changes`<br>`test_saved_snapshot_and_preview_match_without_writes`<br>`test_restricted_preview_distinguishes_empty_from_unloaded`<br>`test_same_day_nonoverlapping_tasks_and_same_task_on_different_dates` |
| [`tests/test_planning_checks.py`](../tests/test_planning_checks.py) | `test_correction_returns_to_current_results`<br>`test_replace_from_warning_preserves_other_issues` |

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

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | `test_ux307_scope_filters_and_totals`<br>`test_us306_307_coverage`<br>`test_us307_folded_fully_staffed` |
| [`tests/test_planning_checks.py`](../tests/test_planning_checks.py) | `test_q503_filter_combinations_no_matches_and_empty_scope`<br>`test_recheck_changes_and_failure`<br>`test_operational_access_only` |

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

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_assignments.py`](../tests/test_assignments.py) | `test_assign_with_projected_warnings` |
| [`tests/test_epic4.py`](../tests/test_epic4.py) | `test_us402_overnight_and_restoration`<br>`test_br007_groups_by_belgian_day_and_volunteer` |
| [`tests/test_epic5.py`](../tests/test_epic5.py) | `test_q504_shared_warnings_are_counted_once`<br>`test_duplicate_references_do_not_multiply_conflicts`<br>`test_repeated_hour_uses_instants_and_belgian_date`<br>`test_scope_uses_entire_month_and_counts_people_independently`<br>`test_saved_snapshot_and_preview_match_without_writes`<br>`test_preview_tracks_distinct_days_and_independent_changes`<br>`test_same_day_nonoverlapping_tasks_and_same_task_on_different_dates`<br>`test_restricted_preview_distinguishes_empty_from_unloaded` |
| [`tests/test_planning_checks.py`](../tests/test_planning_checks.py) | `test_q504_badges_filter_and_summary`<br>`test_recheck_changes_and_failure`<br>`test_operational_access_only`<br>`test_hidden_assignment_review_and_shared_issues`<br>`test_detail_permissions_and_failed_read` |
| [`tests/test_report_review.py`](../tests/test_report_review.py) | `test_fresh_check_shared_warning_and_external_context` |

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

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_assignments.py`](../tests/test_assignments.py) | `test_assign_with_projected_warnings`<br>`test_same_activity_preview_and_filtered_return`<br>`test_duplicate_occupants_are_displayed_once`<br>`test_preview_overlap_across_belgian_midnight` |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | `test_us306_duplicate_references` |
| [`tests/test_epic5.py`](../tests/test_epic5.py) | `test_q504_shared_warnings_are_counted_once`<br>`test_cross_year_overlap_includes_context_without_unrelated_warnings`<br>`test_duplicate_references_do_not_multiply_conflicts`<br>`test_each_overlapping_pair_once_and_touching_intervals_are_separate`<br>`test_repeated_hour_uses_instants_and_belgian_date`<br>`test_saved_snapshot_and_preview_match_without_writes`<br>`test_same_day_nonoverlapping_tasks_and_same_task_on_different_dates`<br>`test_preview_tracks_distinct_days_and_independent_changes` |
| [`tests/test_planning_checks.py`](../tests/test_planning_checks.py) | `test_q504_badges_filter_and_summary`<br>`test_external_overlap_single_and_range`<br>`test_recheck_changes_and_failure`<br>`test_operational_access_only`<br>`test_hidden_assignment_review_and_shared_issues`<br>`test_outside_assignment_has_own_explanations`<br>`test_correction_returns_to_current_results`<br>`test_detail_permissions_and_failed_read`<br>`test_q505_logical_assignment_counts`<br>`test_replace_from_warning_preserves_other_issues` |
| [`tests/test_report_review.py`](../tests/test_report_review.py) | `test_fresh_check_shared_warning_and_external_context`<br>`test_relevant_external_changes_and_irrelevant_edits` |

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

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_report_review.py`](../tests/test_report_review.py) | `test_coordinator_only_access_and_revocation`<br>`test_preselection_and_origin`<br>`test_field_errors_before_check`<br>`test_inclusive_belgian_starts_and_unstaffed_activities`<br>`test_fresh_check_shared_warning_and_external_context`<br>`test_failed_check_retains_period_and_retry`<br>`test_equal_count_replacement_and_repeated_checks`<br>`test_relevant_external_changes_and_irrelevant_edits`<br>`test_anonymised_identity_is_masked_in_former_review`<br>`test_final_failure_retries_against_last_success`<br>`test_period_session_and_invalid_baselines_require_fresh_review`<br>`test_download_exact_snapshot_and_printable_content`<br>`test_render_failure_rechecks_before_retry`<br>`test_replacement_is_local_to_originating_flow` |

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

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_report_review.py`](../tests/test_report_review.py) | `test_coordinator_only_access_and_revocation`<br>`test_download_exact_snapshot_and_printable_content`<br>`test_reload_rotates_credentials_and_leave_only_ends_one_tab`<br>`test_access_ends_on_role_loss_logout_or_anonymisation`<br>`test_render_failure_rechecks_before_retry`<br>`test_long_schedule_uses_whole_activity_page_breaks`<br>`test_replacement_is_local_to_originating_flow` |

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

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic2.py`](../tests/test_epic2.py) | `test_planning_tabs_share_month_picker_and_styles` |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | `test_ux307_scope_filters_and_totals`<br>`test_ux307_roles_and_full_coverage`<br>`test_ux307_initial_position` |
| [`tests/test_epic6.py`](../tests/test_epic6.py) | `test_full_filters_restored_without_hiding_personal_work`<br>`test_empty_shortcut_opens_month_while_tab_restores_range` |
| [`tests/test_setup.py`](../tests/test_setup.py) | `test_belgian_formats` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | `test_assisted_planning` |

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

**Tests**

| Test file | Test functions |
| --- | --- |
| [`tests/test_epic2.py`](../tests/test_epic2.py) | `test_ux203_profile_to_personal_planning`<br>`test_ux203_comparison_does_not_grant_personal_access`<br>`test_planning_tabs_share_month_picker_and_styles` |
| [`tests/test_epic3.py`](../tests/test_epic3.py) | `test_ux307_initial_position` |
| [`tests/test_epic6.py`](../tests/test_epic6.py) | `test_one_disclosure_per_occurrence_and_one_day_across_overnight_tasks`<br>`test_assisted_month_uses_target_and_current_data`<br>`test_full_filters_restored_without_hiding_personal_work`<br>`test_month_failure_offers_retry_without_false_zero`<br>`test_empty_shortcut_opens_month_while_tab_restores_range` |
| [`tests/test_setup.py`](../tests/test_setup.py) | `test_belgian_formats` |
| [`tests/test_volunteers.py`](../tests/test_volunteers.py) | `test_assisted_planning`<br>`test_us110` |

[Back to index](#user-story-implementation-index)
