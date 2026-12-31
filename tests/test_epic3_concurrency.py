"""US-301/304 and UX-501/502: exercise the deployed SQLite locking mode."""
import os
from pathlib import Path
import subprocess
import sys


# US-301 AC-03, US-303 AC-04, US-304 AC-03, US-501 AC-04, US-502 AC-02 — Use a file-backed SQLite
# database to reproduce competing coordinator writes.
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


# US-301, US-303, US-304, US-501, US-502 — Synchronise two independent clients before each POST.
# Only one conflicting operation may redirect after saving.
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

    # US-301, US-303, US-304, US-501, US-502 — Require one successful save and one conflict response
    # for each race.
    def compete(paths, data, expected=b"dezelfde start- en eindtijd"):
        barrier = Barrier(2, timeout=5)

        # US-301, US-303, US-304, US-501, US-502 — Release both clients together and close each
        # worker's database connections.
        def post(client, path):
            try:
                barrier.wait()
                return client.post(path, data[client] if client in data else data)
            finally:
                connections.close_all()

        with ThreadPoolExecutor(max_workers=2) as pool:
            responses = list(pool.map(post, clients, paths))
        assert sorted(r.status_code for r in responses) == [200, 302]
        assert any(expected in r.content for r in responses)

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


    # Q501-1: two independent Coordinators race for the same person and task.
    from planning.models import Assignment

    task = Activity.objects.first().tasks.get(name="Groenten")
    candidates = []
    for name in ("Jos", "Luc"):
        user = User.objects.create_user(f"{name}@example.org", name=name, status=User.Status.APPROVED)
        grant(user, "Volunteer")
        user.volunteer.tasks.add(task.definition)
        candidates.append(user.volunteer)
    root = f"/planning/{task.activity_id}/tasks/{task.pk}/"

    # US-501, US-502 — Obtain the signed assignment confirmation before either competing write
    # begins.
    def submission(client, path, operation, volunteer):
        from re import search
        html = client.get(path).content.decode()
        token = search(r'name="confirmation" value="([^"]+)"', html)[1]
        return {"confirmation": token, "volunteer": volunteer.pk, "confirm": operation}

    add = root + "assign/"
    duplicate = b"Deze vrijwilliger is al aan deze taak toegewezen."
    compete([add, add], {c: submission(c, add, "assign", candidates[0]) for c in clients}, duplicate)
    assert Assignment.objects.get(task=task).volunteer == candidates[0]
    assert task.filled == 1 and task.unfilled == 1
    # UX-502: a concurrent add and swap must never both commit.
    swap = root + f"{candidates[0].pk}/replace/"
    compete([add, swap], {
        clients[0]: submission(clients[0], add, "assign", candidates[1]),
        clients[1]: submission(clients[1], swap, "replace", candidates[1]),
    }, duplicate)
    assert task.assignments.filter(volunteer=candidates[1]).count() == 1
    assert task.filled in (1, 2)
