"""Account lifecycle, permission changes and recovery across independent sessions."""
import re
from datetime import timedelta
from itertools import combinations

import pytest
from django.core.validators import validate_email
from django.test import Client
from django.utils import timezone

from accounts.models import ResetLink, User
from accounts.roles import grant, permissions, roles
from planning.models import Assignment
from volunteers.models import AvailableDate, Eligibility, MonthLimit, Volunteer, VolunteerAvailabilityList

pytestmark = pytest.mark.django_db
PASSWORD = "test-access-42!"
DETAILS = dict(name="Lies", email="lies@example.org", password=PASSWORD)
LABELS = {"Volunteer": "Vrijwilliger", "Coordinator": "Coördinator", "Administrator": "Beheerder"}


# US-101, US-105, US-111 — A valid password alone cannot open a protected page.
def blocked(client, email):
    response = client.post("/", {"email": email, "password": PASSWORD})
    assert "Je hebt nog geen profiel. Neem contact op met de beheerder." in response.content.decode()
    assert client.get("/overview/").url == "/"


# US-101 AC-02, AC-03, US-111 AC-03 — Validate registration before checking roleless access.
def test_registration_gate(client):
    assert client.post("/register/", {"name": "Lies", "password": PASSWORD}).context["form"].has_error("email")
    assert not User.objects.exists()
    assert client.post("/register/", DETAILS).url == "/"
    blocked(client, DETAILS["email"])


# US-102 AC-01, AC-02, AC-06 — Protect both pending records and release rejected identifiers only
# upon deletion.
def test_rejection_boundary(client, person, admin, mailoutbox):
    applicant = Client()
    applicant.post("/register/", DETAILS)
    old = User.objects.get(name="Lies")
    other = User.objects.create_user("other@example.org", name="Other")
    url = f"/registrations/{old.pk}/"
    grant(person, "Coordinator")
    client.force_login(person)
    for decision in ("approve", "reject"):
        assert client.post(url, {"decision": decision}).status_code == 403
        old.refresh_from_db()
        assert old.status == "pending"
    client.force_login(admin)
    before = User.objects.values().get(pk=other.pk)
    assert client.post(url, {"decision": "reject", "reason": "Private reason"}).status_code == 302
    assert "Private reason" not in str(User.objects.values().get(pk=old.pk))
    assert User.objects.values().get(pk=other.pk) == before and not mailoutbox
    applicant.post("/", DETAILS)
    assert applicant.get("/overview/").url == "/"
    for field, fresh in (("name", "New"), ("email", "new@example.org")):
        assert applicant.post("/register/", DETAILS | {field: fresh}).context["form"].errors
    assert client.post(f"/users/{old.pk}/delete/", {"confirm": "delete"}).url == "/users/"
    for field, fresh in (("name", "New"), ("email", "new@example.org")):
        assert applicant.post("/register/", DETAILS | {field: fresh}).url == "/"


# US-103, US-104, US-105, US-111 — Exercise the signed administrator preview for every change.
def change(client, target, operation, role):
    path = f"/users/{target.pk}/{operation}/{role}/"
    preview = client.get(path).context["preview"]
    assert client.post(path, {"preview": preview}).status_code == 302


# US-104 AC-01, AC-03, US-108 AC-02, US-111 AC-01, AC-02, AC-05 — Check the ordered union of tabs
# and private account fields for all seven role sets.
@pytest.mark.parametrize("held", [group for n in range(1, 4) for group in combinations(LABELS, n)])
def test_role_navigation(client, admin, person, held):
    client.force_login(admin)
    for role in held:
        change(client, person, "add", role)
        assert getattr(person, role.lower()).user_id == person.pk
    if len(held) == 1:
        change(client, person, "remove", held[0])
        assert not roles(person)
        change(client, person, "add", held[0])
    assert person.email not in client.get(f"/users/{person.pk}/").content.decode()
    assert admin.email in client.get("/account/").content.decode()
    viewer = Client()
    landing = viewer.post("/", {"email": person.email, "password": PASSWORD}, follow=True)
    assert landing.redirect_chain == [("/overview/", 302)]
    body = landing.content.decode()
    tabs = body.split('id="tabs">')[1].split("</div>")[0]
    personal, coord, manage = (role in held for role in LABELS)
    expected = ["Overzicht"]
    if personal:
        expected.append("Mijn gegevens")
    if personal or coord:
        expected.append("Planning")
    expected.append("Gebruikers")
    if manage:
        expected.append("Beheer")
    assert re.findall(r'>([^<>]+)</a>', tabs) == expected
    assert body.count("Mijn account") == 1 and "Mijn account" in body.split("</header>")[0]
    for path, allowed in (("/profile/", personal), ("/users/", manage),
                          ("/planning/", personal or coord), ("/volunteers/", True)):
        assert viewer.get(path).status_code == (200 if allowed else 403)
    assert ('href="/register/"' in body) == coord
    if coord:
        grant(admin, "Volunteer")
        assisted = viewer.get(f"/assist/{admin.volunteer.pk}/tasks/")
        assert assisted.status_code == 200 and admin.email not in assisted.content.decode()
    if manage:
        managed = viewer.get(f"/users/{admin.pk}/")
        assert managed.status_code == 200 and admin.email not in managed.content.decode()
    account = viewer.get(f"/account/?user={admin.pk}").content.decode()
    for value in (person.name, person.email, ", ".join(LABELS[r] for r in held)):
        assert f"<dd>{value}</dd>" in account
    assert admin.email not in account


# US-108 AC-03 — Reject a forged write even if the actor has account management rights.
def test_account_is_read_only(client, admin):
    client.force_login(admin)
    before = User.objects.values().get(pk=admin.pk)
    assert "<input" not in client.get("/account/").content.decode().split("<main>")[1]
    assert client.post("/account/", DETAILS).status_code == 405
    assert User.objects.values().get(pk=admin.pk) == before


# US-103 AC-01, AC-02, AC-03, AC-07, US-105 AC-06 — Compare populated profiles around cancellation,
# denial and confirmed deletion.
@pytest.mark.parametrize("assigned", [False, True])
def test_account_removal_boundaries(client, person, admin, task, assigned):
    grant(person, "Coordinator")
    grant(admin, "Volunteer")
    profile = admin.volunteer
    profile.tasks.add(task.definition)
    day = timezone.localdate()
    profile.availability.dates.create(date=day)
    profile.availability.limits.create(month=day.replace(day=1), days=5)
    client.post("/recover/", {"email": admin.email})
    if assigned:
        Assignment.objects.create(task=task, volunteer=profile)
    models = (Volunteer, Eligibility, AvailableDate, MonthLimit, VolunteerAvailabilityList,
              ResetLink, User.groups.through, Assignment)
    before = [list(model.objects.values()) for model in models]
    base = f"/users/{admin.pk}/"
    path = base + "delete/"
    client.force_login(person)
    account_before = User.objects.values().get(pk=admin.pk)
    for action in ("delete", "anonymise"):
        assert client.post(path, {"confirm": action}).status_code == 403
        assert User.objects.values().get(pk=admin.pk) == account_before
    client.force_login(admin)
    assert client.post(path, {"confirm": "anonymise" if assigned else "delete"}).context["action"] == "blocked"
    assert client.get("/users/").status_code == 200
    assert before == [list(model.objects.values()) for model in models]
    change(client, admin, "remove", "Volunteer")
    assert roles(admin) == ["Administrator"] and client.get("/users/").status_code == 200
    change(client, admin, "add", "Volunteer")
    grant(person, "Administrator")
    original = permissions(person)
    before = [list(model.objects.values()) for model in models]
    preview = client.get(path).content.decode()
    assert admin.name in preview and "Je wordt uitgelogd" in preview
    assert ("De toewijzingen blijven bestaan" if assigned else "definitief verwijderd") in preview
    assert f'href="{base}">Annuleren' in preview and client.get(base).status_code == 200
    assert before == [list(model.objects.values()) for model in models]
    if not assigned:
        assert client.post(path, {"confirm": "delete"}).url == "/"
        assert not User.objects.filter(pk=admin.pk).exists()
        for model in models:
            if model != User.groups.through:
                assert not model.objects.exists()
        assert permissions(person) == original


# US-103 AC-04, AC-06, US-104 AC-07, US-107 AC-02 — Anonymisation ends the actor's session and
# prevents stale role changes.
def test_anonymised_identities(client, admin, person, task):
    grant(person, "Administrator")
    client.force_login(admin)
    task.number_of_volunteers = 2
    task.save()
    for target in (admin, person):
        grant(target, "Volunteer")
        target.volunteer.tasks.add(task.definition)
        Assignment.objects.create(task=task, volunteer=target.volunteer)
    path = f"/users/{admin.pk}/add/Coordinator/"
    preview = client.get(path).context["preview"]
    link = f"/volunteers/{admin.volunteer.pk}/"
    other = Client()
    other.force_login(person)
    assert "Anna" in other.get(link).content.decode()
    retained = permissions(person)
    assert client.post(f"/users/{admin.pk}/delete/", {"confirm": "anonymise"}).url == "/"
    assert permissions(person) == retained
    assert client.get("/account/").url == "/"
    admin.refresh_from_db()
    assert not admin.is_active and not roles(admin)
    before = User.objects.values().get(pk=admin.pk)
    assert other.post(path, {"preview": preview}).status_code == 404
    assert before == User.objects.values().get(pk=admin.pk) and not roles(admin)
    for url in (link, "/users/", "/volunteers/"):
        page = other.get(url).content.decode()
        assert "Anna" not in page and admin.name not in page and "admin@example.org" not in page
    assert other.get(link).status_code == 404
    for name in ("Anna", admin.name):
        assert not other.get("/volunteers/", {"q": name}).context["people"]
    replacement = User.objects.create_user("new@example.org", name="New", status="approved")
    grant(replacement, "Administrator")
    other.post(f"/users/{person.pk}/delete/", {"confirm": "anonymise"})
    person.refresh_from_db()
    assert not person.is_active and admin.name != person.name and admin.email != person.email
    for target in (admin, person):
        validate_email(target.email)
        assert Assignment.objects.filter(volunteer=target.volunteer).exists()


# US-105 AC-02, AC-04, US-111 AC-03 — A last-role removal closes login while retaining links in all
# periods.
def test_roleless_assignments(client, person, admin, task):
    from activities.models import Activity
    grant(person, "Volunteer")
    person.volunteer.tasks.add(task.definition)
    for offset in (-30, 0, 30):
        start = task.activity.start + timedelta(days=offset)
        item = Activity.objects.create(definition=task.activity.definition, name="Shift",
                                       start=start, end=start + timedelta(hours=1))
        work = item.tasks.create(definition=task.definition, name=task.name, number_of_volunteers=1)
        Assignment.objects.create(task=work, volunteer=person.volunteer)
    links = list(Assignment.objects.values())
    client.force_login(admin)
    change(client, person, "remove", "Volunteer")
    assert list(Assignment.objects.values()) == links
    blocked(Client(), person.email)


# US-112 AC-01, AC-02, AC-03, AC-04, AC-05, AC-06, AC-07 — Follow a mailed link through correction,
# save or expiry.
@pytest.mark.parametrize("outcome", ["save", "expired", "malformed"])
def test_recovery_journey(client, person, mailoutbox, outcome):
    grant(person, "Volunteer")
    active = Client()
    active.force_login(person)
    assert 'href="/recover/"' in client.get("/").content.decode()
    for address in ("", "broken"):
        assert client.post("/recover/", {"email": address}).context["form"].has_error("email")
    for address in ("unknown@example.org", person.email):
        page = client.post("/recover/", {"email": address})
        assert "Als dit e-mailadres bij ons bekend is, ontvang je een e-mail met een resetlink." in page.content.decode()
    message, = mailoutbox
    assert message.to == [person.email] and "Negeer dan deze e-mail" in message.body
    token = message.body.split("#")[1].split()[0]
    assert client.post("/reset/", {"token": token}).context["screen"] == "reset"
    person.refresh_from_db()
    assert person.check_password(PASSWORD) and active.get("/account/").status_code == 200
    data = {"token": token, "save": 1, "new": "abc", "repeat": "abc"}
    weak = client.post("/reset/", data).content.decode()
    assert "at least 8 characters" in weak or "8 tekens" in weak
    data.update(new="new-secret-42!", repeat="new-secret-42!")
    if outcome == "expired":
        ResetLink.objects.update(issued=timezone.now() - timedelta(hours=24))
    if outcome == "malformed":
        data["token"] = "bad-token"
    result = client.post("/reset/", data).content.decode()
    if outcome == "save":
        assert "Je wachtwoord is gewijzigd. Log in met je nieuwe wachtwoord." in result
        assert active.get("/account/").url == "/"
        assert client.post("/", {"email": person.email, "password": data["new"]}).url == "/overview/"
        assert client.get("/users/").status_code == 403
    else:
        assert "Deze link is ongeldig of verlopen." in result
        assert 'href="/recover/">Nieuwe resetlink aanvragen' in result
        person.refresh_from_db()
        assert person.check_password(PASSWORD) and active.get("/account/").status_code == 200
