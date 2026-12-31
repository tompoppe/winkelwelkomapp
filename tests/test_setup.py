from datetime import datetime, timezone

import pytest
from django.contrib.auth import authenticate
from django.contrib.staticfiles import finders
from django.core.exceptions import ValidationError
from django.db import IntegrityError, connection, transaction
from django.utils import formats
from django.utils.timezone import localtime


# Supports US-111 AC-01 — Check the unauthenticated entry point with the project settings loaded.
def test_landing(client):
    response = client.get("/")
    assert response.status_code == 200
    html = response.content.decode()
    assert '<html lang="nl-be">' in html
    assert "Winkel Welkom" in html and "Inloggen" in html
    assert '<img src="/static/winkel-welkom.webp" alt="Sociale kruidenier"' in html
    assert 'rel="icon" type="image/webp" href="/static/winkel-welkom.webp"' in html
    assert "https://" not in html and "http://" not in html
    for url in html.split('"/static/')[1:]:
        assert finders.find(url.split('"')[0])
    assert client.get("/admin/").status_code == 404


# Supports US-303 AC-01, US-304 AC-01, US-603 AC-06, US-604 AC-08 — Check Belgian display
# conventions across the spring clock change.
def test_belgian_formats():
    before, after = [localtime(datetime(2026, 3, 29, h, tzinfo=timezone.utc)) for h in (0, 1)]
    assert formats.date_format(before, "DATETIME_FORMAT") == "29/03/2026 01:00"
    assert formats.time_format(after) == "03:00"
    assert formats.number_format(1.5) == "1,5"
    assert formats.get_format("FIRST_DAY_OF_WEEK") == 1


# US-101 AC-02. Supports US-111 AC-01 — Verify SQLite integrity, email validation, password storage
# and authentication together.
@pytest.mark.django_db
def test_local_accounts(django_user_model):
    with connection.cursor() as cursor:
        assert cursor.execute("PRAGMA foreign_keys").fetchone() == (1,)
    users = django_user_model.objects
    for email in ("", "invalid"):
        with pytest.raises(ValidationError):
            users.create_user(email, name="Test")
    email = "test@example.org"
    user = users.create_user(email, name="Test")
    assert not user.has_usable_password()
    assert email not in str(user)
    with pytest.raises(IntegrityError), transaction.atomic():
        users.create_user(email, name="Other")
    user.set_password("synthetic-test")
    user.save()
    assert user.password.startswith("argon2$argon2id$")
    assert authenticate(email=email, password="synthetic-test") == user
