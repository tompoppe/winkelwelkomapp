"""Personal profile redesign — UX-106, UX-201, UX-202 and UX-401."""
import json
from datetime import date
from unittest.mock import patch

import pytest
from django.db import DatabaseError
from django.utils import timezone

from accounts.roles import grant, revoke
from volunteers.models import MonthLimit

pytestmark = pytest.mark.django_db


# US-106, US-110, US-111, US-201, US-202, US-401, US-403 — Open the personal editor using the same
# profile that owns the saved draft.
@pytest.fixture
def volunteer(client, person):
    grant(person, "Volunteer")
    client.force_login(person)
    return person.volunteer


# US-106 AC-01, US-201 AC-01 — Preserve the selected month when switching tabs and saving
# eligibility.
def test_tasks_tab(client, volunteer, task):
    path = "/personal/tasks/?month=2027-02"
    page = client.get(path)
    html = page.content.decode()
    tabs = html.split('data-sections', 1)[1].split('</nav>', 1)[0]
    assert tabs.count("<a ") == 2
    assert 'href="/profile/?month=2027-02">Beschikbaarheid' in tabs
    assert f'aria-current="page" href="{path}">Taken' in tabs
    assert 'href="/overview/">Naar overzicht' in html
    assert "Naar mijn profiel" not in html
    data = {"configuration": page.context["form"]["configuration"].value(), "tasks": [task.definition_id]}
    saved = client.post(path, data, follow=True)
    assert saved.redirect_chain == [(path, 302)]
    assert volunteer.tasks.get() == task.definition
    assert list(map(int, saved.context["form"]["tasks"].value())) == [task.definition_id]


# US-106, US-110, US-111, US-202, US-401, US-403 — Reproduce the browser's combined submission using
# a separate signed fragment for each edited month.
def draft(client, path, changes):
    page = client.get(path, {"month": "2027-01"})
    data = page.context["form"].initial.copy()
    data["dates"] = timezone.localdate().strftime("%d/%m/%Y")
    pending = {}
    for month, value in changes.items():
        fragment = client.get(path, {"month": month, "fragment": "limit"})
        assert b"id=\"profile-days\"" in fragment.content and b"id=\"calendar\"" not in fragment.content
        pending[month] = {"baseline": fragment.context["limit_token"], "days": value}
    return data | {"changes": json.dumps(pending)}


# US-202 AC-03, AC-04, AC-09, US-401 AC-09. Supports US-106 AC-01 — Q-016 saves dates and multiple
# monthly maxima in one request.
def test_combined_months(client, volunteer):
    path = "/profile/"
    limits = volunteer.availability.limits
    limits.create(month=date(2027, 1, 1), days=2)
    limits.create(month=date(2027, 3, 1), days=0)
    page = client.get(path, {"month": "2027-01"}).content.decode()
    assert page.count('class="month-nav"') == page.count("data-save") == 1
    assert 'aria-current="page" href="/profile/?month=2027-01">Beschikbaarheid' in page
    assert 'href="/overview/">Naar overzicht' in page
    assert "Nog 2 werkdagen" in page
    data = draft(client, path, {"2027-01": "0", "2027-02": "4", "2027-03": None})
    for _ in range(2):
        response = client.post(path, data, follow=True)
        assert response.redirect_chain == [("/profile/?month=2027-01", 302)]
        assert b"Maandlimiet maart 2027: verwijderd" in response.content
        assert b"Maandlimiet bereikt" in response.content
        assert volunteer.availability.dates.get().date == timezone.localdate()
        assert dict(limits.values_list("month", "days")) == {date(2027, 1, 1): 0, date(2027, 2, 1): 4}


# US-202 AC-06. Supports US-401 AC-02 — Reject the entire draft when even one month has an invalid
# maximum.
@pytest.mark.parametrize("bad", ["", "-1", "3.5", "1e2", "abc", 99999999999999999999999])
def test_bad_limit_rejects_all_edits(client, volunteer, bad):
    data = draft(client, "/profile/", {"2027-01": 1, "2027-02": bad})
    result = client.post("/profile/", data, headers={"Accept": "application/json"})
    assert result.status_code == 400
    assert not volunteer.availability.limits.exists() and not volunteer.availability.dates.exists()


# Supports US-202 AC-02, US-401 AC-02 — Preserve committed data after a concurrent limit change or a
# failed batch write.
def test_stale_month_and_failed_write(client, volunteer):
    data = draft(client, "/profile/", {"2027-01": 2, "2027-02": 0})
    with patch.object(MonthLimit, "save", side_effect=DatabaseError):
        assert client.post("/profile/", data).status_code == 503
    assert not volunteer.availability.dates.exists()
    volunteer.availability.limits.create(month=date(2027, 2, 1), days=4)
    result = client.post("/profile/", data, headers={"Accept": "application/json"})
    assert result.status_code == 400 and "Maandlimiet gewijzigd" in result.json()["error"]
    assert volunteer.availability.limits.get().days == 4 and not volunteer.availability.dates.exists()


# US-110 AC-01, AC-04, US-111 AC-07, US-202 AC-05, AC-08, US-403 AC-10 — Apply combined changes only
# to the assisted profile.
def test_assisted_combined_draft(client, volunteer, admin):
    grant(admin, "Coordinator")
    grant(admin, "Volunteer")
    client.force_login(admin)
    path = f"/assist/{volunteer.pk}/availability/"
    data = draft(client, path, {"2027-01": "3"})
    token = json.loads(data["changes"])["2027-01"]["baseline"]
    own = draft(client, "/profile/", {"2027-01": "3"})
    own["changes"] = data["changes"]
    assert client.post("/profile/", own, headers={"Accept": "application/json"}).status_code == 400
    invalid = json.dumps({"2027-02": {"days": 0, "baseline": token}})
    assert client.post(path, data | {"changes": invalid}, headers={"Accept": "application/json"}).status_code == 400
    page = client.post(path, data, follow=True)
    assert b"Je werkt voor Jos." in page.content and b"Opslaan voor Jos" in page.content
    assert volunteer.availability.limits.get().days == 3 and volunteer.availability.dates.count() == 1
    assert not admin.volunteer.availability.limits.exists() and not admin.volunteer.availability.dates.exists()
    revoke(admin, "Coordinator")
    assert client.get(path, {"fragment": "limit"}).status_code == 403
    assert client.post(path, data).status_code == 403
