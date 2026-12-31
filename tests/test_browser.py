"""Exercise the browser interactions against Django's isolated live test server."""
from contextlib import contextmanager
from unittest.mock import patch

import pytest
from django.conf import settings
from django.utils import timezone
from playwright.sync_api import expect, sync_playwright

from accounts.models import User
from accounts.roles import grant
from reporting.pdf import render_pdf

# US-110, US-403, US-602 — Restore the roles and activity catalogue seeded by migrations
# after each live-server transaction test flushes its database.
pytestmark = pytest.mark.django_db(transaction=True, serialized_rollback=True)


# US-110, US-403, US-602 — Share only the test client's authenticated session with a fresh
# browser context. Keep ORM setup and assertions outside Playwright's event loop.
@contextmanager
def coordinator_page(live_server, client, actor):
    grant(actor, "Coordinator")
    client.force_login(actor)
    cookie = settings.SESSION_COOKIE_NAME
    with sync_playwright() as driver:
        with driver.chromium.launch() as browser:
            page = browser.new_page(base_url=live_server.url)
            page.context.add_cookies([{
                "name": cookie, "value": client.cookies[cookie].value, "url": live_server.url,
            }])
            yield page


# US-110, US-403 — Start with two distinct stored maxima so a stale target is observable
# even when both calendars start empty.
@pytest.fixture
def targets(person):
    other = User.objects.create_user("other@example.org", name="Eva", status=User.Status.APPROVED)
    month = timezone.localdate().replace(day=1)
    for user, days in ((person, 2), (other, 5)):
        grant(user, "Volunteer")
        user.volunteer.availability.limits.create(month=month, days=days)
    return person.volunteer, other.volunteer


# US-110, US-403 — Choose through the directory and check the target in both the banner
# and the loaded editor, separately from the account menu.
def choose_volunteer(page, target, days):
    page.locator("main li").filter(has_text=target.user.name).get_by_text("Vrijwilliger").click()
    page.get_by_role("link", name="Vrijwilliger helpen").click()
    expect(page.locator("[data-assist]")).to_have_attribute("data-assist", str(target.pk))
    expect(page.locator("h1")).to_have_text(target.user.name)
    expect(page.locator("#profile-days")).to_have_value(str(days))
    expect(page.locator("[data-save]")).to_be_disabled()


# US-110 AC-06 — Switching loads a different saved profile. Stopping returns to the
# directory without changing the coordinator's account or retaining assisted navigation.
def test_switch_volunteer_and_stop(live_server, client, admin, targets):
    first, second = targets
    with coordinator_page(live_server, client, admin) as page:
        page.goto("/volunteers/")
        choose_volunteer(page, first, 2)
        page.locator("[data-switch]").click()
        choose_volunteer(page, second, 5)
        expect(page.locator(".account summary")).to_have_text(admin.name)
        page.locator("[data-stop]").click()
        expect(page).to_have_url(live_server.url + "/volunteers/")
        expect(page.locator("[data-assist]")).to_have_count(0)
        expect(page.locator("[data-planning]")).to_have_attribute("href", "/planning/")
        expect(page.locator(".account summary")).to_have_text(admin.name)


# US-403 AC-04, US-110 AC-06 — Dismissing the prompt keeps the draft on its original
# profile. Accepting discards both dates and limits before another target loads.
def test_switch_discards_only_after_confirmation(live_server, client, admin, targets):
    first, second = targets
    with coordinator_page(live_server, client, admin) as page:
        page.goto("/volunteers/")
        choose_volunteer(page, first, 2)
        today = page.locator('#calendar [aria-current="date"]')
        today.click()
        page.locator("#profile-days").fill("7")
        prompts = []

        # US-110, US-403 — Distinguish the discard prompt from a generic browser warning.
        def confirm_switch(dialog):
            prompts.append((dialog.type, dialog.message))
            if len(prompts) == 1:
                dialog.dismiss()
            else:
                dialog.accept()

        page.on("dialog", confirm_switch)
        page.locator("[data-switch]").click()
        expect(today).to_have_attribute("aria-pressed", "true")
        expect(page.locator("#profile-days")).to_have_value("7")
        page.locator("[data-switch]").click()
        choose_volunteer(page, second, 5)
        assert prompts == [("confirm", "Niet-opgeslagen wijzigingen verwerpen?")] * 2
        expect(today).to_have_attribute("aria-pressed", "false")
        expect(page.locator(".account summary")).to_have_text(admin.name)
    for target, days in ((first, 2), (second, 5)):
        assert not target.availability.dates.exists()
        assert target.availability.limits.get().days == days


# US-403 AC-08, US-110 AC-06 — Stop abandons the current draft and clears the target.
def test_stop_without_saving(live_server, client, admin, targets):
    first, _ = targets
    with coordinator_page(live_server, client, admin) as page:
        page.goto("/volunteers/")
        choose_volunteer(page, first, 2)
        page.locator('#calendar [aria-current="date"]').click()
        page.locator("#profile-days").fill("9")
        expect(page.locator("[data-save]")).to_be_enabled()
        page.locator("[data-stop]").click()
        expect(page).to_have_url(live_server.url + "/volunteers/")
        expect(page.locator("[data-assist]")).to_have_count(0)
        expect(page.locator(".account summary")).to_have_text(admin.name)
        choose_volunteer(page, first, 2)
        expect(page.locator('#calendar [aria-current="date"]')).to_have_attribute("aria-pressed", "false")
    assert not first.availability.dates.exists()
    assert first.availability.limits.get().days == 2


# US-602 AC-15 — Fail only the first download request. Compare the browser's saved file
# with the original render, including its timestamp, and reject any second generation.
def test_retry_download_keeps_original_pdf(live_server, client, person, task):
    day = timezone.localdate(task.activity.start).isoformat()
    originals = []

    # US-602 AC-15 — Capture the real renderer's output before any network interruption.
    def capture_pdf(snapshot, generated):
        originals.append(render_pdf(snapshot, generated))
        return originals[-1]

    with patch("reporting.views.render_pdf", side_effect=capture_pdf):
        with coordinator_page(live_server, client, person) as page:
            page.goto(f"/planning/report/?start={day}&end={day}&check=1")
            page.get_by_role("button", name="Rapport aanmaken").click()
            expect(page.locator("[data-available]")).to_be_visible()
            stamp = page.locator("[data-stamp]").inner_text()
            assert stamp
            page.route("**/planning/report/file/download/", lambda route: route.abort(), times=1)
            page.locator("[data-download]").click()
            expect(page.locator("[data-error]")).to_contain_text("Het downloaden is mislukt")
            with page.expect_download() as download:
                page.get_by_role("button", name="Opnieuw proberen").click()
            assert download.value.path().read_bytes() == originals[0]
            assert len(originals) == 1
            expect(page.locator("[data-stamp]")).to_have_text(stamp)
            expect(page.locator("[data-error]")).to_be_hidden()
