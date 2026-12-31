"""Operational changes and their effect on staffing, workload and planning warnings."""
import re
from html import unescape
from types import SimpleNamespace
from unittest.mock import patch

import pytest
from django.core.exceptions import ValidationError
from django.db import DatabaseError, connection
from django.test import Client
from django.test.utils import CaptureQueriesContext
from django.utils import timezone

from accounts.models import User
from accounts.roles import grant
from activities.models import Activity, ActivityTaskDefinition, MannedActivityTask
from planning.models import Assignment
from planning.monthly import assigned_days
from validation.planning import Category as C, PlanningSnapshot
from test_assignments import choice, path
from test_epic3 import MOVE, create, create_url, payload, source
from test_planning_checks import DAY, MONTH, occurrence, volunteer

pytestmark = pytest.mark.django_db


# US-301–US-306, US-308, US-501, US-502, US-504 — Include linked rows to catch partial writes.
def records():
    return [list(model.objects.order_by("pk").values())
            for model in (Activity, MannedActivityTask, Assignment)]


# US-301 AC-04, US-302 AC-04, US-303 AC-05, US-304 AC-04, US-305 AC-04, US-308 AC-07, US-501 AC-06,
# US-502 AC-06 — Replay valid Coordinator forms with each restricted role.
@pytest.mark.parametrize("role", ["Volunteer", "Administrator"])
def test_operational_denials(client, volunteer, source, role):
    item = occurrence("Morning", 9, 2, 2, volunteer)
    work = item.tasks.get()
    candidate = User.objects.create_user("next@example.org", name="Next", status="approved")
    grant(candidate, "Volunteer")
    candidate.volunteer.tasks.add(work.definition)
    base = f"/planning/{item.pk}/"
    requests = [(create_url(source), payload(client, source)), (base + "dates/", MOVE),
                (base + "delete/", {"confirm": item.pk}),
                (base + f"tasks/{work.pk}/", {"required": 3})]
    for operation in ("assign", "remove", "replace"):
        link = path(work, operation, volunteer if operation != "assign" else None)
        requests.append((link, choice(client, link, candidate.volunteer if operation != "remove" else None)))
    restricted = User.objects.create_user("restricted@example.org", name="Reader", status="approved")
    grant(restricted, role)
    client.force_login(restricted)
    before = records()
    for url, data in requests:
        assert client.post(url, data).status_code == 403
        assert records() == before


# US-302 AC-02, US-303 AC-04, US-305 AC-02, US-306 AC-02 — Protect copied configuration and
# duplicate detection independently of staffing.
def test_configuration_and_duplicate_guards(client, volunteer, source):
    definitions = list(source.tasks.values_list("pk", flat=True))
    unrelated = ActivityTaskDefinition.objects.exclude(pk__in=definitions).first()
    for changes in ({"tasks": definitions[:-1]}, {"remove": definitions[0]},
                    {"tasks": definitions + [unrelated.pk]}):
        assert create(client, source, **changes).context["form"].errors
        assert records() == [[], [], []]
    assert create(client, source).status_code == 302
    item = Activity.objects.get()
    work = item.tasks.first()
    endpoint = f"/planning/{item.pk}/tasks/{work.pk}/"
    before = records()
    for invalid in ("", "0", "-1", "1.5", "2.0"):
        assert client.post(endpoint, {"required": invalid}).context["form"].errors
        assert records() == before
    assert client.post(endpoint, {"required": 6}).status_code == 302
    before = records()
    assert create(client, source, "30/01/2027,31/01/2027").status_code == 200
    assert records() == before
    source.name = "Renamed"
    source.description = "Changed"
    source.save()
    source.tasks.filter(pk=work.definition_id).update(name="Renamed task", number_of_volunteers=8)
    assert records() == before
    detail = client.get(f"/planning/{item.pk}/").content.decode()
    assert item.name in detail and work.name in detail and "Renamed" not in detail


# US-307 AC-01, AC-02, US-503 AC-01, AC-02, AC-06, US-603 AC-01, AC-05, AC-10 — Compare same-name
# intervals and shortages with an unassigned reader's schedule.
@pytest.mark.parametrize("required, vacancies", [(3, 4), (2, 3)])
def test_visible_shortfalls(client, volunteer, required, vacancies):
    default = client.get("/planning/")
    assert default.context["scope"] == "month"
    assert default.context["month"] == timezone.localdate().replace(day=1)
    first = occurrence("Market", 9, 2, 2)
    second = occurrence("Market", 14, 2, 1, volunteer)
    delivery = occurrence("Delivery", 16, 1, 1, volunteer)
    for name, count in (("Groenten", required), ("Receptie", 1)):
        definition = ActivityTaskDefinition.objects.get(name=name)
        volunteer.tasks.add(definition)
        work = first.tasks.create(definition=definition, name=name, number_of_volunteers=count)
        Assignment.objects.create(task=work, volunteer=volunteer)
    ActivityTaskDefinition.objects.filter(name="Kassa").update(number_of_volunteers=9)
    viewer = User.objects.create_user("viewer@example.org", name="Reader", status="approved")
    grant(viewer, "Volunteer")
    reader = Client()
    reader.force_login(viewer)
    for session, url in ((client, "/planning/"), (reader, "/personal/planning/")):
        page = session.get(url, MONTH)
        a, b, c = page.context["activities"]
        assert [a, b] == [first, second] and c.name == "Delivery"
        assert {t.name: t.unfilled for t in a.tasks.all()} == {"Kassa": 2, "Groenten": required - 1, "Receptie": 0}
        assert a.vacancies == vacancies and page.context["total"]["vacancies"] == vacancies
        html = page.content.decode()
        assert volunteer.user.email not in html and "Delivery" in html
        rows = html.split('<details class="occurrence">')[1:]
        assert "09:00–11:00" in rows[0] and "Groenten" in rows[0] and "Geen toewijzingen" in rows[0]
        assert "14:00–16:00" in rows[1] and "Groenten" not in rows[1] and "Jos" in rows[1]
    assert b"Er zijn geen activiteiten gepland voor deze maand." in reader.get(url, {"month": "2027-02"}).content
    empty = reader.get(url, dict(MONTH, kind=delivery.definition_id, open=1))
    assert b"Er zijn geen activiteiten die voldoen aan de geselecteerde filters." in empty.content


# US-503 AC-03 — A legacy duplicate cannot consume a third position.
def test_two_distinct_occupants():
    work = MannedActivityTask(pk=1, number_of_volunteers=3)
    work._prefetched_objects_cache = {"assignments": [SimpleNamespace(volunteer_id=i) for i in (1, 1, 2)]}
    assert (work.filled, work.unfilled, work.repeated) == (2, 1, True)


# US-501 AC-07, AC-08, US-502 AC-03, AC-08 — Availability never substitutes for eligibility, even
# for replacement.
def test_candidate_details(client, volunteer, admin):
    grant(admin, "Volunteer")
    outgoing = admin.volunteer
    first = occurrence("Morning", 9, 3, 2, outgoing)
    work = first.tasks.get()
    volunteer.availability.dates.create(date=DAY)
    volunteer.availability.limits.create(month=DAY.replace(day=1), days=0)
    swap = path(work, "replace", outgoing)
    for url in (path(work), swap):
        assert not client.get(url).context["candidates"]
    outgoing.tasks.clear()
    link = work.assignments.get()
    link.save()
    assert b"Er zijn geen vrijwilligers" in client.get(swap).content
    other = occurrence("Market", 11, 3, 2, volunteer).tasks.get()
    link.task = other
    with pytest.raises(ValidationError, match="Niet inzetbaar"):
        link.save()
    assert work.assignments.get().pk == link.pk
    validation = client.get("/personal/planning/", MONTH).context["check"].validation
    retained = validation.for_assignment(outgoing.pk, work.pk)
    assert {w.category for w in retained.warnings} == {C.UNAVAILABLE}
    assert validation.counts[C.MONTHLY_MAXIMUM] == 1
    for url in (path(work), swap):
        page = client.get(url)
        option, = page.context["candidates"]
        assert option["person"] == volunteer and option["available"]
        row = page.content.decode().split('type="radio"')[1].split("</label>")[0]
        assert "disabled" not in row
        for expected in ("Jos", "Beschikbaar", "Nu 1 werkdag", "Maandlimiet 0",
                         "Meerdere opdrachten", "Overlappende activiteiten", "Maandmaximum overschreden"):
            assert expected in row
    assert work.assignments.get().volunteer == outgoing
    assert client.post(swap, choice(client, swap, volunteer)).status_code == 302
    assert work.assignments.get().volunteer == volunteer


# US-502 AC-01, AC-02, AC-04, AC-11, US-504 AC-07 — Compare rollback and success with the same
# signed preview and both workloads.
def test_atomic_staffing(client, volunteer, admin):
    grant(admin, "Volunteer")
    incoming = admin.volunteer
    item = occurrence("Morning", 9, 3, 2, volunteer)
    work = item.tasks.get()
    incoming.tasks.add(work.definition)
    month = DAY.replace(day=1)
    url = path(work, "replace", volunteer)
    data = choice(client, url, incoming)

    # US-502, US-504 — Count vacancies and warnings from a new read, independent of the edit form.
    def state():
        check = client.get("/personal/planning/", MONTH).context["check"]
        return (records(), check.vacancies, check.validation.counts,
                assigned_days(volunteer, month), assigned_days(incoming, month))

    before = state()
    with patch("planning.views.saved_summary", side_effect=DatabaseError):
        assert client.post(url, data).status_code == 503
    assert state() == before
    writes = []

    # US-502 — Ignore zero-row cleanup of legacy duplicates. Only the occupied row may change.
    def observe(execute, sql, params, many, context):
        result = execute(sql, params, many, context)
        if '"planning_assignment"' in sql and sql.startswith(("UPDATE", "DELETE", "INSERT")):
            if context["cursor"].rowcount:
                writes.append((sql.split()[0], context["cursor"].rowcount))
        return result

    with connection.execute_wrapper(observe):
        assert client.post(url, data).status_code == 302
    assert writes == [("UPDATE", 1)]
    assert before[-2:] == (1, 0) and state()[-2:] == (0, 1)
    assert work.assignments.get().volunteer == incoming
    Assignment.objects.create(task=work, volunteer=volunteer)
    for who, remaining in ((incoming, 1), (volunteer, 0)):
        remove = path(work, "remove", who)
        assert client.post(remove, choice(client, remove)).status_code == 302
        work.refresh_from_db()
        assert work.number_of_volunteers == 2 and work.filled == remaining
        assert assigned_days(who, month) == 0


# US-504 AC-10, US-505 AC-08, AC-09, AC-10 — Follow each category to its explanation and compare two
# reviewers after a correction.
def test_warning_drilldown(client, volunteer):
    second = User.objects.create_user("next@example.org", name="Next", status="approved")
    grant(second, "Coordinator")
    other = Client()
    other.force_login(second)
    first = occurrence("Morning", 9, 3, 2, volunteer)
    occurrence("Delivery", 11, 3, 1, volunteer)
    volunteer.availability.limits.create(month=DAY.replace(day=1), days=0)
    definition = ActivityTaskDefinition.objects.get(name="Groenten")
    volunteer.tasks.add(definition)
    extra = first.tasks.create(definition=definition, name=definition.name, number_of_volunteers=1)
    Assignment.objects.create(task=extra, volunteer=volunteer)
    original = PlanningSnapshot.from_rows
    cashier = first.tasks.get(name="Kassa").pk

    # US-504, US-505 — Model an imported duplicate while leaving the persisted links unique.
    def legacy(rows, dates, limits, **kwargs):
        rows = list(rows)
        return original(rows + [next(r for r in rows if r[1] == cashier)],
                        dates, limits, **kwargs)

    with patch.object(PlanningSnapshot, "from_rows", side_effect=legacy), CaptureQueriesContext(connection) as queries:
        for corrected in (False, True):
            if corrected:
                volunteer.availability.dates.create(date=DAY)
            snapshots = []
            for session in (client, other):
                page = session.get("/planning/", dict(MONTH, check=1))
                check = page.context["check"]
                overview = session.get("/planning/", MONTH)
                counts = [a.warning_count for a in overview.context["activities"]]
                assert counts == [6 - corrected, 4 - corrected]
                snapshots.append((check.validation.counts, counts))
                assert check.total == 6 - corrected and len(check.activity_ids) == 2
                assert check.validation.counts[C.UNAVAILABLE] == 1 - corrected
                html = page.content.decode()
                assert timezone.localtime(check.completed).strftime("%d/%m/%Y om %H:%M") in html
            assert snapshots[0] == snapshots[1]
            if corrected:
                continue
            for category in C:
                section = html.split(f'id="category-{category.value}"')[1].split("</details>")[0]
                href = re.search(r'class="related-assignment" href="([^"]+)"', section)[1]
                assert b"Waarschuwingen bij toewijzing" in client.get(unescape(href)).content
            detail = client.get("/planning/", dict(MONTH, check=1, who=volunteer.pk,
                                                   warning_task=first.tasks.get(name="Kassa").pk))
            text = " ".join(detail.content.decode().split())
            for value in ("Jos · Kassa", "Morning", "15/01/2027", "09:00", "12:00", "1 van 2 ingepland",
                          "Niet beschikbaar op 15/01/2027", "Maandmaximum overschreden in januari 2027",
                          "Ook ingepland voor andere taken", "Ook ingepland op 15/01/2027",
                          "overlappen van 15/01/2027 11:00", "slechts één keer mee"):
                assert value in text
    assert all("volunteers_availabledate" in q["sql"] for q in queries
               if q["sql"].startswith(("UPDATE", "INSERT", "DELETE")))
