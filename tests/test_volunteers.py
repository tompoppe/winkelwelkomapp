from datetime import timedelta

import pytest
from django.utils import timezone

from accounts.models import User
from accounts.roles import grant, revoke
from planning.models import Assignment

pytestmark = pytest.mark.django_db


# US-105 AC-08, US-106 AC-01, AC-02, AC-03, AC-04, AC-05, US-107 AC-01, AC-05, AC-07, US-108 AC-01,
# US-110 AC-07, US-111 AC-01, US-201 AC-02 — Distinguish personal data, another user's profile and
# private account details.
def test_us106_107_108(client, person, admin):
    grant(person, "Volunteer")
    client.force_login(person)
    page = client.get("/profile/").content.decode()
    assert "Geen maandlimiet" in page and "Beschikbaarheid" in page
    assert b"Nog geen taken ingesteld" in client.get("/personal/tasks/").content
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
    page = client.get(path)
    assert page.status_code == 404
    assert b"0 werkdagen" not in page.content and b"Vrijwilliger helpen" not in page.content
    assert client.post(f"/assist/{profile.pk}/limits/", {"month": "2026-05", "days": 7}).status_code == 404
    assert profile.availability.limits.get().days == 0
    assert client.get(f"/assist/{profile.pk}/tasks/").status_code == 404


# US-108 AC-01, AC-02, US-110 AC-01, AC-02, AC-03, AC-04, AC-05, US-201 AC-03, AC-04, AC-05, AC-07,
# US-202 AC-05, US-403 AC-01, US-502 AC-03, US-604 AC-04 — Check coordinator-only delegation across
# profile sections while preserving the actor.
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
    url = base + "availability/"
    data = calendar_data(client, url, timezone.localdate())
    for _ in range(2):
        response = client.post(url, data, follow=True)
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


# US-110 AC-02, US-401 AC-06, US-403 AC-07 — A posted profile ID cannot redirect a personal save to
# another volunteer.
def test_personal_isolation(client, person):
    grant(person, "Volunteer")
    client.force_login(person)
    other = User.objects.create_user("other@example.org", name="Anne", status="approved")
    grant(other, "Volunteer")
    data = calendar_data(client, "/personal/availability/", timezone.localdate())
    data["pk"] = other.volunteer.pk
    assert client.post("/personal/availability/", data).status_code == 302
    assert client.post(f"/assist/{other.volunteer.pk}/availability/", data).status_code == 403
    assert person.volunteer.availability.dates.exists()
    assert not other.volunteer.availability.dates.exists()


# US-107 AC-06, AC-07. Supports US-203 AC-10 — Leave independent profile values readable when one
# query fails.
def test_us107_independent_fields(client, person, admin, monkeypatch):
    from django.db import DatabaseError

    grant(person, "Volunteer")
    grant(admin, "Coordinator")
    client.force_login(admin)
    profile = person.volunteer
    profile.availability.limits.create(month=timezone.localdate().replace(day=1), days=2)

    # US-107, US-203 — Simulate a failed field lookup without making the whole profile
    # unavailable.
    def fail(self):
        raise DatabaseError("unavailable")

    monkeypatch.setattr(type(profile.tasks), "all", fail)
    page = client.get(f"/volunteers/{profile.pk}/").content.decode()
    assert "2 werkdagen" in page
    tasks = client.get(f"/volunteers/{profile.pk}/?tab=tasks").content.decode()
    assert "Taken · Niet beschikbaar" in tasks and "Nog geen taken ingesteld" not in tasks


# US-105 AC-08, US-107 AC-03, AC-04, US-111 AC-05, AC-09 — Search names only and present each
# account once across current roles.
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
    assert '<a href="/volunteers/">Gebruikers</a>' in overview.split("</nav>")[0]
    assert "<h2>Gebruikers</h2>" in overview
    assert '<a href="/volunteers/">Gebruikers zoeken</a>' in overview

    # US-107 — Inspect the rendered results for each name query under the same signed-in actor.
    def results(query=""):
        response = client.get("/volunteers/", {"q": query})
        assert response.status_code == 200
        page = response.content.decode()
        assert all(user.email not in page for user in (person, former, pending, admin))
        return " ".join(page.split("<ul>")[1].split("</ul>")[0].split())

    assert "Geen gebruikers gevonden" in results("Anna")
    assert "Geen gebruikers gevonden" in results("example.org")
    assert ">zoë</span> </li>" in results(" ZOË ")
    listing = results()
    assert listing.index("Alex") < listing.index("Jos") < listing.index("zoë")
    assert ">Alex</span> </li>" in listing
    assert listing.count("Jos") == 1 and listing.count("<a ") == 2
    assert ">Vrijwilliger</a>, <a " in listing
    assert ">Coördinator</a>" in listing
    assert f'/volunteers/{person.volunteer.pk}/?q=oS' in results("oS")


# US-107 AC-01, AC-05, US-111 AC-09 — Return keyboard focus to the selected role link and keep
# private fields out of staff profiles.
@pytest.mark.parametrize("role", ["Volunteer", "Coordinator", "Administrator"])
def test_us107_profile_links(client, person, admin, role):
    grant(person, role)
    grant(admin, "Coordinator")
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


# US-103 AC-05, US-104 AC-07, US-107 AC-02, AC-08, US-110 AC-07, US-111 AC-09, US-201 AC-07,
# US-203 AC-09 — Remove anonymised profiles from search and reject previously valid direct links.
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


# US-108, US-110, US-201, US-202, US-401–US-403, US-502, US-604 — Obtain the baseline from the
# target route to test personal and delegated changes with the correct volunteer identity.
def calendar_data(client, url, *days):
    form = client.get(url).context["form"]
    return {
        "baseline": form.initial["baseline"], "month": form.initial["month"],
        "dates": ", ".join(day.strftime("%d/%m/%Y") for day in days),
    }


# US-110 AC-04, AC-07, US-401 AC-03, US-402 AC-01, US-403 AC-02, AC-03, AC-05, AC-06, AC-09, AC-10 —
# Reject cross-profile and stale baselines while preserving assignments after withdrawal.
def test_assisted_calendar(client, person, admin, task):
    grant(person, "Volunteer")
    grant(admin, "Coordinator")
    grant(admin, "Volunteer")
    client.force_login(admin)
    target = person.volunteer
    url = f"/assist/{target.pk}/availability/"
    dates = target.availability.dates
    today = timezone.localdate()
    past = today - timedelta(days=1)
    later = today + timedelta(days=40)
    dates.create(date=past)
    dates.create(date=today)
    admin.volunteer.availability.dates.create(date=today)
    target.tasks.add(task.definition)
    Assignment.objects.create(task=task, volunteer=target)
    data = calendar_data(client, url, later)
    assert today.strftime("%d/%m/%Y") in data["baseline"]
    headers = {"Accept": "application/json"}
    assert client.post(url, data, headers=headers).status_code == 400
    assert dates.count() == 2
    data = calendar_data(client, url, past, later, later, later + timedelta(days=1))
    data["month"] = later.strftime("%Y-%m")
    assert client.post("/personal/availability/", data, headers=headers).status_code == 400
    result = client.post(url, data, headers=headers).json()
    assert result["location"] == url + "?month=" + data["month"]
    html = client.get(result["location"]).content.decode()
    assert "Toegevoegd: " + later.strftime("%d/%m/%Y") in html
    assert "Ingetrokken: " + today.strftime("%d/%m/%Y") in html
    assert set(dates.values_list("date", flat=True)) == {past, later, later + timedelta(days=1)}
    assert admin.volunteer.availability.dates.get().date == today
    assert target.assignments.get().task == task
    dates.create(date=today)
    assert client.post(url, data, headers=headers).status_code == 400
    assert dates.count() == 4
    revoke(person, "Volunteer")
    assert client.post(url, data, headers=headers).status_code == 404


# US-110 AC-03, US-603 AC-03, US-604 AC-04, AC-05, AC-10, AC-12, AC-16 — Highlight the assisted
# volunteer and keep both planning tabs read-only.
def test_assisted_planning(client, admin, person, task):
    grant(admin, "Coordinator")
    grant(person, "Volunteer")
    client.force_login(admin)
    person.volunteer.tasks.add(task.definition)
    Assignment.objects.create(task=task, volunteer=person.volunteer)
    base = f"/assist/{person.volunteer.pk}/"
    month = timezone.localdate().strftime("%Y-%m")
    html = client.get(base + "planning/").content.decode()
    assert "Volledige planning" in html and "<mark>Jos</mark>" in html
    assert 'class="highlighted"' in html and "(ik)" not in html
    assert "Beheren" not in html and "Activiteit toevoegen" not in html
    assert base + "assignments/?month=" + month in html
    for section in ("assignments", "planning"):
        url = base + section + "/"
        html = client.get(url + "?month=2001-01").content.decode()
        assert "Planning van Jos" in html and "Je werkt voor Jos." in html
        assert "Kassa" not in html and "Stoppen" in html
        assert base + "planning/?month=2001-01" in html
        assert client.post(url).status_code == 405


# US-105 AC-08, US-107 AC-03, US-110 AC-07 — Q-019 hides revoked membership while preserving the
# former profile's limits.
def test_directory_does_not_present_removed_volunteer_role_as_current(client, person, admin):
    grant(person, "Volunteer")
    grant(person, "Coordinator")
    retained = person.volunteer
    retained.availability.limits.create(month=timezone.localdate().replace(day=1), days=2)
    revoke(person, "Volunteer")
    client.force_login(admin)

    listing = client.get("/volunteers/?q=Jos").content.decode()
    assert f'href="/volunteers/coordinator/{person.coordinator.pk}/?q=Jos">Coördinator</a>' in listing
    assert f'href="/volunteers/{retained.pk}/' not in listing
    assert client.get(f"/volunteers/coordinator/{person.coordinator.pk}/").status_code == 200
    assert client.get(f"/volunteers/{retained.pk}/?q=Jos").status_code == 404
    assert retained.availability.limits.get().days == 2


# US-105 AC-08, US-107 AC-03 — Recheck current staff membership when following an old profile URL.
@pytest.mark.parametrize("role", ["Coordinator", "Administrator"])
def test_removed_staff_profile_links(client, person, admin, role):
    grant(person, role)
    client.force_login(admin)
    path = f"/volunteers/{role.lower()}/{getattr(person, role.lower()).pk}/"
    assert client.get(path).status_code == 200
    revoke(person, role)
    assert path not in client.get("/volunteers/?q=Jos").content.decode()
    assert client.get(path).status_code == 404


# US-107 AC-01, AC-07, US-110 AC-02, US-111 AC-09, US-201 AC-01, AC-04, US-202 AC-08, US-203 AC-09 —
# Q-020 exposes only the displayed month and keeps editing controls out of directory profiles.
@pytest.mark.parametrize("role", ["Volunteer", "Coordinator", "Administrator"])
def test_readonly_volunteer_tabs(client, person, task, role):
    from datetime import date

    grant(person, "Volunteer")
    target = person.volunteer
    target.tasks.add(task.definition)
    target.availability.dates.create(date=date(2028, 2, 29))
    target.availability.dates.create(date=date(2028, 3, 5))
    target.availability.limits.create(month=date(2028, 2, 1), days=0)
    viewer = User.objects.create_user("viewer@example.org", name="Bekijk", status=User.Status.APPROVED)
    grant(viewer, role)
    client.force_login(viewer)
    path = f"/volunteers/{target.pk}/"
    params = {"q": "Jo", "month": "2028-02"}
    response = client.get(path, params)
    html = response.content.decode()
    assert response.context["available"] == {date(2028, 2, 29)}
    assert html.count('aria-pressed=') == 29 and html.count('aria-pressed="true"') == 1
    assert html.count('type="button" disabled') == 29
    assert 'id="profile-days" readonly value="0"' in html
    assert "q=Jo&amp;month=2028-03" in html
    assert ("Ingeplande werkdagen" in html) == (role != "Administrator")
    tasks = client.get(path, params | {"tab": "tasks"}).content.decode()
    assert f'type="checkbox" disabled checked> {task.name}' in tasks
    assert 'type="checkbox" disabled>' in tasks
    assert "q=Jo&amp;month=2028-02" in tasks
    for tab, page in (("availability", html), ("tasks", tasks)):
        assert "Opslaan" not in page and "data-baseline" not in page and "data-remove-limit" not in page
        assert "data-edit" not in page and person.email not in page
        assert f'q=Jo&amp;focus={target.pk}' in page and "Naar overzicht" in page
        assert ("Vrijwilliger helpen" in page) == (role == "Coordinator")
        assert (f'/assist/{target.pk}/{tab}/?month=2028-02' in page) == (role == "Coordinator")
        assert client.post(f"{path}?tab={tab}", {"days": 7, "tasks": [], "dates": ""}).status_code == 405
    assert target.availability.limits.get().days == 0 and target.availability.dates.count() == 2
    assert target.tasks.get() == task.definition
    revoke(person, "Volunteer")
    assert client.get(path, params | {"tab": "tasks"}).status_code == 404


# US-106 AC-06 — Fail the owner lookup before either section loads. Retrying the
# same URL must reveal the stored data only after the lookup recovers.
@pytest.mark.parametrize("path, restored", [
    ("/profile/", 'value="6" data-baseline'),
    ("/personal/tasks/", "Kassa"),
])
def test_owner_profile_unavailable(client, person, task, path, restored):
    from unittest.mock import patch
    from django.db import DatabaseError

    grant(person, "Volunteer")
    person.volunteer.tasks.add(task.definition)
    person.volunteer.availability.limits.create(month=timezone.localdate().replace(day=1), days=6)
    client.force_login(person)
    with patch("volunteers.views.Volunteer.current", side_effect=DatabaseError):
        response = client.get(path)
    body = response.content.decode()
    assert response.status_code == 503
    assert "Profiel niet beschikbaar" in body and '<a href="">Probeer opnieuw</a>' in body
    for field in ("Inzetbaar voor", "Kassa", "Maandlimiet", "profile-days", "Maximum per maand"):
        assert field not in body
    retry = client.get(path)
    assert retry.status_code == 200 and restored in retry.content.decode()
