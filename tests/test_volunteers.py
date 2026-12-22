import pytest
from django.utils import timezone

from accounts.models import User
from accounts.roles import grant, revoke
from planning.models import Assignment

pytestmark = pytest.mark.django_db


def test_us106_107_108(client, person, admin):
    grant(person, "Volunteer")
    client.force_login(person)
    page = client.get("/profile/").content.decode()
    assert "Nog geen taken ingesteld" in page and "Geen maandlimiet" in page
    assert person.email not in page
    assert person.email in client.get("/account/").content.decode()
    profile = person.volunteer
    profile.availability.limits.create(month=timezone.localdate().replace(day=1), days=0)
    assert "0 werkdagen" in client.get("/profile/").content.decode()
    client.force_login(admin)
    path = f"/volunteers/{profile.pk}/"
    assert client.get(path).status_code == 403
    grant(admin, "Coordinator")
    assert client.get("/profile/").status_code == 403
    assert "Geen vrijwilligers gevonden" in client.get("/volunteers/?q=xyz").content.decode()
    page = client.get(path + "?q=JO").content.decode()
    assert "0 werkdagen" in page and person.email not in page
    assert "q=JO&amp;focus=" in page
    assert "autofocus" in client.get(f"/volunteers/?q=JO&focus={profile.pk}").content.decode()
    revoke(person, "Volunteer")
    assert "Profiel niet beschikbaar" in client.get(path).content.decode()
    assert client.get(f"/assist/{profile.pk}/tasks/").status_code == 404


def test_us110(client, person, admin, task, mailoutbox):
    grant(person, "Volunteer")
    profile = person.volunteer
    client.force_login(admin)
    base = f"/assist/{profile.pk}/"
    assert client.get(base + "availability/").status_code == 403
    grant(admin, "Coordinator")
    for section in ("availability", "limits", "tasks", "assignments", "planning"):
        page = client.get(base + section + "/").content.decode()
        assert "Je werkt voor Jos." in page and "Anna" in page and person.email not in page
    for _ in range(2):
        response = client.post(base + "availability/", {
            "date": "12/05/2026", "available": "yes"
        }, follow=True)
        assert "opgeslagen voor Jos" in response.content.decode()
    assert profile.availability.dates.count() == 1
    assert client.post(base + "tasks/", {"tasks": [task.definition_id]}).status_code == 302
    Assignment.objects.create(task=task, volunteer=profile)
    assert "Kassa" in client.get(base + "assignments/").content.decode()
    assert "Jos" in client.get("/planning/").content.decode()
    client.post(base + "limits/", {"month": "2026-05", "days": 0})
    assert profile.availability.limits.get().days == 0
    client.post(base + "limits/", {"month": "2026-05", "days": ""})
    assert not profile.availability.limits.exists()
    client.post(base + "tasks/", {})
    assert not profile.tasks.exists() and profile.assignments.exists()
    assert not mailoutbox
    page = client.get("/account/").content.decode()
    assert admin.email in page and person.email not in page
    revoke(admin, "Coordinator")
    assert client.post(base + "tasks/", {"tasks": [task.definition_id]}).status_code == 403
    assert not profile.tasks.exists()


def test_personal_isolation(client, person):
    grant(person, "Volunteer")
    client.force_login(person)
    other = User.objects.create_user("other@example.org", name="Anne", status="approved")
    grant(other, "Volunteer")
    data = {"date": "01/05/2026", "available": "yes", "pk": other.volunteer.pk}
    assert client.post("/personal/availability/", data).status_code == 302
    assert client.post(f"/assist/{other.volunteer.pk}/availability/", data).status_code == 403
    assert person.volunteer.availability.dates.exists()
    assert not other.volunteer.availability.dates.exists()


def test_us107_independent_fields(client, person, admin, monkeypatch):
    from django.db import DatabaseError

    grant(person, "Volunteer")
    grant(admin, "Coordinator")
    client.force_login(admin)
    profile = person.volunteer
    profile.availability.limits.create(month=timezone.localdate().replace(day=1), days=2)

    def fail(self):
        raise DatabaseError("unavailable")

    monkeypatch.setattr(type(profile.tasks), "all", fail)
    page = client.get(f"/volunteers/{profile.pk}/").content.decode()
    assert "Niet beschikbaar" in page and "2 werkdagen" in page
