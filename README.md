# Winkel Welkom

Local development setup for the Dutch-language Django application. Only the startup page is available. See [technical architecture](docs/specs/08%20Technical%20architecture/technical-architecture.md).

## Install on macOS

Use Git and CPython 3.13 with SQLite support (tested on Apple Silicon with 3.13.11). From the repository root, run the following once per checkout.

```sh
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
python src/manage.py migrate
```

The pinned requirements include Django 5.2 LTS, Argon2, timezone data and the test runner. No separate build, Node, Docker or database service is needed. The npm distributions of Bootstrap 5.3.9, HTMX 2.0.11 and Nunito Sans Variable 5.3.1 are bundled with licenses under `src/static/vendor/`. Installation and live Gmail delivery need internet access. Local previews work offline.

## Run locally

```sh
source .venv/bin/activate
python src/manage.py runserver 127.0.0.1:8010
```

Open [Winkel Welkom](http://127.0.0.1:8010/). Stop with Ctrl+C. The settings enable debug mode for local development only. Keep the server on loopback.

By default, SQLite lives in a sibling folder named after the checkout with `db` appended. For `~/gits/winkelwelkomapp`, the file is `~/gits/winkelwelkomappdb/db.sqlite3`. The Django secret remains in `~/.local/share/winkelwelkom/dev/secret.key`.

To override both locations for a validation run, set `export WINKELWELKOM_DATA_DIR="$HOME/.local/share/winkelwelkom/validation"` before migrating and running. Use a private local directory outside Git and cloud sync. Use synthetic data only. No account is needed for the landing page.

## IntelliJ IDEA

1. Enable the Python plugin and open the repository root as a project.
2. In Project Structure, select an existing Python SDK pointing to `.venv/bin/python` in this checkout. Assign it to the project and the `winkelwelkomapp` module.
3. Mark `src` as Sources Root and `tests` as Test Sources Root. Select pytest as the test runner.
4. Run **Winkel Welkom** from the shared configuration in `.run/`. If your module has a different name, select it in the configuration. The script is `src/manage.py`, the parameters are `runserver 127.0.0.1:8010`, and the working directory is the project root. Stop any previous instance first.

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

For ongoing Gmail delivery, provide both `WINKELWELKOM_GMAIL_ADDRESS` and `WINKELWELKOM_GMAIL_APP_PASSWORD` through a private process environment before starting Django. Restart the server after changing them. Keep credentials out of Git, shared run configurations, command arguments and shell history. With both set, Django uses [Gmail SMTP](https://support.google.com/mail/answer/7104828?hl=en) with STARTTLS on port 587 and the authenticated address as sender. Otherwise application mail stays local. Keep the variable names in `settings.py` unchanged. The command prompts for missing credentials. No web workflow currently triggers email.

## Verify

With the virtual environment active, run from the repository root.

```sh
python src/manage.py check
python src/manage.py makemigrations --check --dry-run
python src/manage.py migrate --check
python -m pytest -q
```

Pytest uses an isolated SQLite test database. Tests cover the startup page, local assets, Belgian formatting, the Brussels spring clock change, SQLite foreign keys and the initial email-based account model. The remaining functional packages reserve the module names in the architecture for future stories.
