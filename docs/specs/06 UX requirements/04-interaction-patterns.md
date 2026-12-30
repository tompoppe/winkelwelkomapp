# 04 — Interaction patterns

[UX index](README.md) · [Navigation model](03-navigation-model.md) · [Screen layouts](Screen%20layouts/README.md)

## Forms, feedback and recovery

The interface uses Dutch (Belgium), Monday-first calendars, Belgian dates and 24-hour times. Display dates use `dd/mm/yyyy` and times use `HH:mm`. Native date and month controls can follow browser conventions. Day and month membership use the start in Europe/Brussels, including overnight work. See [localization](../07%20Non-functional%20requirements/localization.md).

- [Shared fields](../../../src/templates/fields.html) render form-wide errors once. Otherwise a failed form shows Controleer de ingevulde gegevens. Field messages stay with the relevant inputs. [app.js](../../../src/static/app.js) focuses the first marked invalid field or the input following a non-field alert where available.
- On submission, mark the form busy and show a status such as Even geduld…, Planning laden…, Planning controleren… or Rapport aanmaken…. Block repeated submission while busy. Offline submission shows Verbinding verbroken. Availability keeps the local draft and has its own recovery controls.
- Success messages use status regions. Failures use alerts with context-specific retry, reload or return links. Search submits by name. Clearing the native search field can submit an empty search. Filter wissen restores the directory.
- [Sign-in](Screen%20layouts/S01-login.md) separates bad credentials from missing access after authentication. [Recovery](Screen%20layouts/S03-recover.md) gives the same mailbox response even when delivery fails. The link opens a separate validation step before password entry.

## Confirmations and unsaved work

| Action | Behaviour |
| --- | --- |
| [Registration decision](Screen%20layouts/S13-review.md) | The review buttons post the decision directly. Annuleren returns to the queue. |
| [Role change](Screen%20layouts/S15-manage.md) | Show affected access before posting and recheck the preview. Block removal of the final Administrator. |
| [Account removal](Screen%20layouts/S19-delete-account.md) | Show deletion or anonymisation according to assignments. Focus Annuleren first. Block both operations for the final Administrator. |
| [Activity deletion](Screen%20layouts/S43-delete-activity.md) | Review the interval and dependent data. Focus Annuleren first. Only the destructive button commits deletion. |
| Unsaved edits | Tracked edits invoke the browser’s leave guard. Changing the standalone limit month can prompt to discard changes. In the availability editor, switching people prompts when dirty. Stoppen clears the guard and returns to the directory. |
| [Assignment changes](Screen%20layouts/S45-assign.md) | Review the task context and confirm the chosen operation. Cancel leaves staffing unchanged. If the result is uncertain, load current assignments before retrying. |

## Volunteer data

1. In [Beschikbaarheid](Screen%20layouts/S26-profile.md), select today or a later date. Select it again to withdraw. Previous dates are disabled. Month changes retain the draft and refresh the relevant limit. The editable calendar requires JavaScript.
2. Enter a nonnegative whole number. Zero means no working days. No saved limit means no maximum. Confirm Maandlimiet verwijderen to stage removal. Verwijdering ongedaan maken reverses it before saving. Compare saved values with distinct assigned start dates, counting several tasks on one day once.
3. Review the unsaved changes count. Opslaan saves dates and edited limits across months together. Annuleren restores the saved values. Failed saves retain the edits where possible. A conflicting saved value requires review. Withdrawal preserves assignments and working-day counts and can produce availability warnings.
4. [Taken](Screen%20layouts/S27-tasks.md) has its own save action. Eligibility changes affect future choices. [Assistance](Screen%20layouts/S29-assist.md) applies edits to the named Volunteer. Directory views remain read-only.

See [calendar logic](../../../src/static/calendar.js), [limit drafts](../../../src/static/profile.js), [form checks](../../../src/volunteers/forms.py) and [Q-016 through Q-020](../../questions.md).

## Planning and activities

- The initial month is the current one. Position at the first visible start today or later, falling back to the last row in the current month. Other months start at the first result. Arrows, the month field and Vandaag change the selection.
- [Personal planning](Screen%20layouts/S31-personal.md) keeps personal tasks visible in each collapsed summary. Expand to see the team. [Full planning](Screen%20layouts/S35-planning.md) starts collapsed. Alles uitklappen and Alles inklappen apply to occurrence rows. Totals include collapsed rows.
- Type, open-place and Coordinator warning filters combine. Changes submit immediately. Filters wissen clears filters within the scope. Full-view filters survive tab and month changes without affecting personal rows. Choosing a different personal month resets an earlier range or single-activity scope.
- Coordinators can select an occurrence or an inclusive range. Editing the range hides stale results. Use Tonen to display the list. [Planning script](../../../src/static/planning.js) restores expansion, scroll and focus on explicit management return. If the originating task vanished, focus returns to the planning heading.
- [Add activity](Screen%20layouts/S39-create.md) uses one reviewed configuration for all selected dates. Repeated dates collapse to one. Reject ambiguous or nonexistent local times, an end at or before the start and an identical type/start/end combination. A failed date blocks the batch. [Rescheduling](Screen%20layouts/S41-move.md) uses explicit start and end dates. [Staffing](Screen%20layouts/S42-staff.md) previews the shortfall and rechecks the occupied count on save. See [activity validation](../../../src/activities/services.py).

## Checks, assignments and reports

[Controleresultaten](Screen%20layouts/S48-results.md) covers the whole chosen scope, including relevant links outside it. Opening or refreshing full Coordinator planning checks saved data automatically. Controleer planning runs the explicit review. Filters affect displayed rows and list totals. Open places are counted separately from unique warnings.

[Six categories](../../../src/planning/checks.py) cover unavailability, exceeded monthly maximum, several tasks in one occurrence, several occurrences on one day, overlapping activities and duplicate assignments within a task. Under [Q-021](../../questions.md), several tasks in one occurrence alone do not trigger the same-day warning. Expand a nonzero category and follow an assignment link to inspect all its issues.

[Candidate selection](../../../src/planning/assignments.py) requires current Volunteer status and matching eligibility. Warnings allow a manual choice. The server rechecks the change. Replacement maintains occupancy. Removal creates a vacancy even when duplicate links for one occupant are cleared together. The returned status includes staffing, affected monthly totals and warnings.

[Report review](Screen%20layouts/S52-report-review.md) covers all starts in the selected period independently of filters. Final comparison can return a refreshed review before generation. A stable check produces a Dutch A4 snapshot grouped by day and activity with task, names and open places, a generation time and numbered pages. See [PDF layout](../../../src/reporting/pdf.py).

[Preview and download](Screen%20layouts/S55-ready.md) share the temporary file. Save it before leaving. Report tabs are independent. Signing out, session expiry or losing Coordinator access ends access across tabs. Anonymisation invalidates affected PDFs and masks previous comparison names. Downloaded copies remain unchanged. See [report controls](../../../src/static/report.js) and [Q-022 through Q-025](../../questions.md).
