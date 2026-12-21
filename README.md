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

The pinned requirements include Django 5.2 LTS, Argon2, timezone data and the test runner. No separate build, Node, Docker or database service is needed. The npm distributions of Bootstrap 5.3.9, HTMX 2.0.11 and Nunito Sans Variable 5.3.1 are bundled with licenses under `src/static/vendor/`. Only installation needs internet access.

## Run locally

```sh
source .venv/bin/activate
python src/manage.py runserver 127.0.0.1:8010
```

Open [Winkel Welkom](http://127.0.0.1:8010/). Stop with Ctrl+C. The settings enable debug mode for local development only. Keep the server on loopback.

SQLite and the generated Django secret are stored in `~/.local/share/winkelwelkom/dev/`. To isolate another checkout or validation run, set `export WINKELWELKOM_DATA_DIR="$HOME/.local/share/winkelwelkom/validation"` before migrating and running. Use a private local directory outside Git and cloud sync. Use synthetic data only. No account is needed for the landing page.

## IntelliJ IDEA

1. Enable the Python plugin and open the repository root as a project.
2. In Project Structure, select an existing Python SDK pointing to `.venv/bin/python` in this checkout. Assign it to the project and the `winkelwelkomapp` module.
3. Mark `src` as Sources Root and `tests` as Test Sources Root. Select pytest as the test runner.
4. Run **Winkel Welkom** from the shared configuration in `.run/`. If your module has a different name, select it in the configuration. The script is `src/manage.py`, the parameters are `runserver 127.0.0.1:8010`, and the working directory is the project root. Stop any previous instance first.

## Verify

With the virtual environment active, run from the repository root.

```sh
python src/manage.py check
python src/manage.py makemigrations --check --dry-run
python src/manage.py migrate --check
python -m pytest -q
```

Pytest uses an isolated SQLite test database. Tests cover the startup page, local assets, Belgian formatting, the Brussels spring clock change, SQLite foreign keys and the initial email-based account model. The remaining functional packages reserve the module names in the architecture for future stories.
