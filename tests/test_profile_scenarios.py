"""Cross-session profile editing, privacy and subsequent planning checks."""
from datetime import timedelta
from unittest.mock import patch

import pytest
from django.db import DatabaseError, connection
from django.test import Client
from django.test.utils import CaptureQueriesContext
from django.utils import timezone

from accounts.models import User
from accounts.roles import grant, revoke, roles
from planning.models import Assignment
from planning.monthly import assigned_days
from validation.planning import Category as C
from volunteers.models import MonthLimit, Volunteer
from test_assignments import choice, path
from test_epic4 import draft
from test_planning_checks import occurrence

pytestmark = pytest.mark.django_db


# US-106, US-107, US-110, US-111, US-201, US-202, US-401–US-403, US-504 — Keep the Coordinator role
# separate from the owner.
@pytest.fixture
def pair(client, person):
    grant(person, "Volunteer")
    actor = User.objects.create_user("coord@example.org", name="Kai", status="approved")
    grant(actor, "Coordinator")
    client.force_login(actor)
    return actor, person.volunteer


# US-106 AC-01, US-107 AC-06, AC-07, AC-08 — Distinguish an unset maximum, a failed field and an
# unavailable profile on retry.
def test_profile_reads(client, pair, task):
    actor, target = pair
    grant(target.user, "Coordinator")
    target.tasks.add(task.definition)
    day = timezone.localdate()
    target.availability.dates.create(date=day)
    link = f"/volunteers/{target.pk}/"
    assert b"Geen maandlimiet" in client.get(link).content
    target.availability.limits.create(month=day.replace(day=1), days=5)
    owner = Client()
    owner.force_login(target.user)
    page = owner.get("/profile/").content.decode()
    assert "<summary>Jos</summary>" in page and "5 werkdagen" in page
    assert target.tasks.get() in owner.get("/personal/tasks/").context["form"].initial["tasks"]
    assert "Kassa" in owner.get("/personal/tasks/").content.decode()
    with patch.object(type(target.availability.limits), "filter", side_effect=DatabaseError):
        failed = client.get(link)
    assert b"Maximum per maand" in failed.content and b"Niet beschikbaar" in failed.content
    assert failed.context["available"] == {day} and failed.context["assigned"] == 0
    assert b"5 werkdagen" not in failed.content
    with patch.object(Volunteer.objects, "select_related", side_effect=DatabaseError):
        failed = client.get(link)
    assert failed.status_code == 503 and b"Profiel niet beschikbaar" in failed.content
    assert b'<a href="">Probeer opnieuw' in failed.content
    for private in (b"Jos", b"5 werkdagen", b"Kassa", b"profile-days"):
        assert private not in failed.content
    assert b"5 werkdagen" in client.get(link).content


# US-109 AC-01, AC-03 — Use the same combined login for a personal save and an operational placement.
def test_dual_role_workflow(client, person, task):
    grant(person, "Volunteer")
    grant(person, "Coordinator")
    person.volunteer.tasks.add(task.definition)
    overview = client.post("/", {"email": person.email, "password": "test-access-42!"}, follow=True)
    assert b'href="/planning/"' in overview.content
    day = timezone.localdate()
    assert client.post("/personal/availability/", draft(client, day)).status_code == 302
    assert person.volunteer.availability.dates.get().date == day
    assert b"/personal/planning/" in client.get("/planning/").content
    assert path(task) in client.get("/personal/planning/").content.decode()
    assert client.post(path(task), choice(client, path(task), person.volunteer)).status_code == 302
    assert task.assignments.get().volunteer == person.volunteer


# US-110 AC-01, AC-02, AC-04, AC-05, US-201 AC-03, US-202 AC-09, US-402 AC-01, US-403 AC-01, AC-02,
# AC-03 — Keep only current values, receipts and the original placement after assisted edits.
def test_assisted_edits(client, pair, task, admin, mailoutbox):
    actor, target = pair
    grant(admin, "Volunteer")
    assert roles(actor) == ["Coordinator"] and target.user.last_login is None
    base = f"/assist/{target.pk}/"
    assert client.post(f"/users/{target.user_id}/add/Administrator/").status_code == 403
    assert roles(target.user) == ["Volunteer"]
    day = timezone.localdate(task.activity.start)
    month = day.replace(day=1)
    key = day.strftime("%Y-%m")
    url = base + "availability/"
    with CaptureQueriesContext(connection) as queries:
        page = client.post(base + "tasks/", {"tasks": [task.definition_id]}, follow=True)
        assert b"Taken opgeslagen voor Jos." in page.content
        assert target.tasks.get() == task.definition and not admin.volunteer.tasks.exists()
        for maximum in (4, 3):
            page = client.post(base + "limits/", {"month": key, "days": maximum}, follow=True)
            assert b"Maandlimiet opgeslagen voor Jos" in page.content
        assert target.availability.limits.get().days == 3
        assert not admin.volunteer.availability.limits.exists()
        page = client.post(url, draft(client, day, url=url), follow=True)
        assert b"opgeslagen voor Jos" in page.content and day.strftime("%d/%m/%Y").encode() in page.content
        row = Assignment.objects.create(task=task, volunteer=target)
        page = client.post(url, draft(client, url=url), follow=True)
        assert b"Ingetrokken" in page.content and b"voor Jos" in page.content
        assert client.get(url).context["form"].selection == ""
    writes = [q["sql"] for q in queries if q["sql"].startswith("INSERT")]
    assert writes and all(sql.split('"')[1] in {
        "volunteers_eligibility", "volunteers_availabledate", "volunteers_monthlimit",
        "planning_assignment", "django_session"} for sql in writes)
    assert not mailoutbox and not target.availability.dates.exists()
    assert not admin.volunteer.availability.dates.exists()
    assert assigned_days(target, month) == 1 and Assignment.objects.get() == row
    assert client.get("/planning/", {"month": key}).context["check"].validation.counts[C.UNAVAILABLE] == 1
    assert client.get("/account/").wsgi_request.user == actor


# US-111 AC-07, US-201 AC-04, AC-07, US-401 AC-06, US-403 AC-09 — Reject forged or stale writes
# without partially applying the submitted changes.
def test_denied_edits(client, pair, task, admin):
    actor, target = pair
    grant(admin, "Volunteer")
    today = timezone.localdate()
    target.tasks.add(task.definition)
    target.availability.dates.create(date=today)
    base = f"/assist/{target.pk}/"
    url = base + "availability/"
    invalid = draft(client, today - timedelta(days=1), today + timedelta(days=1), url=url)
    assert client.post(url, invalid).context["form"].errors
    assert target.availability.dates.get().date == today
    owner = Client()
    owner.force_login(target.user)
    assert owner.post(f"/assist/{admin.volunteer.pk}/availability/", invalid).status_code == 403
    assert target.availability.dates.get().date == today and not admin.volunteer.availability.dates.exists()
    assert client.post("/personal/tasks/", {"tasks": [task.definition_id]}).status_code == 403
    assert not hasattr(actor, "volunteer")
    assert client.get(base + "tasks/").status_code == 200
    grant(actor, "Administrator")
    revoke(actor, "Coordinator")
    denied = client.post(base + "tasks/", {})
    assert denied.status_code == 403 and b"Geen toegang" in denied.content
    assert client.get("/users/").status_code == 200
    grant(actor, "Coordinator")
    revoke(target.user, "Volunteer")
    gone = client.post(base + "tasks/", {})
    assert gone.status_code == 404 and b"Geen toegang" in gone.content and b"Terug naar" in gone.content
    assert target.tasks.get() == task.definition


# US-202 AC-07, US-401 AC-02, US-504 AC-03, AC-05, AC-08 — Recheck two types on one day and three
# working days after independent owner saves.
def test_live_workload(client, pair):
    _, target = pair
    owner = Client()
    owner.force_login(target.user)
    start = (timezone.localdate().replace(day=1) + timedelta(days=32)).replace(day=1)
    days = [start + timedelta(days=i) for i in range(3)]
    key = start.strftime("%Y-%m")
    for day in days[:2]:
        occurrence("Winkelopening", 9, 2, 1, target, day)
    occurrence("Vervoer", 14, 1, 1, target, start)
    links = list(Assignment.objects.values())
    assert assigned_days(target, start) == 2

    # US-202, US-401, US-504 — Reuse the original overview URL and check every warning category.
    def check(selection, maximum, expected):
        url = "/personal/availability/"
        assert owner.post(url, draft(owner, *selection)).status_code == 302
        data = {"month": key, "days": maximum} if maximum else {"month": key, "action": "remove"}
        assert owner.post("/personal/limits/", data).status_code == 302
        page = client.get("/planning/", {"month": key, "check": 1})
        warnings = page.context["check"].validation.warnings
        assert {w.category for w in warnings} == expected | {C.SAME_DAY}
        assert list(Assignment.objects.values()) == links

    check(days, 2, set())
    occurrence("Winkelopening", 9, 2, 1, target, days[2])
    links = list(Assignment.objects.values())
    assert assigned_days(target, start) == 3
    check(days, 2, {C.MONTHLY_MAXIMUM})
    check(days, 3, set())
    check(days[1:], 2, {C.MONTHLY_MAXIMUM, C.UNAVAILABLE})
    check(days, 2, {C.MONTHLY_MAXIMUM})
    check(days, 3, set())
    check(days[1:], 2, {C.MONTHLY_MAXIMUM, C.UNAVAILABLE})
    check(days[1:], None, {C.UNAVAILABLE})
    assert not MonthLimit.objects.exists()
