"""US-301–308: domain checks and direct requests through the Planning routes."""
from datetime import date, time
from types import SimpleNamespace
from unittest.mock import Mock

import pytest
from django.core.exceptions import ValidationError
from django.db import DatabaseError
from django.db.models.signals import post_delete
from django.utils.timezone import localtime

from accounts.roles import grant, revoke
from activities.models import Activity, ActivityDefinition, MannedActivityTask
from activities.services import change_staffing, local_instant
from planning.models import Assignment
from planning.monthly import assigned_days

pytestmark = pytest.mark.django_db
JAN, FEB = date(2027, 1, 1), date(2027, 2, 1)
MOVE = dict(start_date="31/01/2027", start_time="22:00", end_date="01/02/2027", end_time="01:00")


@pytest.fixture
def coordinator(client, person):
    grant(person, "Coordinator")
    client.force_login(person)
    return person


@pytest.fixture
def source():
    return ActivityDefinition.objects.get(name="Winkelopening")


def create_url(source):
    return f"/planning/add/?type={source.pk}"


def payload(client, source, dates="31/01/2027", **changes):
    response = client.get(create_url(source))
    return dict({"dates": dates, "start_time": "22:00", "end_time": "01:00", "overnight": "on",
                 "preview": response.context["preview"]}, **changes)


def create(client, source, dates="31/01/2027", **changes):
    return client.post(create_url(source), payload(client, source, dates, **changes))


def url(activity):
    return f"/planning/{activity.pk}/"


def assign(user, task):
    grant(user, "Volunteer")
    user.volunteer.tasks.add(task.definition)
    return Assignment.objects.create(task=task, volunteer=user.volunteer)


def test_us301_303_305_batch_preview_and_snapshots(client, coordinator, source):
    assert b"Activiteit toevoegen" in client.get("/planning/").content
    preview = client.get(create_url(source)).content.decode()
    assert source.description in preview and "Eindigt de volgende dag" in preview
    for task in source.tasks.all():
        assert task.name in preview and task.definition in preview
    response = create(client, source, "31/01/2027, 07/02/2027, 31/01/2027")
    assert response.status_code == 302
    first, second = Activity.objects.all()
    assert localtime(first.start).date() == date(2027, 1, 31)
    assert localtime(first.end).date() == FEB
    assert localtime(second.start).hour == 22
    assert first.definition_id == second.definition_id == source.pk
    assert first.name == source.name and first.description == source.description
    for activity in (first, second):
        assert set(activity.tasks.values_list("definition_id", "name", "description", "number_of_volunteers")) == set(
            source.tasks.values_list("pk", "name", "definition", "number_of_volunteers"))
    assert MannedActivityTask.objects.count() == 6
    source.tasks.remove(source.tasks.first())
    assert create(client, source, "14/02/2027").status_code == 302
    assert Activity.objects.last().tasks.count() == 2 and first.tasks.count() == 3


@pytest.mark.parametrize("problem", ["empty", "retired", "retired_task", "missing", "broken_link"])
def test_us301_q010_configuration_blocked_at_save(client, coordinator, source, problem):
    path, data = create_url(source), payload(client, source)
    if problem == "empty":
        source.tasks.clear()
    elif problem == "retired":
        source.retired = True
        source.save()
        assert source.name not in client.get("/planning/add/").content.decode()
    elif problem == "retired_task":
        source.tasks.update(retired=True)
    elif problem == "missing":
        source.delete()
    else:
        source.tasks.add(999999)
    try:
        assert b"Laat de configuratie nakijken" in client.post(path, data).content
        assert not Activity.objects.exists() and not MannedActivityTask.objects.exists()
    finally:
        if problem == "broken_link":
            source.tasks.remove(999999)


def test_us301_q011_review_again(client, coordinator, source):
    data = payload(client, source)
    source.tasks.update(number_of_volunteers=4)
    response = client.post(create_url(source), data)
    assert b"configuratie is gewijzigd" in response.content and b"31/01/2027" in response.content
    assert not Activity.objects.exists()
    data["preview"] = response.context["preview"]
    assert client.post(create_url(source), data).status_code == 302
    assert Activity.objects.get().tasks.filter(number_of_volunteers=4).count() == 3


def test_us305_tampering_and_batch_rollback(client, coordinator, source, monkeypatch):
    assert create(client, source, tasks=[1, 1]).status_code == 200
    assert not Activity.objects.exists()
    original = MannedActivityTask.objects.bulk_create

    def fail_second(tasks):
        if Activity.objects.count() == 2:
            raise DatabaseError
        return original(tasks)

    monkeypatch.setattr(MannedActivityTask.objects, "bulk_create", fail_second)
    assert create(client, source, "01/01/2027,02/01/2027").status_code == 503
    assert not Activity.objects.exists() and not MannedActivityTask.objects.exists()


@pytest.mark.parametrize("day", [date(2027, 3, 28), date(2027, 10, 31)])
def test_us303_clock_changes(day, client, coordinator, source):
    with pytest.raises(ValidationError, match="clock"):
        local_instant(day, time(2, 30))
    response = create(client, source, f"01/01/2027, {day:%d/%m/%Y}", start_time="02:30")
    assert response.context["form"].conflicts == [day.strftime("%d/%m/%Y")]
    assert b"uurwisseling" in response.content and not Activity.objects.exists()
    assert create(client, source, "01/01/2027, 01/07/2027").status_code == 302
    assert list(Activity.objects.values_list("start__hour", flat=True)) == [22, 22]
    assert [a.start.hour for a in Activity.objects.all()] == [21, 20]


def test_us303_exact_duplicate_only(client, coordinator, source):
    for end in ("21:59", "22:00"):
        assert create(client, source, overnight="", end_time=end).context["form"].errors
    assert not Activity.objects.exists()
    assert create(client, source).status_code == 302
    source.name = "Anders"
    source.save()
    response = create(client, source, "30/01/2027,31/01/2027")
    assert b"dezelfde start- en eindtijd" in response.content
    assert Activity.objects.count() == 1 and MannedActivityTask.objects.count() == 3
    assert create(client, source, start_time="23:00").status_code == 302
    assert create(client, ActivityDefinition.objects.exclude(pk=source.pk).first()).status_code == 302


def test_us302_304_removed_sources_and_monthly_counts(client, coordinator, source):
    create(client, source, "30/01/2027,31/01/2027")
    first, second = Activity.objects.all()
    task = second.tasks.get(name="Groenten")
    assignment = assign(coordinator, task)
    source.delete()
    task.definition.delete()
    path = url(second)
    assert b"Groenten" in client.get(path).content
    assert b"31/01/2027" in client.get(path + "dates/").content
    assert client.post(path + "dates/", MOVE).status_code == 302
    for data in (dict(MOVE, start_date="30/01/2027", end_date="31/01/2027"),
                 dict(MOVE, end_date="31/01/2027"), dict(MOVE, name="Anders")):
        assert client.post(path + "dates/", data).context["form"].errors
        assert Activity.objects.get(pk=second.pk).start == second.start
    assert assigned_days(coordinator.volunteer, JAN) == 1
    assert assigned_days(coordinator.volunteer, FEB) == 0
    assert client.post(path + "dates/", dict(MOVE, start_date="01/02/2027", end_date="02/02/2027")).status_code == 302
    assert assigned_days(coordinator.volunteer, JAN) == 0
    assert assigned_days(coordinator.volunteer, FEB) == 1
    assert Assignment.objects.get() == assignment
    assert client.post(path + f"tasks/{task.pk}/", {"required": 4}).status_code == 302
    stored = second.tasks.get(pk=task.pk)
    assert (stored.definition_id, stored.name, stored.description) == (task.definition_id, task.name, task.description)
    assert stored.number_of_volunteers == 4 and first.tasks.get(name="Groenten").number_of_volunteers == 2
    assert b"Winkelopening" in client.get("/planning/").content


def test_us306_307_coverage(client, coordinator, source, admin):
    create(client, source)
    activity = Activity.objects.get()
    task = activity.tasks.get(name="Groenten")
    assign(coordinator, task)
    assign(admin, task)
    path = url(activity) + f"tasks/{task.pk}/"
    assert b"Volledig bezet" in client.get("/planning/").content
    assert client.get(path).status_code == 200
    for invalid in ("", "0", "-1", "1.5", "1", "3.0"):
        assert client.post(path, {"required": invalid}).context["form"].errors
        task.refresh_from_db()
        assert task.number_of_volunteers == 2
    for valid in (2, 3):
        assert client.post(path, {"required": valid}).status_code == 302
    task.refresh_from_db()
    assert task.filled == 2 and task.unfilled == 1 and task.definition.number_of_volunteers == 2
    assert task.unfilled == 1 and activity.tasks.get(name="Kassa").unfilled == 1
    page = client.get("/planning/").content.decode()
    assert "Jos" in page and "Anna" in page and "Nog nodig" in page
    assert b"Beheren" not in client.get(f"/assist/{coordinator.volunteer.pk}/planning/").content


def test_us306_duplicate_references():
    # The unique constraint prevents creating this legacy input via the ORM.
    task = MannedActivityTask(pk=1, number_of_volunteers=3)
    task._prefetched_objects_cache = {"assignments": [SimpleNamespace(volunteer_id=7)] * 2}
    assert (task.filled, task.unfilled, task.repeated) == (1, 2, True)


def test_us306_stale_assignment(coordinator, source, client, admin):
    create(client, source)
    task = MannedActivityTask.objects.get(name="Groenten")
    assign(coordinator, task)
    change_staffing(MannedActivityTask.objects.get(pk=task.pk), 1)
    with pytest.raises(ValidationError, match="volledig bezet"):
        assign(admin, task)


def test_us308_rollback_then_delete(client, coordinator, source, admin):
    create(client, source, "30/01/2027,31/01/2027")
    first, second = Activity.objects.all()
    task = first.tasks.get(name="Groenten")
    assign(coordinator, task)
    assign(admin, task)
    assign(admin, second.tasks.get(name="Groenten"))
    coordinator.volunteer.availability.dates.create(date=JAN)
    coordinator.volunteer.availability.limits.create(month=JAN, days=4)
    path = url(first) + "delete/"
    assert b"Eerdere rapporten" in client.get(path).content
    assert client.post(path, {}).status_code == 200
    fail = Mock(side_effect=DatabaseError)
    post_delete.connect(fail, sender=MannedActivityTask)
    try:
        assert client.post(path, {"confirm": first.pk}).status_code == 503
    finally:
        post_delete.disconnect(fail, sender=MannedActivityTask)
    assert first.tasks.count() == 3 and Assignment.objects.count() == 3
    assert client.post(path, {"confirm": first.pk}).status_code == 302
    assert not first.tasks.exists() and Assignment.objects.count() == 1
    assert Activity.objects.get() == second
    assert coordinator.volunteer.availability.dates.get().date == JAN
    assert coordinator.volunteer.availability.limits.get().days == 4
    assert coordinator.volunteer.tasks.get() == task.definition
    assert create(client, source, "30/01/2027").status_code == 302


def test_us308_same_day(client, coordinator, source, admin):
    create(client, source)
    create(client, source, start_time="23:00")
    first, second = Activity.objects.all()
    for person in (coordinator, admin):
        assign(person, first.tasks.get(name="Groenten"))
    assign(admin, second.tasks.get(name="Groenten"))
    for activity in (first, second):
        assert client.post(url(activity) + "delete/", {"confirm": activity.pk}).status_code == 302
        assert assigned_days(coordinator.volunteer, JAN) == 0
        assert assigned_days(admin.volunteer, JAN) == int(activity == first)
    assert b"Geen activiteiten gepland" in client.get("/planning/").content


@pytest.mark.parametrize("role", ["Administrator", "Volunteer"])
def test_epic3_unauthorized_requests(client, coordinator, source, role):
    data = payload(client, source)
    create(client, source)
    activity = Activity.objects.get()
    task = activity.tasks.first()
    grant(coordinator, role)
    revoke(coordinator, "Coordinator")
    path = url(activity)
    for endpoint, body in [(create_url(source), data), (path + "dates/", MOVE),
                           (path + f"tasks/{task.pk}/", {"required": 5}),
                           (path + "delete/", {"confirm": activity.pk})]:
        assert client.post(endpoint, body).status_code == 403
    assert client.get(path).status_code == 403
    assert b"Beheren" not in client.get("/planning/").content
    assert Activity.objects.get() == activity
    assert activity.tasks.get(pk=task.pk).number_of_volunteers == task.number_of_volunteers


def test_us301_broken_configuration_retry_keeps_batch(client, coordinator, source):
    data = payload(client, source, "01/05/2027,02/05/2027")
    task = source.tasks.first()
    task.retired = True
    task.save()
    response = client.post(create_url(source), data)
    assert b"Opnieuw proberen" in response.content and data["dates"].encode() in response.content
    task.retired = False
    task.save()
    data.pop("preview")
    response = client.post(create_url(source), data)
    assert b"configuratie is gewijzigd" in response.content
    assert not Activity.objects.exists()
    data["preview"] = response.context["preview"]
    assert client.post(create_url(source), data).status_code == 302
    assert Activity.objects.count() == 2


def test_us307_read_failure_is_not_empty(client, coordinator, monkeypatch):
    monkeypatch.setattr("volunteers.views.schedule", Mock(side_effect=DatabaseError))
    response = client.get("/planning/")
    assert response.status_code == 503
    assert b"Planning laden lukt niet" in response.content
    assert b"Geen activiteiten gepland" not in response.content


def test_us302_306_308_identity_and_stale_routes(client, coordinator, source):
    create(client, source, "01/01/2027,02/01/2027")
    first, second = Activity.objects.all()
    task = second.tasks.first()
    original = task.number_of_volunteers
    assert client.post(url(first) + f"tasks/{task.pk}/", {"required": 10}).status_code == 404
    task.refresh_from_db()
    assert task.number_of_volunteers == original
    assert client.post(url(first) + "delete/", {"confirm": second.pk}).status_code == 200
    assert Activity.objects.count() == 2
    path = url(first)
    first.delete()
    response = client.post(path + "dates/", MOVE, follow=True)
    assert b"Deze activiteit bestaat niet meer" in response.content
    assert Activity.objects.get() == second


def test_us307_folded_summary_per_occurrence(client, coordinator, source, admin):
    empty = client.get("/planning/").content
    assert b"data-fold-all disabled>Alles inklappen" in empty
    assert b"data-unfold-all disabled>Alles uitklappen" in empty
    create(client, source, "31/01/2027,01/02/2027")
    first, second = Activity.objects.all()
    assign(coordinator, first.tasks.get(name="Groenten"))
    assign(admin, first.tasks.get(name="Kassa"))
    assert first.total_unfilled == 2
    assert second.total_unfilled == 4

    for path in ("/planning/", f"/assist/{coordinator.volunteer.pk}/planning/"):
        html = client.get(path).content.decode()
        assert html.count("Alles inklappen") == html.count("Alles uitklappen") == 1
        # Controls must be visible and enabled before any JavaScript runs.
        assert "data-fold-all>Alles inklappen" in html
        assert "data-unfold-all>Alles uitklappen" in html
        assert "planning.js" in html
        rows = html.split('<details class="occurrence" open>')[1:]
        assert len(rows) == 2
        for row, activity, day, total in zip(rows, (first, second), ("31/01/2027", "01/02/2027"), (2, 4)):
            summary, body = row.split("</summary>", 1)
            assert activity.name in summary and day in summary and "22:00" in summary
            assert f"{total} open" in summary
            assert "Groenten" in body and "Nog nodig" in body
            assert ("Beheren" in body) == (path == "/planning/")


def test_us307_folded_fully_staffed(client, coordinator, task):
    assign(coordinator, task)
    assert task.activity.total_unfilled == 0
    assert b"0 open" in client.get("/planning/").content
