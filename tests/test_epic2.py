from datetime import UTC, date, datetime, timedelta

import pytest
from django.db import DatabaseError

from accounts.roles import grant, revoke
from activities.models import Activity, ActivityTaskDefinition, MannedActivityTask
from planning.models import Assignment
from volunteers.models import Eligibility, MonthLimit

pytestmark = pytest.mark.django_db
JAN = date(2027, 1, 1)
FEB = date(2027, 2, 1)


# US-105–US-107, US-110, US-201–US-203, US-403, US-503, US-504, US-603, US-604 — Start each personal
# editor with an approved volunteer and an empty availability list.
@pytest.fixture
def volunteer(client, person):
    grant(person, "Volunteer")
    client.force_login(person)
    return person.volunteer


# US-106 AC-03, US-107 AC-06, US-201 AC-01, AC-02, AC-04, AC-06, AC-07 — Detect catalogue changes
# while retaining links to retired and missing definitions under Q-009.
def test_us201_configuration_changes(client, volunteer, task, admin):
    path = "/personal/tasks/"
    retired = task.definition
    removed = ActivityTaskDefinition.objects.get(name="Poetsen")
    current = ActivityTaskDefinition.objects.get(name="Chauffeur")
    volunteer.tasks.add(retired, removed, current)
    version = client.get(path).context["form"]["configuration"].value()
    original_ids = set(volunteer.tasks.values_list("pk", flat=True))
    retired.retired = True
    retired.save()
    removed.delete()
    current.name = "Bestuurder"
    current.save()

    for data in ({"configuration": version}, {"tasks": [retired.pk]}, {"tasks": ["abc"]}):
        response = client.post(path, data)
        assert response.context["form"].errors and b"Probeer opnieuw" in response.content
        assert set(Eligibility.objects.values_list("task_id", flat=True)) == original_ids

    page = client.get(path).content.decode()
    assert "Bestuurder" in page and "Kassa" not in page and "Poetsen" not in page
    assert b"/personal/tasks/" in client.get("/profile/").content
    assert client.post(path, {"tasks": [current.pk, current.pk]}).status_code == 302
    assert Eligibility.objects.count() == 3
    assert client.post(path, {}).status_code == 302
    assert set(Eligibility.objects.values_list("task_id", flat=True)) == original_ids - {current.pk}
    Assignment.objects.create(volunteer=volunteer, task=task)
    client.force_login(admin)
    page = client.get(f"/volunteers/{volunteer.pk}/?tab=tasks").content
    assert b"Nog geen taken ingesteld" in page and b"Kassa" not in page
    assert client.post(f"/assist/{volunteer.pk}/tasks/", {}).status_code == 403
    grant(admin, "Coordinator")
    ActivityTaskDefinition.objects.update(retired=True)
    assert b"Geen taken beschikbaar" in client.get(f"/assist/{volunteer.pk}/tasks/").content


# US-202 AC-01, AC-02, AC-03, AC-04, AC-05, AC-08, AC-09, US-203 AC-05 — Keep a zero maximum
# distinct from removal and isolate edits by month.
def test_us202_period_and_removal(client, volunteer, admin):
    path = "/personal/limits/"
    limits = volunteer.availability.limits
    limits.create(month=FEB, days=2)
    for days in (4, 3, 0):
        response = client.post(path, {"month": "2027-01", "days": days}, follow=True)
        assert response.redirect_chain == [(path + "?month=2027-01", 302)]
        assert response.context["form"]["days"].value() == days
        assert b"Maandlimiet verwijderen" in response.content
        assert b"Jos voor januari 2027" in response.content
        assert limits.get(month=FEB).days == 2
    assert client.get(path + "?month=2027-02").context["form"]["days"].value() == 2
    page = client.get("/profile/?month=2027-01").content
    assert b"0 werkdagen" in page and b"Maandlimiet bereikt." in page
    assert b'id="profile-days"' in page and b"/personal/limits/" not in page

    client.force_login(admin)
    assisted = f"/assist/{volunteer.pk}/limits/"
    remove = {"month": "2027-01", "action": "remove"}
    assert client.post(assisted, remove).status_code == 403
    grant(admin, "Coordinator")
    response = client.post(assisted, remove, follow=True)
    assert b"Maandlimiet verwijderd voor Jos voor januari 2027" in response.content
    assert b"Geen maandlimiet" in response.content and b"Maandlimiet verwijderen" not in response.content
    assert limits.get().month == FEB
    assert int(client.session["_auth_user_id"]) == admin.pk


# US-202 AC-06 — Reject invalid periods and nonintegral or out-of-range maxima before writing.
def test_us202_invalid_input(client, volunteer):
    path = "/personal/limits/"
    limit = volunteer.availability.limits.create(month=JAN, days=3)
    for value in ("", "-1", "1.5", "1,5", "abc", "1e2"):
        response = client.post(path, {"month": "2027-01", "days": value})
        assert b"Vul een geheel getal van 0 of meer in." in response.content
    for month in ("", "2027-13", "2027-01-02", "0000-01"):
        response = client.post(path, {"month": month, "action": "remove"})
        assert b"Kies een geldige maand en jaar." in response.content
    limit.refresh_from_db()
    assert limit.days == 3


# US-106, US-107, US-110, US-202, US-203, US-503, US-504, US-603, US-604 — Control the occurrence
# start independently of the test clock to exercise monthly working-day counts.
def assign(volunteer, task, start):
    activity = Activity.objects.create(
        definition=task.activity.definition, name="Winkel", start=start, end=start + timedelta(hours=4),
    )
    work = MannedActivityTask.objects.create(
        activity=activity, definition=task.definition, name="Kassa", number_of_volunteers=1,
    )
    return Assignment.objects.create(task=work, volunteer=volunteer)


# US-106 AC-04, US-202 AC-01, AC-07, US-203 AC-01, AC-02, AC-03, AC-04, AC-05, AC-06, AC-07, AC-08,
# US-504 AC-02, AC-03 — BR-008 derives distinct local working days from the current assignments.
def test_us203_live_comparison(client, volunteer, task):
    volunteer.tasks.add(task.definition)
    path = "/profile/?month=2027-01"
    assert b"Geen maandlimiet" in client.get(path).content
    # Brussels midnight, a second start that day, and an overnight activity.
    assign(volunteer, task, datetime(2026, 12, 31, 23, tzinfo=UTC))
    assign(volunteer, task, datetime(2027, 1, 1, 12, tzinfo=UTC))
    second = assign(volunteer, task, datetime(2027, 1, 2, 9, tzinfo=UTC))
    last = assign(volunteer, task, datetime(2027, 1, 31, 22, tzinfo=UTC))
    assert client.get("/profile/?month=2027-02").context["assigned"] == 0
    assert client.get("/profile/?month=2026-12").context["assigned"] == 0
    for days, status in (
        (4, "Nog 1 werkdag tot de maandlimiet."),
        (3, "Maandlimiet bereikt."),
        (2, "Maandlimiet overschreden met 1 werkdag."),
        (0, "Maandlimiet overschreden met 3 werkdagen."),
    ):
        client.post("/personal/limits/", {"month": "2027-01", "days": days})
        response = client.get(path)
        assert response.context["assigned"] == 3 and status in response.content.decode()
        assert volunteer.assignments.count() == 4
    second.delete()
    last.task.activity.delete()
    assert b"overschreden met 1 werkdag." in client.get(path).content
    volunteer.availability.limits.all().delete()
    response = client.get(path)
    assert response.context["assigned"] == 1 and "comparison" not in response.context


# US-105 AC-03, US-107 AC-01, US-203 AC-08, AC-09 — Retained limits reappear after reinstatement.
# Viewing comparisons also requires schedule access.
def test_us203_retained_profile(client, volunteer, admin):
    volunteer.availability.limits.create(month=JAN, days=1)
    revoke(volunteer.user, "Volunteer")
    client.force_login(admin)
    path = f"/volunteers/{volunteer.pk}/?month=2027-01&q=Jos"
    blocked = client.get(path)
    assert blocked.status_code == 404 and b"1 werkdag" not in blocked.content
    grant(volunteer.user, "Volunteer")
    page = client.get(path).content
    assert b"1 werkdag" in page and b"Ingeplande werkdagen" not in page
    grant(admin, "Volunteer")
    page = client.get(path).content
    assert b"Nog 1 werkdag" in page and b"q=Jos&amp;focus=" in page
    assert volunteer.user.email.encode() not in page and b"Vrijwilliger helpen" not in page
    assert b"Geen maandlimiet" in client.get("/profile/?month=2027-01").content


# US-201, US-202, US-203 — Simulate a database outage to distinguish failed reads from missing
# values and verify rollback on writes.
def fail(*args, **kwargs):
    raise DatabaseError("unavailable")


# US-203 AC-10 — A failed count or limit query must leave the independently loaded value visible.
def test_us203_partial_failure(client, volunteer, monkeypatch):
    volunteer.availability.limits.create(month=JAN, days=4)
    path = "/profile/?month=2027-01"
    with monkeypatch.context() as patch:
        patch.setattr("volunteers.views.assigned_days", fail)
        page = client.get(path).content
        assert b"Niet beschikbaar" in page and b"4 werkdagen" in page
        assert b"Probeer opnieuw" in page and b"tot de maandlimiet" not in page
    monkeypatch.setattr(type(volunteer.availability.limits), "filter", fail)
    page = client.get(path).content
    assert b"Ingeplande werkdagen</dt><dd>0" in page and b"Niet beschikbaar" in page
    assert b"Geen maandlimiet" not in page and b"Probeer opnieuw" in page


# Supports US-201 AC-07, US-202 AC-02 — Preserve the saved limit after a failed write and disable
# editing when task retrieval fails.
def test_failed_writes(client, volunteer, monkeypatch):
    limit = volunteer.availability.limits.create(month=JAN, days=4)
    monkeypatch.setattr(MonthLimit, "save", fail)
    page = client.post("/personal/limits/", {"month": "2027-01", "days": 0})
    assert page.status_code == 503 and b"Maandlimiet niet beschikbaar" in page.content
    limit.refresh_from_db()
    assert limit.days == 4
    monkeypatch.setattr(type(volunteer.tasks), "all", fail)
    page = client.get("/personal/tasks/")
    assert page.status_code == 503 and b"Taken niet beschikbaar" in page.content
    assert b"Probeer opnieuw" in page.content and b"Opslaan" not in page.content


# US-105 AC-02, US-110 AC-07, US-202 AC-08, US-403 AC-06 — Recheck target membership both during
# access polling and on an assisted save.
def test_assistance_access_ends_on_role_loss(client, volunteer, admin):
    grant(admin, "Coordinator")
    client.force_login(admin)
    path = f"/access/?assist={volunteer.pk}"
    assert client.get(path).status_code == 200
    revoke(volunteer.user, "Volunteer")
    assert client.get(path).status_code == 403
    response = client.post(f"/assist/{volunteer.pk}/limits/", {"month": "2027-01", "days": 0})
    assert b"Geen toegang" in response.content and b"Jos" not in response.content
    assert not volunteer.availability.limits.exists()


# Supports US-201 AC-01, AC-07 — Roll back deselections if adding a newly selected task fails.
def test_us201_atomic_replacement(client, volunteer, monkeypatch):
    original, replacement = ActivityTaskDefinition.objects.all()[:2]
    volunteer.tasks.add(original)
    monkeypatch.setattr(type(volunteer.tasks), "add", fail)
    page = client.post("/personal/tasks/", {"tasks": [replacement.pk]})
    assert page.status_code == 503 and b"Probeer opnieuw" in page.content
    assert volunteer.tasks.get() == original


# US-110 AC-03, US-202 AC-05, US-203 AC-08, US-604 AC-16 — Carry the assisted identity and selected
# month through period changes.
def test_assisted_period_navigation(client, volunteer, admin):
    grant(admin, "Coordinator")
    client.force_login(admin)
    volunteer.availability.limits.create(month=JAN, days=4)
    path = f"/assist/{volunteer.pk}/"
    page = client.get(f"/volunteers/{volunteer.pk}/?month=2027-01").content.decode()
    assert "Nog 4 werkdagen" in page and path + "availability/?month=2027-01" in page
    page = client.get(path + "availability/?month=2027-01").content.decode()
    assert path + "planning/?month=2027-01" in page and 'value="4" data-baseline' in page
    response = client.get(path + "limits/?month=2027-01")
    assert response.context["form"]["days"].value() == 4
    assert b"Opslaan voor Jos" in response.content


# US-503 AC-06, US-603 AC-06, US-604 AC-01, AC-06, AC-07, AC-10, AC-13, AC-15. Supports US-203 AC-01
# — Keep the comparison month when following the shortcut to personal assignments.
def test_ux203_profile_to_personal_planning(client, volunteer, task):
    from django.utils import timezone

    volunteer.tasks.add(task.definition)
    first = assign(volunteer, task, datetime(2026, 12, 31, 23, tzinfo=UTC))
    last = assign(volunteer, task, datetime(2027, 1, 31, 22, tzinfo=UTC))
    url = "/personal/assignments/"
    assert client.get(url).context["month"] == timezone.localdate().replace(day=1)
    profile = client.get("/profile/?month=2027-01").content.decode()
    assert f'href="{url}?month=2027-01">Toewijzingen' in profile
    response = client.get(url + "?month=2027-01")
    assert response.context["personal_activities"] == [first.task.activity, last.task.activity]
    assert b"Mijn planning" in response.content and b"Je werkt voor" not in response.content
    assert b'/profile/?month=2027-01' in response.content
    assert b'/personal/planning/?month=2027-01' in response.content
    assert b"Je bent deze maand niet ingepland." in client.get(url + "?month=2027-02").content
    assert b"Kassa" not in client.get(url + "?month=invalid").content
    full = client.get("/personal/planning/?month=2027-01").content
    assert b"Volledige planning" in full and b"Jos (ik)" in full
    assert b'/personal/assignments/?month=2027-01' in full
    assert b"Beheren" not in full and b"Activiteit toevoegen" not in full
    grant(volunteer.user, "Coordinator")
    managed = client.get("/personal/planning/?month=2027-01").content
    assert b"Beheren" in managed and b"Activiteit toevoegen" in managed
    assert client.post(url).status_code == 405


# US-107 AC-01, US-110 AC-02, US-203 AC-09, US-604 AC-05 — Viewing another person's count grants no
# access to their personal schedule.
def test_ux203_comparison_does_not_grant_personal_access(client, volunteer, admin, task):
    grant(admin, "Volunteer")
    target = admin.volunteer
    target.tasks.add(task.definition)
    assign(target, task, datetime(2027, 1, 1, 12, tzinfo=UTC))
    profile = client.get(f"/volunteers/{target.pk}/?month=2027-01")
    assert profile.context["assigned"] == 1
    assert b"Toewijzingen" not in profile.content
    assert client.get(f"/assist/{target.pk}/assignments/?month=2027-01").status_code == 403
    own = client.get(f"/personal/assignments/?month=2027-01&pk={target.pk}")
    assert own.context["personal_activities"] == []
    grant(volunteer.user, "Coordinator")
    revoke(volunteer.user, "Volunteer")
    assert client.get("/personal/assignments/").status_code == 403


# US-603 AC-07, US-604 AC-07 — Keep navigation consistent between both planning tabs.
def test_planning_tabs_share_month_picker_and_styles(client, volunteer):
    styles = set()
    for path in ("/planning/", "/personal/assignments/", "/personal/planning/"):
        html = client.get(path).content.decode()
        picker = html.split('<div class="month-picker">', 1)[1].split("</div>", 1)[0]
        assert picker.index("Vorige maand") < picker.index('name="month"') < picker.index("Volgende maand")
        styles.add(next(line for line in html.splitlines() if "landing.css" in line))
    assert len(styles) == 1
