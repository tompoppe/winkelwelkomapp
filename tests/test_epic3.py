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


# US-203, US-301–US-308, US-501, US-503, US-504, US-603, US-604 — Use application grants for all
# management requests so tests exercise the coordinator guard.
@pytest.fixture
def coordinator(client, person):
    grant(person, "Coordinator")
    client.force_login(person)
    return person


# US-203, US-301–US-308, US-501–US-504, US-603, US-604 — Use the provisioned shop opening and its
# mixed staffing defaults.
@pytest.fixture
def source():
    return ActivityDefinition.objects.get(name="Winkelopening")


# US-203, US-301–US-308, US-501–US-504, US-603, US-604 — Select the reusable type separately from
# the submitted occurrence dates.
def create_url(source):
    return f"/planning/add/?type={source.pk}"


# US-203, US-301–US-308, US-501–US-504, US-603, US-604 — Start from the server's preview so tests
# can isolate changes to configuration or individual date fields.
def payload(client, source, dates="31/01/2027", **changes):
    response = client.get(create_url(source))
    return dict({"dates": dates, "start_time": "22:00", "end_time": "01:00", "overnight": "on",
                 "preview": response.context["preview"]}, **changes)


# US-203, US-301–US-308, US-501, US-503, US-504, US-603, US-604 — Submit a reviewed batch with
# optional changes to individual scheduling fields.
def create(client, source, dates="31/01/2027", **changes):
    return client.post(create_url(source), payload(client, source, dates, **changes))


# US-203, US-301–US-308, US-503, US-504, US-603 — Keep all management operations scoped to the
# selected occurrence.
def url(activity):
    return f"/planning/{activity.pk}/"


# US-203, US-302, US-304, US-306–US-308, US-501, US-503, US-504, US-603, US-604 — Create a real
# placement so moves, staffing edits and deletion exercise the assignment relationship.
def assign(user, task):
    grant(user, "Volunteer")
    user.volunteer.tasks.add(task.definition)
    return Assignment.objects.create(task=task, volunteer=user.volunteer)


# US-301 AC-01, US-303 AC-01, US-305 AC-01, AC-03. Supports US-306 AC-01 — Verify each selected date
# receives independent copies of the reviewed tasks and staffing.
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


# US-301 AC-02, US-305 AC-02 — Reject configurations that become unusable between preview and save
# under Q-010.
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


# US-301 AC-01. Supports US-305 AC-01, US-306 AC-01 — Q-011 requires another preview after any
# copied value changes.
def test_us301_q011_review_again(client, coordinator, source):
    data = payload(client, source)
    source.tasks.update(number_of_volunteers=4)
    response = client.post(create_url(source), data)
    assert b"configuratie is gewijzigd" in response.content and b"31/01/2027" in response.content
    assert not Activity.objects.exists()
    data["preview"] = response.context["preview"]
    assert client.post(create_url(source), data).status_code == 302
    assert Activity.objects.get().tasks.filter(number_of_volunteers=4).count() == 3


# US-305 AC-02. Supports US-301 AC-01, US-303 AC-04 — Prevent task injection and roll back the
# entire batch after a partial insert.
def test_us305_tampering_and_batch_rollback(client, coordinator, source, monkeypatch):
    assert create(client, source, tasks=[1, 1]).status_code == 200
    assert not Activity.objects.exists()
    original = MannedActivityTask.objects.bulk_create

    # US-301, US-303, US-305 — Fail after the first occurrence to expose writes that escape the
    # transaction.
    def fail_second(tasks):
        if Activity.objects.count() == 2:
            raise DatabaseError
        return original(tasks)

    monkeypatch.setattr(MannedActivityTask.objects, "bulk_create", fail_second)
    assert create(client, source, "01/01/2027,02/01/2027").status_code == 503
    assert not Activity.objects.exists() and not MannedActivityTask.objects.exists()


# US-303 AC-02. Supports US-301 AC-01 — Reject missing and ambiguous Belgian wall times at
# daylight-saving transitions.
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


# US-303 AC-02, AC-03, AC-04. Supports US-301 AC-03 — BR-002 rejects identical type and interval
# combinations while allowing other overlaps.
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


# US-203 AC-07, US-302 AC-01, AC-02, US-304 AC-01, AC-02, AC-03, US-306 AC-01, US-307 AC-03,
# US-503 AC-02, US-504 AC-07 — Moving a copy with a missing source must move its working-day
# contribution too.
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
    assert b"Winkelopening" in client.get("/personal/planning/?month=2027-01").content


# US-302 AC-01, US-306 AC-01, AC-02, AC-03, US-307 AC-02, US-503 AC-01, AC-02, US-603 AC-09 — Derive
# coverage from occupied places and the occurrence's own staffing requirement.
def test_us306_307_coverage(client, coordinator, source, admin):
    create(client, source)
    activity = Activity.objects.get()
    task = activity.tasks.get(name="Groenten")
    assign(coordinator, task)
    assign(admin, task)
    path = url(activity) + f"tasks/{task.pk}/"
    assert b"Volledig bezet" in client.get("/personal/planning/?month=2027-01").content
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
    page = client.get("/personal/planning/?month=2027-01").content.decode()
    assert "Jos" in page and "Anna" in page and "Nog nodig" in page
    assert b"Beheren" not in client.get(f"/assist/{coordinator.volunteer.pk}/planning/").content


# US-306 AC-04, US-503 AC-03, US-505 AC-04. Supports US-307 AC-02 — Legacy duplicate references must
# not inflate headcount.
def test_us306_duplicate_references():
    # The unique constraint prevents creating this legacy input via the ORM.
    task = MannedActivityTask(pk=1, number_of_volunteers=3)
    task._prefetched_objects_cache = {"assignments": [SimpleNamespace(volunteer_id=7)] * 2}
    assert (task.filled, task.unfilled, task.repeated) == (1, 2, True)


# US-306 AC-03, US-501 AC-04 — Recheck the live minimum after a new assignment makes a staffing
# preview stale.
def test_us306_stale_assignment(coordinator, source, client, admin):
    create(client, source)
    task = MannedActivityTask.objects.get(name="Groenten")
    assign(coordinator, task)
    change_staffing(MannedActivityTask.objects.get(pk=task.pk), 1)
    with pytest.raises(ValidationError, match="volledig bezet"):
        assign(admin, task)


# US-308 AC-01, AC-02, AC-03, AC-06 — Verify deletion rollback before checking the successful
# cascade required by BR-014.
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


# US-203 AC-07, US-307 AC-01, AC-03, US-308 AC-01, AC-03, AC-04 — Another assignment on the same day
# keeps that day in the volunteer's count.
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
    assert b"Er zijn geen activiteiten gepland voor deze maand." in client.get("/personal/planning/?month=2027-01").content


# US-301 AC-04, US-302 AC-04, US-303 AC-05, US-304 AC-04, US-305 AC-04, US-306 AC-05, US-307 AC-04,
# US-308 AC-07, US-603 AC-03 — Exercise direct management requests without coordinator authority.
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
    assert b"Beheren" not in client.get("/personal/planning/?month=2027-01").content
    assert Activity.objects.get() == activity
    assert activity.tasks.get(pk=task.pk).number_of_volunteers == task.number_of_volunteers


# US-301 AC-02. Supports US-303 AC-01 — A configuration failure must preserve the proposed dates for
# retry.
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


# Supports US-307 AC-03 — Distinguish an unavailable schedule from an empty selection.
def test_us307_read_failure_is_not_empty(client, coordinator, monkeypatch):
    monkeypatch.setattr("volunteers.views.schedule", Mock(side_effect=DatabaseError))
    response = client.get("/planning/")
    assert response.status_code == 503
    assert b"Planning laden lukt niet" in response.content
    assert b"Er zijn geen activiteiten gepland voor deze maand." not in response.content


# US-302 AC-01, US-306 AC-01. Supports US-308 AC-01 — Reject tasks belonging to another occurrence
# and handle stale management links.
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


# US-307 AC-01, AC-02, US-503 AC-01, AC-07, US-603 AC-01, AC-06, AC-09 — Keep per-occurrence
# staffing visible when rows are collapsed.
def test_us307_folded_summary_per_occurrence(client, coordinator, source, admin):
    empty = client.get("/planning/").content
    assert b"data-fold-all" not in empty
    assert b"data-unfold-all" not in empty
    create(client, source, "31/01/2027,01/02/2027")
    first, second = Activity.objects.all()
    assign(coordinator, first.tasks.get(name="Groenten"))
    assign(admin, first.tasks.get(name="Kassa"))
    assert first.total_unfilled == 2
    assert second.total_unfilled == 4

    assisted = f"/assist/{coordinator.volunteer.pk}/planning/"
    managed = "/personal/planning/?scope=range&start=2027-01-31&end=2027-02-01"
    for path in (managed, assisted + "?month=2027-01", assisted + "?month=2027-02"):
        html = client.get(path).content.decode()
        assert html.count("Alles inklappen") == html.count("Alles uitklappen") == 1
        # Controls must be visible and enabled before any JavaScript runs.
        assert "data-fold-all>Alles inklappen" in html
        assert "data-unfold-all>Alles uitklappen" in html
        assert "planning.js" in html
        rows = html.split('<details class="occurrence">')[1:]
        expected = [(first, "31/01/2027", 2), (second, "01/02/2027", 4)]
        if path != managed:
            expected = [expected[0 if path.endswith("01") else 1]]
        assert len(rows) == len(expected)
        for row, (activity, day, total) in zip(rows, expected):
            summary, body = row.split("</summary>", 1)
            assert activity.name in summary and day in summary and "22:00" in summary
            assert f"{total} open" in summary
            assert "Groenten" in body and "Nog nodig" in body
            assert ("Beheren" in body) == (path == managed)


# US-307 AC-02, US-503 AC-09 — Verify the collapsed summary distinguishes fully staffed work from
# shortages.
def test_us307_folded_fully_staffed(client, coordinator, task):
    assign(coordinator, task)
    assert task.activity.total_unfilled == 0
    assert b"0 open" in client.get("/personal/planning/").content


# US-307 AC-01, AC-02, US-503 AC-06, AC-07, US-603 AC-01, AC-04, AC-08, AC-10, AC-14, US-604 AC-05 —
# Apply scope and filters before computing the visible staffing totals.
def test_ux307_scope_filters_and_totals(client, coordinator, source, admin):
    create(client, source, "31/01/2027,01/02/2027")
    first, second = Activity.objects.all()
    assign(admin, first.tasks.get(name="Kassa"))
    other = ActivityDefinition.objects.exclude(pk=source.pk).first()
    create(client, other)
    path = "/planning/"
    query = {"month": "2027-01", "scope": "range", "start": "2027-01-31",
             "end": "2027-02-01", "kind": source.pk, "open": "1"}
    response = client.get(path, query)
    assert response.context["activities"] == [first, second]
    assert response.context["total"] == {"filled": 1, "required": 8, "vacancies": 7}
    assert response.context["clear_query"] == "month=2027-01&scope=range&start=2027-01-31&end=2027-02-01"
    assert b"Mijn planning" not in response.content
    assert b"Volledige planning" in response.content and b"Beheren" in response.content
    assert client.get(path, dict(query, start="2027-02-01")).context["activities"] == [second]
    assert b"einddatum" in client.get(path, dict(query, end="2027-01-01")).content
    assert b"geldige begin" in client.get(path, dict(query, end="bad")).content
    single = dict(query, scope="activity", occurrence=first.pk)
    assert client.get(path, single).context["activities"] == [first]
    filtered = client.get(path, dict(single, kind=other.pk))
    assert b"geselecteerde filters" in filtered.content and b"data-fold-all" not in filtered.content
    assert b"Er zijn geen activiteiten gepland voor deze maand." in client.get(path, {"month": "2026-03"}).content
    assert b"data-fold-all" not in client.get(path, {"month": "2026-03"}).content


# US-307 AC-04, US-603 AC-04, AC-07, US-604 AC-06, AC-10 — Limit management controls by role while
# keeping coverage visible.
def test_ux307_roles_and_full_coverage(client, coordinator, task, admin):
    assign(coordinator, task)
    assert client.get("/planning/").context["section"] == "assignments"
    path = "/personal/planning/"
    assert client.get(path).context["total"]["vacancies"] == 0
    assert client.get(path, {"open": "1"}).context["no_matches"]
    html = client.get(path, {"scope": "activity", "occurrence": task.activity_id}).content
    assert b"Beheren" in html and b"Je bent ingepland" in html
    assisted = f"/assist/{coordinator.volunteer.pk}/planning/"
    for url in (assisted, path):
        if url == path:
            revoke(coordinator, "Coordinator")
        response = client.get(url, {"scope": "range", "start": "2000-01-01", "end": "2000-01-02"})
        assert response.context["activities"] == [task.activity]
        assert b"Beheren" not in response.content and b'name="scope"' not in response.content
    client.force_login(admin)
    assert client.get("/planning/").status_code == 403


# US-302 AC-01, US-307 AC-03 — Preserve the reviewed scope through a management round trip.
def test_ux307_return_after_management(client, coordinator, source):
    create(client, source)
    item = Activity.objects.get()
    review = "/planning/?month=2027-01&open=1"
    suffix = "?review=%2Fplanning%2F%3Fmonth%3D2027-01%26open%3D1"
    assert (url(item) + suffix).encode() in client.get(review).content
    path = url(item)
    assert (path + "dates/" + suffix).encode() in client.get(path + suffix).content
    response = client.post(path + "dates/" + suffix, MOVE)
    assert response.url == path + suffix
    assert b"month=2027-01&amp;open=1#return" in client.get(response.url).content
    response = client.post(path + "delete/" + suffix, {"confirm": item.pk})
    assert response.url == review + "#return"


# US-603 AC-06, AC-07, AC-14, US-604 AC-07, AC-14. Supports US-307 AC-01 — Position the list by
# Belgian day with a fallback after the last occurrence.
def test_ux307_initial_position(monkeypatch):
    from datetime import datetime
    from zoneinfo import ZoneInfo
    from planning import overview

    brussels = ZoneInfo("Europe/Brussels")
    starts = [datetime(2027, 1, day, hour, tzinfo=brussels)
              for day, hour in [(2, 8), (12, 8), (12, 15), (30, 8)]]
    for day, expected in [(1, 0), (12, 1), (13, 3), (31, 3)]:
        today = date(2027, 1, day)
        monkeypatch.setattr(overview.timezone, "localdate",
                            lambda value=None: today if value is None else value.date())
        assert overview.initial_position(starts, JAN) == expected
        assert overview.initial_position(starts, FEB) == 0
        assert overview.initial_position([], JAN) == 0
    assert overview.adjacent(JAN, -1) == "2026-12"
    assert overview.adjacent(date(2027, 12, 1), 1) == "2028-01"
