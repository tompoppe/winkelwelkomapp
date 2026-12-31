"""US-603/604 – personal and full read-only planning."""
from datetime import date, datetime, timedelta
from unittest.mock import patch
from zoneinfo import ZoneInfo

import pytest
from django.db import DatabaseError

from accounts.roles import grant
from activities.models import Activity, ActivityTaskDefinition
from planning.models import Assignment

pytestmark = pytest.mark.django_db
MINE = "/personal/assignments/"
FULL = "/personal/planning/"
JAN = date(2027, 1, 1)


# US-110, US-203, US-603, US-604 — Create eligible placements shared by both planning tabs.
def assign(user, task):
    user.volunteer.tasks.add(task.definition)
    return Assignment.objects.create(volunteer=user.volunteer, task=task)


# US-110, US-203, US-603, US-604 — Use a month boundary to distinguish the local start month from
# the month in which the activity ends.
@pytest.fixture
def overnight(client, person, task):
    grant(person, "Volunteer")
    client.force_login(person)
    activity = task.activity
    activity.start = datetime(2027, 1, 31, 22, tzinfo=ZoneInfo("Europe/Brussels"))
    activity.end = activity.start + timedelta(hours=4)
    activity.save()
    assign(person, task)
    return activity


# US-203, US-503, US-603, US-604 — Add a second task for grouping and staffing comparisons.
def add_task(activity, name):
    return activity.tasks.create(definition=ActivityTaskDefinition.objects.get(name=name),
                                 name=name, number_of_volunteers=2)


# US-203 AC-06, US-603 AC-01, US-604 AC-01, AC-02, AC-08, AC-09, AC-11, AC-17, AC-18 — Several
# overnight tasks share one disclosure and one working day under BR-008.
def test_one_disclosure_per_occurrence_and_one_day_across_overnight_tasks(
        client, person, admin, overnight):
    grant(admin, "Volunteer")
    shared = add_task(overnight, "Groenten")
    assign(person, shared)
    assign(admin, shared)
    add_task(overnight, "Receptie")
    other = Activity.objects.create(
        definition=overnight.definition, name=overnight.name,
        start=overnight.start + timedelta(minutes=30), end=overnight.end)
    assign(person, add_task(other, "Kassa"))

    page = client.get(MINE, {"month": "2027-01"})
    assert page.context["personal_activities"] == [overnight, other]
    html = page.content.decode()
    assert "1 dag ingepland" in html and "Geen maandmaximum" in html
    assert html.count('<details class="personal-group">') == 2
    first = html.split('<details class="personal-group">')[1]
    summary, team = first.split("</summary>")
    assert "Kassa" in summary and "Groenten" in summary and "Receptie" not in summary
    assert "31/01/2027 – 01/02/2027" in summary and "22:00–02:00" in summary
    assert team.count("Taken en vrijwilligers") == 1
    assert team.count("<mark>Jos (ik)</mark>") == 2
    assert "Anna" in team and "2/2" in team and "Geen toewijzingen" in team
    feb = client.get(MINE, {"month": "2027-02"}).content.decode()
    assert "0 dagen ingepland" in feb and "Je bent deze maand niet ingepland." in feb
    assert '/personal/planning/?month=2027-02">Bekijk volledige planning' in feb


# US-110 AC-03, US-604 AC-03, AC-04, AC-09, AC-12, AC-13, AC-16 — Resolve the assisted volunteer's
# current assignments for the selected month.
@pytest.mark.parametrize("days, label", [(0, "0 dagen"), (1, "1 dag"), (4, "4 dagen")])
def test_assisted_month_uses_target_and_current_data(client, person, admin, overnight, days, label):
    grant(admin, "Coordinator")
    grant(admin, "Volunteer")
    client.force_login(admin)
    target = person.volunteer
    target.availability.limits.create(month=JAN, days=days)
    path = f"/assist/{target.pk}/assignments/?month=2027-01"
    html = client.get(path).content.decode()
    assert "1 dag ingepland" in html and f"Maandmaximum {label}" in html
    assert "<mark>Jos</mark>" in html and "(ik)" not in html
    assert "data-manage" not in html and "waarschuwing" not in html
    Assignment.objects.filter(volunteer=target).delete()
    html = client.get(path).content.decode()
    assert "0 dagen ingepland" in html and "Jos is deze maand niet ingepland." in html
    assert f'/assist/{target.pk}/planning/?month=2027-01' in html


# US-603 AC-08, AC-12, AC-13, US-604 AC-06, AC-07, AC-14 — Preserve full-view filters across tab
# switches without narrowing personal work.
def test_full_filters_restored_without_hiding_personal_work(client, overnight):
    full = client.get(FULL, {"month": "2027-01", "kind": overnight.definition_id, "open": 1})
    assert full.context["no_matches"]
    mine = client.get(MINE + "?" + full.context["tab_query"])
    assert mine.context["personal_activities"] == [overnight]
    assert mine.context["assigned"] == 1
    restored = client.get(FULL + "?" + mine.context["tab_query"])
    assert restored.context["review"] == full.context["review"]
    assert restored.context["no_matches"]
    assert client.get(FULL, {"month": "2027-01"}).context["activities"] == [overnight]


# US-203 AC-10. Supports US-604 AC-09 — A failed monthly read must offer retry without implying zero
# assigned days.
def test_month_failure_offers_retry_without_false_zero(client, overnight):
    with patch("planning.overview.assigned_days", side_effect=DatabaseError):
        page = client.get(MINE, {"month": "2027-01"})
    assert page.status_code == 503 and b"Probeer opnieuw" in page.content
    assert b"0 dagen ingepland" not in page.content


# US-603 AC-12, US-604 AC-11 — Distinguish a month-specific shortcut from restoring the full tab's
# previous range.
def test_empty_shortcut_opens_month_while_tab_restores_range(client, person, overnight):
    grant(person, "Coordinator")
    scope = "scope=range&start=2027-01-01&end=2027-03-31"
    page = client.get(MINE + "?month=2027-02&" + scope + "&open=1")
    assert scope in page.context["tab_query"]
    assert '/personal/planning/?month=2027-02&amp;open=1">Bekijk volledige planning' in page.content.decode()
