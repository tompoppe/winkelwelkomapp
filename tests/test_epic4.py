"""US-401–403: the shared availability editor and BR-007 validation."""
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

import pytest
from django.db import DatabaseError
from django.utils import timezone

from accounts.roles import grant, revoke
from activities.models import MannedActivityTask
from planning.models import Assignment
from planning.monthly import assigned_days
from validation.availability import AvailabilityWarning, availability_warnings
from volunteers.models import AvailableDate

pytestmark = pytest.mark.django_db
PERSONAL = "/personal/availability/"
JSON = {"Accept": "application/json"}


# US-103, US-110, US-203, US-401–US-403, US-504 — Use a current volunteer so access checks and saved
# selections share one identity.
@pytest.fixture
def volunteer(client, person):
    grant(person, "Volunteer")
    client.force_login(person)
    return person.volunteer


# US-103, US-109–US-111, US-201–US-203, US-401–US-403, US-504 — Preserve signed initial values from
# the personal or assisted route while substituting the desired dates.
def draft(client, *days, url=PERSONAL):
    form = client.get(url).context["form"]
    return dict(form.initial, dates=", ".join(day.strftime("%d/%m/%Y") for day in days))


# US-401 AC-01, AC-02, AC-03, AC-07, AC-09, US-402 AC-01, AC-02, AC-06 — Support retries, repeated
# dates and explicit withdrawal of the final selection.
def test_us401_402_empty_register_and_withdraw_last(client, volunteer):
    today = timezone.localdate()
    later = today + timedelta(days=40)
    dates = volunteer.availability.dates
    assert client.get(PERSONAL).context["form"].selection == ""
    data = draft(client, today, later, today)
    data["month"] = later.strftime("%Y-%m")
    for _ in range(2):
        response = client.post(PERSONAL, data, follow=True)
        assert response.context["month"] == later.replace(day=1)
        assert response.context["form"].selection == f"{today:%d/%m/%Y}, {later:%d/%m/%Y}"
    assert dates.count() == 2
    for remaining in [(later,), ()]:
        data = draft(client, *remaining)
        for _ in range(2):
            assert client.post(PERSONAL, data).status_code == 302
            assert tuple(dates.values_list("date", flat=True)) == remaining
    assert client.get(PERSONAL).context["form"].selection == ""


# US-401 AC-04, AC-08 — Reject malformed or incomplete submissions without partially changing the
# calendar.
@pytest.mark.parametrize("invalid", [None, "31/02/2027", "bad", "01/01/2000", ["", ""]])
def test_us401_invalid_batch_is_atomic(client, volunteer, invalid):
    today = timezone.localdate()
    dates = volunteer.availability.dates
    dates.create(date=today)
    data = draft(client, today + timedelta(days=1))
    if invalid is None:
        del data["dates"]
    elif isinstance(invalid, list):
        data["dates"] = invalid
    else:
        data["dates"] += ", " + invalid
    assert client.post(PERSONAL, data, headers=JSON).status_code == 400
    assert dates.get().date == today


# US-401 AC-08, AC-09, US-402 AC-07 — Revalidate editable days at save time when midnight has passed
# since the preview.
def test_us401_402_midnight_revalidation(client, volunteer, monkeypatch):
    today = timezone.localdate()
    tomorrow = today + timedelta(days=1)
    data = draft(client, today, tomorrow)
    monkeypatch.setattr(timezone, "localdate", lambda: tomorrow)
    response = client.post(PERSONAL, data, headers=JSON)
    assert response.status_code == 400 and response.json()["today"] == tomorrow.isoformat()
    assert not volunteer.availability.dates.exists()
    volunteer.availability.dates.create(date=today)
    assert client.post(PERSONAL, draft(client), headers=JSON).status_code == 400
    assert volunteer.availability.dates.get().date == today


# US-203 AC-06, AC-07, US-401 AC-05, US-402 AC-01, AC-02, AC-03, AC-04, AC-05, US-504 AC-01, AC-02,
# AC-05 — Withdrawing an overnight start preserves its placement and restoring the day resolves the
# warning.
def test_us402_overnight_and_restoration(client, volunteer, task):
    year = timezone.localdate().year + 1
    start = datetime(year, 1, 31, 22, tzinfo=ZoneInfo("Europe/Brussels"))
    first, second = start.date(), date(year, 2, 1)
    task.activity.start, task.activity.end = start, start + timedelta(hours=4)
    task.activity.save()
    volunteer.tasks.add(task.definition)
    link = Assignment.objects.create(volunteer=volunteer, task=task)
    month = first.replace(day=1)
    volunteer.availability.limits.create(month=month, days=2)
    warning = AvailabilityWarning(volunteer.pk, first, (link.pk,))
    assert availability_warnings() == [warning]
    for selections, expected in [((first, second), []), ((first,), []), ((), [warning]), ((first,), [])]:
        assert client.post(PERSONAL, draft(client, *selections)).status_code == 302
        assert availability_warnings() == expected
        assert volunteer.assignments.get() == link and assigned_days(volunteer, month) == 1
        assert volunteer.tasks.get() == task.definition
        assert volunteer.availability.limits.get().days == 2


# US-401 AC-02, US-402 AC-04, US-504 AC-01 — BR-007 groups unavailable assignments by person and
# Belgian start day.
def test_br007_groups_by_belgian_day_and_volunteer(volunteer, task, admin):
    year = timezone.localdate().year + 1
    task.activity.start = datetime(year, 1, 31, 23, 30, tzinfo=ZoneInfo("UTC"))
    task.activity.end = task.activity.start + timedelta(hours=2)
    task.activity.save()
    day = date(year, 2, 1)
    other = task.activity.definition.tasks.exclude(pk=task.definition_id).first()
    extra = MannedActivityTask.objects.create(activity=task.activity, definition=other,
                                             name=other.name, number_of_volunteers=2)
    volunteer.tasks.add(task.definition, other)
    links = tuple(Assignment.objects.create(volunteer=volunteer, task=t).pk for t in (task, extra))
    grant(admin, "Volunteer")
    admin.volunteer.tasks.add(other)
    Assignment.objects.create(volunteer=admin.volunteer, task=extra)
    admin.volunteer.availability.dates.create(date=day)
    with timezone.override("UTC"):
        assert availability_warnings() == [AvailabilityWarning(volunteer.pk, day, links)]


# US-110 AC-04, US-403 AC-01, AC-03, AC-05, AC-07, AC-09 — Retry failed assisted writes only while
# the actor still has access.
def test_us403_failure_retry_and_access(client, volunteer, admin, monkeypatch, mailoutbox):
    today = timezone.localdate()
    later = today + timedelta(days=1)
    dates = volunteer.availability.dates
    dates.create(date=today)
    client.force_login(admin)
    url = f"/assist/{volunteer.pk}/availability/"
    assert client.post(url).status_code == 403
    grant(admin, "Coordinator")
    data = draft(client, later, url=url)
    with monkeypatch.context() as patch:
        # US-403 — Simulate a database failure inside the assisted write.
        def fail(*args, **kwargs):
            raise DatabaseError
        patch.setattr(AvailableDate, "save", fail)
        assert client.post(url, data, headers=JSON).status_code == 503
    assert dates.get().date == today
    for _ in range(2):
        response = client.post(url, data, headers=JSON)
        assert dates.get().date == later
    html = client.get(response.json()["location"]).content.decode()
    assert html.count("opgeslagen voor Jos") == 1
    assert "<li>Toegevoegd:" in html and "<li>Ingetrokken:" in html
    # Another lost response must not leak the target's confirmation into
    # a personal edit, even when the Coordinator also has a Volunteer role.
    grant(admin, "Volunteer")
    client.post(url, draft(client, today, url=url), headers=JSON)
    assert b"opgeslagen voor Jos" not in client.get(PERSONAL).content
    assert not mailoutbox
    revoke(admin, "Coordinator")
    assert client.post(url, data).status_code == 403


# US-103 AC-05, US-110 AC-07, US-403 AC-06 — Anonymisation must invalidate the assisted target even
# for previously opened forms.
def test_us403_anonymisation_clears_target(client, volunteer, admin, task):
    volunteer.tasks.add(task.definition)
    Assignment.objects.create(volunteer=volunteer, task=task)
    grant(admin, "Coordinator")
    client.force_login(admin)
    url = f"/assist/{volunteer.pk}/availability/"
    data = draft(client, timezone.localdate(), url=url)
    assert client.post(f"/users/{volunteer.user_id}/delete/", {"confirm": "anonymise"}).status_code == 302
    response = client.post(url, data)
    assert response.status_code == 404
    assert b'<a href="/volunteers/">Terug naar Gebruikers</a>' in response.content
    assert b"Jos" not in response.content and b"data-availability" not in response.content
    assert not volunteer.availability.dates.exists()


# Supports US-401 AC-09 — Prevent a failed read from presenting an empty editable calendar.
def test_us401_load_failure_is_not_an_empty_calendar(client, volunteer):
    volunteer.availability.delete()
    response = client.get(PERSONAL)
    assert response.status_code == 503
    assert b"Probeer opnieuw" in response.content
    assert b"data-availability" not in response.content and b"data-save" not in response.content


# US-403 AC-03 — Escape volunteer names in the combined save receipt.
def test_us403_confirmation_escapes_display_name(client, volunteer, admin):
    volunteer.user.name = "Jos <test>"
    volunteer.user.save()
    grant(admin, "Coordinator")
    client.force_login(admin)
    url = f"/assist/{volunteer.pk}/availability/"
    data = draft(client, timezone.localdate(), url=url)
    html = client.post(url, data, follow=True).content.decode()
    assert "opgeslagen voor Jos &lt;test&gt;" in html and "Jos <test>" not in html
