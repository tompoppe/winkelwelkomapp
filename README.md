# Winkel Welkom

Local development setup for the Dutch-language Django application. Epic 1 covers registration, roles, profiles, assistance, sign-in and password recovery. See [technical architecture](docs/specs/08%20Technical%20architecture/technical-architecture.md).

## Install on macOS

Use Git and CPython 3.13 with SQLite support (tested on Apple Silicon with 3.13.11). Start in the repository root. A clean checkout can still reuse an existing database if the data directory already exists.

By default, SQLite lives in a sibling folder named after the checkout with `db` appended. For `~/gits/winkelwelkomapp`, the file is `~/gits/winkelwelkomappdb/db.sqlite3`. The Django secret remains in `~/.local/share/winkelwelkom/dev/secret.key`.

For a separate installation, choose an empty, private directory outside Git and cloud sync. Set the override before the first migration, for example

```sh
export WINKELWELKOM_DATA_DIR="$HOME/.local/share/winkelwelkom/validation"
```

With this override, Django stores both `db.sqlite3` and `secret.key` in the chosen directory. Keep the same setting for all commands, including server startup. If you use IntelliJ, set the same absolute path in the run configuration’s environment variables.

Use synthetic data only. Registration and recovery are public. The overview requires approval and an assigned role.

Run these commands in the same terminal.

```sh
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
python -m playwright install chromium
python src/manage.py migrate
```

Only the browser tests need Chromium. Install both the headless shell and full Chromium with the command above. Playwright runs both headlessly against Django’s temporary local test server. PDF preview tests use the full browser’s built-in viewer.

The pinned requirements include Django 5.2 LTS, Argon2, timezone data and the test runner. No separate build, Node, Docker or database service is needed. The npm distributions of Bootstrap 5.3.9, HTMX 2.0.11 and Nunito Sans Variable 5.3.1 are bundled with licenses under `src/static/vendor/`. Installation and live Gmail delivery need internet access. Local previews work offline.

### Default activity provisioning

On a new database, the `python src/manage.py migrate` command above automatically runs [`activities.0002_defaults`](src/activities/migrations/0002_defaults.py). It creates three activity types and seven task definitions from the [default configuration](docs/specs/08%20Technical%20architecture/Default%20provisioning.md). No separate import is needed.

| Activity type | Default volunteers per task | Total positions |
| --- | --- | ---: |
| Winkelopening | Receptie (1), Kassa (1), Groenten (2) | 4 |
| Goederen Transport | Chauffeur (1), Bijrijder (1) | 2 |
| Winkel Onderhoud | Poetsen (1), Rekken bijvullen (1) | 2 |

These are templates. When a Coordinator schedules an activity, Django copies its tasks and staffing requirements into that occurrence. The migration leaves the schedule empty and assigns no volunteers. Create the first Administrator in the next step.

To verify provisioning, run the following commands in the same environment you used for installation.

```sh
python src/manage.py showmigrations activities
python src/manage.py shell <<'PY'
from activities.models import ActivityDefinition

for activity in ActivityDefinition.objects.order_by("name"):
    for task in activity.tasks.order_by("name"):
        print(activity.name, task.name, task.number_of_volunteers, sep=" | ")
PY
```

Look for `[X] 0002_defaults` in the migration list. On a fresh database, the second command prints seven activity, task and staffing combinations matching the table. Django records the migration once per database. Running `migrate` again preserves local changes and does not restore deleted defaults.

### Create the first Administrator

Migrations create the **Administrator**, **Coordinator** and **Volunteer** roles. A fresh database has no user accounts.

Run this command once per new database. Substitute the authorised name and address for the example below.

```sh
python src/manage.py bootstrap_admin --name "Test Beheerder" --email beheerder@example.org
```

Save the generated password privately. The command prints it once and refuses to run when an Administrator already exists.

## Run locally

```sh
source .venv/bin/activate
python src/manage.py runserver 127.0.0.1:8010
```

Open [Winkel Welkom](http://127.0.0.1:8010/). If port 8010 is already in use, choose a free port, for example `python src/manage.py runserver 127.0.0.1:8011`, and open [the matching address](http://127.0.0.1:8011/). Stop with Ctrl+C. The settings enable debug mode for local development only. Keep the server on loopback.

Sign in with the email address from `bootstrap_admin` and the generated password. Open **Beheer → Registraties beoordelen** to approve registrations. To schedule activities, open **Beheer**, select the account that will manage planning and choose **Coördinator toevoegen**. Confirm with **Rol toevoegen**. The first Administrator can add this role to their own account.

To check the templates in the application, open **Planning → Activiteit toevoegen** as a Coordinator, choose an activity type and select **Taken bekijken**. Compare the displayed tasks and staffing with the [default catalogue](#default-activity-provisioning). You can cancel without scheduling an activity.

Use **Wachtwoord vergeten?** for recovery. Open the latest local `.eml` in `~/.local/share/winkelwelkom/dev/outbox/` (or `outbox/` under the data override) when using offline delivery. JavaScript transfers the single-use token from the link fragment to the reset form. Links expire after 24 hours. Request a new link after delivery failure.

Volunteers manage their own data. Coordinators can select a Volunteer under **Gebruikers** and choose **Vrijwilliger helpen**. Server permissions apply on every request. Open protected tabs check for changes every two seconds and on focus.

## Planning and availability (Epics 3–6)

Run `python src/manage.py migrate` to add the activity retirement flag. Existing types remain active. Set `ActivityDefinition.retired` in the database to prevent future scheduling. An active type needs at least one task and all associated tasks must exist and be active. Retiring a definition leaves scheduled copies intact.

**Beschikbaarheid** uses the same calendar for personal edits and Coordinator assistance. Select or deselect dates across months, then choose **Opslaan** to save the whole draft or **Annuleren** to discard it. Only today and future dates in Europe/Brussels are editable. A withdrawal keeps assignments and working-day counts intact. The BR-007 check in `validation.availability.availability_warnings()` groups unavailable starts by Volunteer and Belgian date.

**Planning checks (5C)** run automatically when a Coordinator opens or refreshes **Volledige planning** outside assistance mode. **Controleer planning** checks the selected month, date range or single activity against saved data, including related assignments outside the selection. **Controleresultaten** groups unique warnings into six categories. Filters narrow the list and its totals while the summary covers the whole selection. Open places are counted separately.

**Assignment warnings (5D)** open from an activity count, a Volunteer’s warning count or a category in **Controleresultaten**. Follow related assignments to inspect all applicable warnings. **Terug** leaves the assignment and warnings unchanged. **Vervangen** and **Verwijderen** use the existing confirmation screens. After confirmation Planning recalculates warnings and vacancies with the original scope and filters.

**Planning validation (5A)** runs in memory over current saved data. In the Django shell, use `from validation.planning import PlanningSnapshot` and `snapshot = PlanningSnapshot.load()`. Run `result = snapshot.validate()` and inspect `result.counts`. Use `result.for_activities(activity_ids)` separately for the full review and the filtered list. Both retain related assignments outside the selected activities. To preview changes, pass `ScheduledTask.from_task(task)` from the same module to `snapshot.project(..., incoming=volunteer_id, outgoing=other_id)`. Supply only the incoming ID for an addition or only the outgoing ID for removal. Validate the returned snapshot to inspect the projected warnings. Reload after saved changes. Previews never write data or authorise an assignment.

**Assignment management (5B)** is available to Coordinators in **Volledige planning**. Expand an activity and select **Vrijwilliger toewijzen** on a task with a vacancy. Compare eligible Volunteers, current working days, monthly limits and projected warnings. Select one person and choose **Toewijzen**. Use **Vervangen** or **Verwijderen** beside an occupant to review and confirm a change. Warnings allow a manual choice. The server rechecks current roles, eligibility and staffing before committing. A replacement keeps the position filled. If the result is uncertain, reload current assignments before trying again.

**Planning** opens **Mijn planning** for Volunteers and **Volledige planning** for Coordinator-only accounts. A Volunteer who also coordinates switches to **Volledige planning** to manage activities. Both tabs stay read-only during assistance. The full view filters by activity type and open positions. Coordinators can also review a single occurrence or an inclusive date range. The Belgian start date determines which activities appear. Activities start collapsed. **Alles uitklappen** and **Alles inklappen** control the whole list. Totals include collapsed rows. Returning from management restores the activities you expanded.

Coordinators open **Planningsrapport** from **Volledige planning**. The report starts with the displayed month, date range or the selected activity’s Belgian start day. Adjust **Begindatum** and **Einddatum**, then choose **Controleer planning** to check every activity starting within those dates, including both endpoints. Overview filters do not limit this review. Choose **Rapport aanmaken** to compare the current schedule and warning details with the latest review. If anything relevant changed, the page shows the differences and uses the updated results for the next check. Unchanged results capture the schedule from that same read, even with vacancies or warnings. The review stays in a session-bound signed form in the current tab. The application stores no report history. ReportLab and Pillow render a Dutch A4 PDF locally. Use **Voorbeeld bekijken** or **Downloaden** to retrieve the same file. Save a copy before leaving the screen.

Temporary PDFs live in the local Django process. Run one server process for this development setup. Each browser tab uses its own credentials for the active view and reload. Leaving through the application releases the file. On tab closure the active credential is suspended and the tab loses its reload credential. Unclaimed data can stay in memory until session cleanup or server shutdown. A restart loses temporary files. **Nieuw rapport aanmaken** opens a fresh review with the previous dates. Preview uses the browser’s PDF viewer, and download works independently.

**Mijn planning** groups personal tasks by activity occurrence. Expand an occurrence to see all tasks, colleagues and staffing. The monthly summary counts distinct Belgian start dates and shows the saved maximum, including zero. Full-view filters stay active across month and tab changes during a Planning visit. They never hide personal tasks or affect the summary. **Toewijzingen** opens the selected profile month. During assistance both views highlight the selected Volunteer.

In **Volledige planning**, Coordinators choose **Activiteit toevoegen**, select a type and review **Taken bekijken**. Select dates across months in the calendar or type comma-separated dates in `dd/mm/yyyy` format. Enter Belgian local times and check **Eindigt de volgende dag** for an overnight activity. A conflict or invalid time blocks the entire batch. Review any changed configuration before resubmitting.

Use **Beheren** to reschedule one occurrence, change staffing per task or confirm deletion. Rescheduling preserves assignments. Deletion removes the selected occurrence with its tasks and assignments. Coordinators handle communication. Volunteers and assisted views retain read-only access. See [Q-010 through Q-014](docs/questions.md).

## Epic 2

Preserve the Django secret with the database because it protects reservations for anonymised identities. A pre-Epic 1 database containing unnamed accounts requires a reviewed name mapping before migration 0004 can proceed.

Run `python src/manage.py migrate` when upgrading an Epic 1 checkout. Existing task definitions start with `retired=False`. Set `ActivityTaskDefinition.retired` to true to withdraw a task from eligibility choices and profiles. Existing eligibility references survive both retirement and deletion.

Under **Mijn profiel**, **Beschikbaarheid** combines the calendar, monthly maximum and saved working-day comparison. Navigate months with the calendar arrows. Save or cancel the entire draft across months. Use **Taken** to edit eligibility. Both tabs offer **Naar overzicht**. Assistance uses the same editors and retains access to Planning. See the [profile layouts and screenshots](docs/specs/06%20UX%20requirements/Screen%20layouts/README.md#volunteer-data).

## IntelliJ IDEA

1. Enable the Python plugin and open the repository root as a project.
2. In Project Structure, add or select a Python SDK pointing to `.venv/bin/python` in this checkout. Assign it to the project and the `winkelwelkomapp` module.
3. Mark `src` as Sources Root and `tests` as Test Sources Root. Select pytest as the test runner.
4. Run **Winkel Welkom** from the shared configuration in `.run/`. If your module has a different name, select it in the configuration. The script is `src/manage.py`, the parameters are `runserver 127.0.0.1:8010`, and the working directory is the project root. If the port is in use, change the port in your local run configuration and open the matching address.

## Test email delivery

Run these commands from the project root in Terminal or the IntelliJ Terminal tab. The server can stay stopped. The demo uses a Dutch test message and leaves accounts, sessions and passwords unchanged.

### Offline preview

```sh
.venv/bin/python src/manage.py mail_demo
```

Open the printed `.eml` file in Mail. The command always uses the local outbox, even when Gmail is configured. Django also defaults to this outbox under `~/.local/share/winkelwelkom/dev/outbox/` or the overridden data directory. Treat saved messages as private.

### Send a test to your own Gmail inbox

1. Enable [Google 2-Step Verification](https://myaccount.google.com/signinoptions/two-step-verification) for the sender.
2. Open [App passwords](https://myaccount.google.com/apppasswords). Create one named **Winkel Welkom development**. Keep the generated password private. If the option is unavailable, check [Google's account restrictions](https://support.google.com/accounts/answer/185833?hl=en).
3. Run the command below. Enter your full Gmail address, then paste the generated 16-character app password at the hidden prompt. Spaces between groups are accepted. Never enter your normal Google password. The command does not save either input.

```sh
.venv/bin/python src/manage.py mail_demo --gmail
```

4. Look for **Winkel Welkom – Testmail** in Gmail. SMTP acceptance confirms handoff. Check Inbox, All Mail and Spam for delivery. Revoke the app password in Google when finished.

If Gmail disconnects before submission on port 587, try [Gmail's implicit TLS connection](https://developers.google.com/workspace/gmail/imap/imap-smtp) once with `.venv/bin/python src/manage.py mail_demo --gmail --port 465`. This changes only that invocation. Both ports verify the server certificate before authentication. If the error occurs during submission, check your mailbox before retrying to avoid duplicate messages. For an authentication rejection, verify that the address and app password belong to the same Google account. Share only the diagnostic stage and SMTP code when troubleshooting.

### Send to another address

Use the same sender credentials and replace the example recipient with a mailbox you control.

```sh
.venv/bin/python src/manage.py mail_demo --gmail --port 465 --to recipient@example.org
```

The command sends one message to the specified address. Omitting `--to` sends to the Gmail sender. Gmail acceptance does not confirm inbox delivery.

### Optional application configuration

For ongoing Gmail delivery, provide both `WINKELWELKOM_GMAIL_ADDRESS` and `WINKELWELKOM_GMAIL_APP_PASSWORD` through a private process environment before starting Django. Restart the server after changing them. Keep credentials out of Git, shared run configurations, command arguments and shell history. With both set, Django uses [Gmail SMTP](https://support.google.com/mail/answer/7104828?hl=en) with STARTTLS on port 587 and the authenticated address as sender. Otherwise application mail stays local. Keep the variable names in `settings.py` unchanged. The command prompts for missing credentials. Password recovery uses the same configured backend.

## Verify

With the virtual environment active, run from the repository root.

```sh
python src/manage.py check
python src/manage.py makemigrations --check --dry-run
python src/manage.py migrate --check
python -m pytest -q
```

Pytest uses an isolated SQLite test database. Tests cover account and volunteer workflows, activity scheduling, staffing, planning checks, reports and personal assignments. The browser tests run as part of the same suite.
