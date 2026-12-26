"""US-301 AC-03 / US-304 AC-03: exercise the deployed SQLite locking mode."""
import os
from pathlib import Path
import subprocess
import sys


def test_competing_coordinators(tmp_path):
    # An in-memory shared-cache test DB has different writer locking semantics.
    # Run an isolated Django process against a disposable migrated file.
    root = Path(__file__).resolve().parents[1]
    subprocess.run(
        [sys.executable, "src/manage.py", "shell", "-c",
         "from test_epic3_concurrency import exercise_writes; exercise_writes()"],
        cwd=root, check=True, timeout=30,
        env={**os.environ, "WINKELWELKOM_DATA_DIR": str(tmp_path), "PYTHONPATH": str(root / "tests")},
    )


def exercise_writes():
    from concurrent.futures import ThreadPoolExecutor
    from threading import Barrier

    from django.core.management import call_command
    from django.db import connections
    from django.test import Client

    from accounts.models import User
    from accounts.roles import grant
    from activities.models import Activity, ActivityDefinition, MannedActivityTask
    from activities.services import configuration

    call_command("migrate", interactive=False, verbosity=0)
    clients = []
    for name in ("Ann", "Jan"):
        user = User.objects.create_user(f"{name}@example.org", name=name, status=User.Status.APPROVED)
        grant(user, "Coordinator")
        client = Client(HTTP_HOST="localhost")
        client.force_login(user)
        clients.append(client)

    def compete(paths, data):
        barrier = Barrier(2, timeout=5)

        def post(client, path):
            try:
                barrier.wait()
                return client.post(path, data)
            finally:
                connections.close_all()

        with ThreadPoolExecutor(max_workers=2) as pool:
            responses = list(pool.map(post, clients, paths))
        assert sorted(r.status_code for r in responses) == [200, 302]
        assert any(b"dezelfde start- en eindtijd" in r.content for r in responses)

    source = ActivityDefinition.objects.get(name="Winkelopening")
    path = f"/planning/add/?type={source.pk}"
    times = {"start_time": "09:00", "end_time": "12:00"}
    compete([path, path], {**times, "dates": "01/05/2027,02/05/2027", "preview": configuration(source)[1]})
    assert Activity.objects.count() == 2 and MannedActivityTask.objects.count() == 6
    paths = [f"/planning/{a.pk}/dates/" for a in Activity.objects.all()]
    source.delete()
    compete(paths, {**times, "start_date": "03/05/2027", "end_date": "03/05/2027"})
    assert Activity.objects.filter(start__day=3).count() == 1
    assert Activity.objects.count() == 2 and MannedActivityTask.objects.count() == 6
