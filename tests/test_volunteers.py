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
    page = client.get(path).content.decode()
    assert "0 werkdagen" in page and "Vrijwilliger helpen" not in page
    assert client.get("/profile/").status_code == 403
    grant(admin, "Coordinator")
    assert client.get("/profile/").status_code == 403
    assert "Geen gebruikers gevonden" in client.get("/volunteers/?q=xyz").content.decode()
    page = client.get(path + "?q=JO").content.decode()
    assert "0 werkdagen" in page and person.email not in page
    assert f"q=JO&amp;focus={profile.pk}" in page and "Alle gebruikers" in page
    assert "autofocus" in client.get(f"/volunteers/?q=JO&focus={profile.pk}").content.decode()
    revoke(person, "Volunteer")
    page = client.get(path).content.decode()
    assert "0 werkdagen" in page and "Vrijwilliger helpen" not in page
    assert client.post(f"/assist/{profile.pk}/limits/", {"month": "2026-05", "days": 7}).status_code == 404
    assert profile.availability.limits.get().days == 0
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
    client.post(base + "limits/", {"month": "2026-05", "action": "remove"})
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


def test_us107_search_all_accounts(client, person, admin):
    assert client.get("/volunteers/").url == "/"
    grant(person, "Volunteer")
    grant(person, "Coordinator")
    former = User.objects.create_user("former@example.org", name="zoë", status=User.Status.APPROVED)
    grant(former, "Volunteer")
    revoke(former, "Volunteer")
    pending = User.objects.create_user("pending@example.org", name="Alex")
    client.force_login(admin)
    overview = client.get("/overview/").content.decode()
    assert "Gebruikers zoeken" in overview and "Vrijwilligers" in overview

    def results(query=""):
        response = client.get("/volunteers/", {"q": query})
        assert response.status_code == 200
        page = response.content.decode()
        assert all(user.email not in page for user in (person, former, pending, admin))
        return " ".join(page.split("<ul>")[1].split("</ul>")[0].split())

    assert "Geen gebruikers gevonden" in results("Anna")
    assert "Geen gebruikers gevonden" in results("example.org")
    assert f"/volunteers/{former.volunteer.pk}/" in results(" ZOË ")
    listing = results()
    assert listing.index("Alex") < listing.index("Jos") < listing.index("zoë")
    assert ">Alex</span> </li>" in listing
    assert listing.count("Jos") == 1 and listing.count("<a ") == 3
    assert ">Vrijwilliger</a>, <a " in listing
    assert ">Coördinator</a>" in listing
    assert f'/volunteers/{person.volunteer.pk}/?q=oS' in results("oS")


@pytest.mark.parametrize("role", ["Volunteer", "Coordinator", "Administrator"])
def test_us107_profile_links(client, person, admin, role):
    grant(person, role)
    grant(admin, "Coordinator")
    revoke(admin, "Coordinator")
    client.force_login(person)
    for kind, label in [("coordinator", "Coördinator"), ("administrator", "Beheerder")]:
        pk = getattr(admin, kind).pk
        path = f"/volunteers/{kind}/{pk}/?q=Ann"
        page = client.get("/volunteers/?q=Ann").content.decode()
        assert f'href="{path}">{label}</a>' in page
        detail = client.get(path).content.decode()
        assert "Anna" in detail and label in detail and admin.email not in detail
        assert "Inzetbaar voor" not in detail and "Maximum per maand" not in detail
        assert "Vrijwilliger helpen" not in detail
        focus = f"{kind}-{pk}"
        assert f"q=Ann&amp;focus={focus}" in detail
        listing = client.get(f"/volunteers/?q=Ann&focus={focus}").content.decode()
        assert listing.count("autofocus") == 1 and f'autofocus href="{path}"' in listing


def test_us107_anonymised_profiles(client, person, admin, task):
    grant(person, "Volunteer")
    grant(person, "Coordinator")
    grant(admin, "Coordinator")
    profile = person.volunteer
    profile.tasks.add(task.definition)
    Assignment.objects.create(volunteer=profile, task=task)
    client.force_login(admin)
    path = f"/volunteers/{profile.pk}/"
    assert "Vrijwilliger helpen" in client.get(path).content.decode()
    client.post(f"/users/{person.pk}/delete/", {"confirm": "anonymise"})
    person.refresh_from_db()
    assert not person.is_active
    for query in ("", "Jos", person.name):
        assert "Geen gebruikers gevonden" in client.get("/volunteers/", {"q": query}).content.decode()
    for url in (path, f"/volunteers/coordinator/{person.coordinator.pk}/"):
        response = client.get(url)
        assert response.status_code == 404
        assert "Profiel niet beschikbaar" in response.content.decode()
        assert person.name not in response.content.decode()
    assert client.post(f"/assist/{profile.pk}/tasks/", {}).status_code == 404
    assert profile.tasks.get() == task.definition
