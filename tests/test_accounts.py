from datetime import timedelta
from io import StringIO

import pytest
from django.core.management import call_command, CommandError
from django.test import Client
from django.utils import timezone

from accounts.models import User, ResetLink
from accounts.roles import roles, revoke, grant
from planning.models import Assignment

pytestmark = pytest.mark.django_db

DATA = {"email": "Jos@Example.org", "name": "José", "password": "test-access-42!"}


# US-101, US-102, US-103, US-104, US-105, US-111, US-112 — Check the public and administrative
# responses as rendered Dutch text.
def html(response):
    return response.content.decode()


# US-104, US-111 — Verify that the first administrator can sign in without Django superuser
# privileges.
def test_bootstrap(client):
    output = StringIO()
    call_command("bootstrap_admin", email=DATA["email"], name=DATA["name"], stdout=output)
    admin = User.objects.get()
    assert roles(admin) == ["Administrator"] and not admin.is_superuser
    assert admin.administrator.user == admin
    assert client.post("/", {"email": DATA["email"], "password": output.getvalue().strip()}).url == "/overview/"
    with pytest.raises(CommandError):
        call_command("bootstrap_admin", email="other@example.org", name="Second")


# US-101, US-102, US-111 — Review removes the registration from the queue. Approval alone grants
# no role under Q-004.
@pytest.mark.parametrize("decision", ["approve", "reject"])
def test_us101_102_registration(client, admin, decision):
    assert "wacht op goedkeuring" in html(client.post("/register/", DATA, follow=True))
    person = User.objects.get(name=DATA["name"])
    assert person.email == DATA["email"]
    assert not roles(person)
    assert "Je hebt nog geen profiel" in html(client.post("/", DATA))
    client.force_login(admin)
    review = f"/registrations/{person.pk}/"
    assert person.name in html(client.get("/registrations/"))
    assert person.email not in html(client.get(review))
    assert client.post(review, {"decision": decision}).url == "/registrations/"
    client.post(review, {"decision": "reject" if decision == "approve" else "approve"})
    person.refresh_from_db()
    assert person.status == ("approved" if decision == "approve" else "rejected")
    assert person.name not in html(client.get("/registrations/"))
    for data in ({"email": " jos@example.org ", "name": "Other"},
                 {"name": " JOSÉ ", "email": "other@example.org"},
                 {"name": "Other", "email": "invalid"}):
        assert client.post("/register/", DATA | data).context["form"].errors
    assert User.objects.count() == 2


# US-101, US-103 — A new assignment changes deletion to anonymisation and both former identifiers
# stay reserved.
def test_us103_reconfirm_and_reserve(client, person, admin, task):
    grant(person, "Volunteer")
    profile = person.volunteer
    profile.tasks.add(task.definition)
    client.force_login(admin)
    path = f"/users/{person.pk}/delete/"
    assert client.get(path).context["action"] == "delete"
    Assignment.objects.create(volunteer=profile, task=task)
    assert client.post(path, {"confirm": "delete"}).context["action"] == "anonymise"
    assert client.post(path, {"confirm": "anonymise"}).url == "/users/"
    person.refresh_from_db()
    assert not person.is_active and not person.has_usable_password() and not roles(person)
    assert Assignment.objects.get().volunteer.user.name.startswith("Anoniem ")
    assert person.email.endswith("@example.invalid")
    assert client.post("/register/", DATA | {"name": "JOS"}).context["form"].has_error("name")
    assert client.post("/register/", DATA | {"email": "TEST@example.org"}).context["form"].has_error("email")


# US-101, US-103, US-111 — Protect the last administrator and verify that actual deletion ends the
# session and frees the identity.
def test_us103_self_removal(client, person, admin):
    client.force_login(admin)
    path = f"/users/{admin.pk}/delete/"
    assert client.post(path, {"confirm": "delete"}).context["action"] == "blocked"
    grant(person, "Administrator")
    assert client.post(path, {"confirm": "delete"}).url == "/"
    assert client.get("/overview/").url == "/"
    assert client.post("/register/", DATA | {"email": admin.email, "name": admin.name}).url == "/"


# US-104, US-105, US-111 — Reject stale role previews and apply grant changes to an already
# signed-in browser.
def test_us104_105_111(client, admin, person):
    client.force_login(admin)
    base = f"/users/{person.pk}/"
    assert person.email not in html(client.get(base))
    path = base + "add/Volunteer/"
    page = client.get(path)
    assert "Planning bekijken." in html(page)
    preview = page.context["preview"]
    assert client.post(path, {"preview": preview}).url == base
    other = Client()
    assert other.post("/", {"email": " TEST@example.org ", "password": DATA["password"]}).url == "/overview/"
    path = base + "remove/Volunteer/"
    page = client.get(path)
    assert "Planning bekijken." in html(page)
    stale = page.context["preview"]
    grant(person, "Coordinator")
    assert "Planning bekijken." not in html(client.get(path))
    assert client.post(path, {"preview": stale}).status_code == 200
    assert "Volunteer" in roles(person)
    assert "Mijn gegevens" in html(other.get("/overview/"))
    client.post(path, {"preview": client.get(path).context["preview"]})
    assert other.get("/profile/").status_code == 403
    assert "Mijn gegevens" not in html(other.get("/overview/"))
    revoke(person, "Coordinator")
    grant(person, "Volunteer")
    assert other.get("/overview/").url == "/"


# US-111 — BR-010 combines current grants on the landing page while keeping administrator
# operations inaccessible.
def test_us109_111_combined(client, person, admin):
    grant(person, "Volunteer")
    grant(person, "Coordinator")
    client.force_login(person)
    page = html(client.get("/overview/"))
    personal = page.split("<h2>Mijn gegevens</h2>")[1].split("</section>")[0]
    assert personal.count("<a ") == 2
    assert 'href="/profile/">Mijn profiel</a>' in personal
    assert 'href="/personal/assignments/">Mijn toewijzingen</a>' in personal
    assert "Gebruikers zoeken" in page and "Beheer" not in page
    for url in (f"/users/{person.pk}/add/Administrator/", f"/users/{admin.pk}/delete/",
                f"/registrations/{admin.pk}/"):
        response = client.post(url)
        assert response.status_code == 403 and "Geen toegang" in html(response)
    assert roles(person) == ["Volunteer", "Coordinator"]


# US-111 — Reject invalid credentials without disclosing account state.
@pytest.mark.parametrize("email", ["test@example.org", "unknown@example.org"])
def test_us111_invalid(client, email, person):
    page = html(client.post("/", {"email": email, "password": "wrong-secret"}))
    assert page.count("E-mailadres of wachtwoord is onjuist.") == 1
    assert "wrong-secret" not in page


# US-112 — Exercise recovery through password replacement and consumption of outstanding links.
def test_us112(client, person, admin, mailoutbox):
    grant(person, "Coordinator")
    other, unaffected = Client(), Client()
    client.force_login(person)
    other.force_login(person)
    unaffected.force_login(admin)
    client.post("/recover/", {"email": person.email.upper()})
    token = mailoutbox[0].body.split("#")[1].split()[0]
    assert "24 uur" in mailoutbox[0].body
    assert client.post("/reset/", {"token": token}).context["screen"] == "reset"
    assert other.get("/account/").status_code == 200
    data = {"token": token, "save": "1", "new": "abc", "repeat": "abc"}
    assert client.post("/reset/", data).context["form"].errors
    data.update(new="new-secret-42!", repeat="new-secret-42!")
    assert "Je wachtwoord is gewijzigd." in html(client.post("/reset/", data))
    assert client.post("/reset/", data).context["screen"] == "expired"
    assert client.get("/account/").url == other.get("/account/").url == "/"
    assert unaffected.get("/account/").status_code == 200
    assert not client.login(email=person.email, password=DATA["password"])
    assert client.login(email=person.email, password=data["new"])


# US-112 — Check the strict expiry boundary and the account states permitted by Q-004.
def test_us112_expiry_and_q004(client, person, mailoutbox):
    for status in ("pending", "rejected", "approved"):
        person.status = status
        person.save()
        response = client.post("/recover/", {"email": person.email})
        assert "Als dit e-mailadres bij ons bekend is" in html(response)
    client.post("/recover/", {"email": "unknown@example.org"})
    assert len(mailoutbox) == 1
    token = mailoutbox[0].body.split("#")[1].split()[0]
    assert client.post("/reset/", {"token": token}).context["screen"] == "reset"
    ResetLink.objects.update(issued=timezone.now() - timedelta(hours=24))
    assert client.post("/reset/", {"token": token, "save": 1}).context["screen"] == "expired"
    assert client.login(email=person.email, password=DATA["password"])
    assert not roles(person)


# US-112 — Q-003 keeps failed delivery indistinguishable from an ordinary recovery request.
def test_q003_delivery_failure(client, person, monkeypatch):
    # US-112 — Simulate a mail transport failure before delivery can be confirmed.
    def fail(*args, **kwargs):
        raise OSError("offline")

    monkeypatch.setattr("accounts.views.send_mail", fail)
    failed = client.post("/recover/", {"email": person.email})
    unknown = client.post("/recover/", {"email": "unknown@example.org"})
    assert failed.context["notice"] == unknown.context["notice"]
    assert not ResetLink.objects.exists()


# US-105, US-111 — Self-demotion must immediately leave the administrator-only area.
def test_us105_self_demotion(client, admin, person):
    client.force_login(admin)
    path = f"/users/{admin.pk}/remove/Administrator/"
    assert "Er moet minstens één beheerder blijven" in html(client.get(path))
    grant(person, "Administrator")
    grant(admin, "Volunteer")
    preview = client.get(path).context["preview"]
    assert client.post(path, {"preview": preview}).url == "/overview/"
    assert client.get("/users/").status_code == 403
    assert client.get("/profile/").status_code == 200


# US-111 — Surface missing login fields before attempting authentication.
def test_us111_missing_fields(client):
    response = client.post("/", {})
    page = html(response)
    for field in ("email", "password"):
        assert response.context["form"].has_error(field, "required")
        assert page.count(f'id="id_{field}_error"') == 1
