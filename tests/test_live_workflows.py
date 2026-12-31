"""Exercise private pages with real navigation, server responses and independent sessions."""
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from datetime import timedelta
from unittest.mock import patch

import pytest
from django.conf import settings
from django.db import connections
from django.test import Client
from django.utils import timezone
from playwright.sync_api import expect, sync_playwright

from accounts.roles import grant, revoke
from reporting import temporary
from reporting.pdf import render_pdf
from test_planning_checks import DAY, occurrence
from test_epic6 import add_task, assign

# US-107, US-108, US-110, US-111, US-401–US-403, US-503, US-601–US-604 — Restore seeded roles
# and definitions between isolated browser sessions.
pytestmark = pytest.mark.django_db(transaction=True, serialized_rollback=True)


# US-107, US-108, US-110, US-111, US-401–US-403, US-503, US-601–US-604 — Share the test
# client's session only. Full Chromium supplies the browser PDF viewer.
@contextmanager
def visit(live_server, client, user):
    client.force_login(user)
    cookie = settings.SESSION_COOKIE_NAME
    with sync_playwright() as driver, driver.chromium.launch(channel="chromium") as browser:
        page = browser.new_context(base_url=live_server.url).new_page()
        page.set_default_timeout(5000)
        page.context.add_cookies([{"name": cookie, "value": client.cookies[cookie].value,
                                   "url": live_server.url}])
        yield page


# US-111, US-401–US-403, US-601, US-602 — Perform an external change outside the browser event loop.
def elsewhere(operation, *args, **kwargs):
    with ThreadPoolExecutor(max_workers=1) as pool:
        try:
            return pool.submit(operation, *args, **kwargs).result()
        finally:
            pool.submit(connections.close_all).result()


# US-107 AC-04, AC-05, US-108 AC-01, US-110 AC-03, US-604 AC-04, AC-16 — Follow real links and check
# restored focus, target and signed-in identity.
def test_directory_and_assisted_shortcuts(live_server, client, admin, person):
    grant(person, "Volunteer")
    grant(admin, "Coordinator")
    target = person.volunteer.pk
    current = timezone.localdate().strftime("%Y-%m")
    occurrence("Market", 10, 1, 1, person.volunteer, timezone.localdate())
    with visit(live_server, client, admin) as page:
        page.goto("/volunteers/")
        page.locator("#q").fill("absent")
        page.locator("#q").press("Enter")
        expect(page.locator("main li")).to_have_text("Geen gebruikers gevonden")
        page.get_by_text("Filter wissen").click()
        expect(page.locator("#q")).to_have_value("")
        expect(page.locator("main li")).to_contain_text("Jos")
        page.locator("#q").fill("Jo")
        page.locator("#q").press("Enter")
        link = page.get_by_role("link", name="Vrijwilliger", exact=True)
        link.click()
        page.get_by_text("Alle gebruikers").click()
        expect(link).to_be_focused()
        expect(page.locator("#q")).to_have_value("Jo")
        link.click()
        page.get_by_text("Vrijwilliger helpen").click()
        expect(page.locator("[data-assist]")).to_contain_text("Je werkt voor Jos.")
        for section in ("assignments", "planning"):
            page.goto(f"/assist/{target}/tasks/")
            page.locator(f'.profile-footer [href*="/{section}/"]').click()
            expect(page.locator("#id_month")).to_have_value(current)
            expect(page.locator("[data-manage]")).to_have_count(0)
            if section == "planning":
                expect(page.locator("summary.highlighted")).to_contain_text("Jos ingepland")
            else:
                expect(page.locator("h1")).to_have_text("Planning van Jos")
            expect(page.locator(".account summary")).to_have_text("Anna")
            expect(page.locator("[data-assist]")).to_contain_text("Jos")
        page.locator(".account summary").click()
        page.get_by_text("Mijn account").click()
        expect(page.locator("main dd")).to_have_text(["Anna", admin.email, "Coördinator, Beheerder"])
        expect(page.locator("main input, main button, main form")).to_have_count(0)


# US-111 AC-06, AC-08 — Keep two independent sessions open during a grant, partial revocation and
# final removal.
def test_permission_poll(live_server, client, person, admin):
    grant(person, "Volunteer")
    other = Client()
    other.force_login(person)
    cookie = settings.SESSION_COOKIE_NAME
    with visit(live_server, client, person) as page:
        second = page.context.browser.new_page(base_url=live_server.url)
        second.context.add_cookies([{"name": cookie, "value": other.cookies[cookie].value,
                                    "url": live_server.url}])
        page.goto("/profile/")
        second.goto("/account/")
        elsewhere(grant, person, "Administrator")
        for tab in (page, second):
            expect(tab.locator("#tabs")).to_contain_text("Beheer")
            tab.goto("/users/")
        elsewhere(revoke, person, "Administrator")
        for tab in (page, second):
            expect(tab).to_have_url(live_server.url + "/overview/")
            expect(tab.locator("#tabs")).not_to_contain_text("Beheer")
            expect(tab.locator("#tabs")).to_contain_text("Mijn gegevens")
        elsewhere(revoke, person, "Volunteer")
        for tab in (page, second):
            expect(tab.locator("h1")).to_have_text("Inloggen")
            expect(tab.locator("body")).not_to_contain_text("Jos")
    for session in (client, other):
        assert session.get("/account/").url == "/"
        page = session.post("/", {"email": person.email, "password": "test-access-42!"})
        assert b"Je hebt nog geen profiel. Neem contact op met de beheerder." in page.content


# US-401 AC-02, AC-03, AC-09, US-402 AC-01, US-403 AC-05, AC-06, AC-10 — Toggle saved dates across
# months and retry a lost response against the same target.
@pytest.mark.parametrize("assisted", [False, True])
def test_calendar_round_trip(live_server, client, admin, person, assisted, task):
    grant(person, "Volunteer")
    grant(admin, "Coordinator")
    target = person.volunteer
    today = timezone.localdate()
    following = (today.replace(day=1) + timedelta(days=32)).replace(day=1)
    target.availability.dates.create(date=today)
    target.tasks.add(task.definition)
    target.availability.limits.create(month=today.replace(day=1), days=4)
    url = f"/assist/{target.pk}/availability/" if assisted else "/profile/"
    with visit(live_server, client, admin if assisted else person) as page:
        page.goto(url)
        selected = page.locator('#calendar [aria-current="date"]')
        expect(selected).to_have_attribute("aria-pressed", "true")
        selected.click()
        expect(selected).to_have_attribute("aria-pressed", "false")
        selected.click()
        expect(selected).to_have_attribute("aria-pressed", "true")
        page.locator("#calendar [aria-label='Vorige maand']").click()
        expect(page.locator("#calendar .days button:enabled")).to_have_count(0)
        for _ in range(2):
            page.locator("#calendar [aria-label='Volgende maand']").click()
        first = page.locator("#calendar .days button").first
        first.click()
        if assisted:
            # US-403 — Let Django commit, then drop the response so retry must be idempotent.
            def lose_receipt(route):
                assert route.fetch().ok
                route.abort()

            page.route("**" + url, lose_receipt, times=1)
        page.locator("[data-save]").click()
        if assisted:
            expect(page.locator("[data-retry]")).to_be_visible()
            expect(page.locator("[data-assist]")).to_contain_text("Jos")
            page.locator("[data-retry]").click()
        expect(page).to_have_url(live_server.url + url + "?month=" + following.strftime("%Y-%m"))
        page.reload()
        expect(first).to_have_attribute("aria-pressed", "true")
        page.locator("#calendar [aria-label='Vorige maand']").click()
        expect(selected).to_have_attribute("aria-pressed", "true")
        expect(page.locator("[data-save]")).to_be_disabled()
        if assisted:
            elsewhere(revoke, person, "Volunteer")
            expect(page.locator("h1")).to_have_text("Geen toegang")
            expect(page.locator("[data-assist], #calendar")).to_have_count(0)
            expect(page.locator("body")).not_to_contain_text("Jos")
        else:
            selected.click()
            page.locator("[data-save]").click()
            expect(page).to_have_url(live_server.url + url + "?month=" + today.strftime("%Y-%m"))
            page.reload()
            expect(selected).to_have_attribute("aria-pressed", "false")
            page.locator("#calendar [aria-label='Volgende maand']").click()
            expect(first).to_have_attribute("aria-pressed", "true")
    expected = [today, following] if assisted else [following]
    assert sorted(target.availability.dates.values_list("date", flat=True)) == expected
    assert target.tasks.get() == task.definition and target.availability.limits.get().days == 4


# US-503 AC-07, AC-09, US-603 AC-09 — Compare all task rows with their activity and total badges in
# both roles.
@pytest.mark.parametrize("role", ["Coordinator", "Volunteer"])
def test_expanded_colours(live_server, client, admin, person, role):
    grant(person, role)
    grant(admin, "Volunteer")
    for name, needed, staffed in (("Complete", 1, True), ("Partial", 2, True), ("Empty", 2, False)):
        occurrence(name, 10, 2, needed, admin.volunteer if staffed else None)
    mixed = occurrence("Mixed", 14, 2, 2, admin.volunteer)
    add_task(mixed, "Groenten")
    with visit(live_server, client, person) as page:
        page.goto(("/planning/" if role == "Coordinator" else "/personal/planning/") + "?month=2027-01")
        page.locator("[data-unfold-all]").click()
        for name, ratio, missing, colour in (
            ("Complete", "1/1", 0, "rgb(215, 243, 229)"),
            ("Partial", "1/2", 1, "rgb(255, 235, 197)"),
            ("Empty", "0/2", 2, "rgb(255, 226, 223)"),
        ):
            row = page.locator(".occurrence").filter(has_text=name)
            expect(row.locator(".ratio")).to_contain_text(ratio)
            expect(row.locator("summary .staffing")).to_have_text(f"{missing} open")
            expect(row.locator("tbody .staffing")).to_have_text(ratio)
            for badge in row.locator(".staffing").all():
                expect(badge).to_have_css("background-color", colour)
            if role == "Coordinator" and not missing:
                expect(row.locator(".task-warnings")).to_contain_text("waarschuwing")
                expect(row.locator("summary .has-warnings")).to_be_visible()
        mixed_row = page.locator(".occurrence").filter(has_text="Mixed")
        expect(mixed_row.locator("summary .staffing")).to_have_text("3 open")
        expect(mixed_row.locator(".ratio")).to_contain_text("1/4")
        expect(mixed_row.locator("tbody .staffing")).to_have_text(["1/2", "0/2"])
        expect(mixed_row.locator("tbody")).to_contain_text("Anna")
        expect(page.locator(".overview-total .ratio")).to_contain_text("3/9")
        expect(page.locator(".overview-total .staffing")).to_have_text("6 open")


# US-603 AC-06, AC-07, AC-08, AC-12, AC-13, AC-14, US-604 AC-07, AC-14 — Exercise real scroll
# positioning, month selection and filter lifetime.
def test_navigation_and_scroll(live_server, client, person):
    grant(person, "Volunteer")
    for number in range(1, 26):
        item = occurrence("Regular", 9, 1, 2, person.volunteer, DAY.replace(day=number))
    occurrence("Other", 11, 1, 1, None, DAY)
    localdate = timezone.localdate

    # US-603, US-604 — Fix today mid-month while converting stored instants normally.
    def today(value=None, *args, **kwargs):
        return DAY if value is None else localdate(value, *args, **kwargs)

    with patch.object(timezone, "localdate", today), visit(live_server, client, person) as page:
        page.set_viewport_size({"width": 1200, "height": 550})
        page.goto("/planning/")
        month = page.locator("#id_month")
        kind = page.locator("select[name=kind]")
        vacancies = page.locator("input[type=checkbox][name=open]")

        # US-603, US-604 — The first visible target must be today's row, with earlier rows reachable.
        def position():
            expect(month).to_have_value("2027-01")
            marker = page.locator("[data-position]")
            expect(marker).to_contain_text("15/01/2027")
            expect(marker).to_be_in_viewport()
            assert page.evaluate("window.scrollY") > 0
            first = page.locator(".schedule details summary").first
            first.scroll_into_view_if_needed()
            expect(first).to_contain_text("01/01/2027")

        for title in ("Mijn planning", "Volledige planning"):
            page.locator(".planning-tabs").get_by_text(title, exact=True).click()
            position()
            if title == "Mijn planning":
                expect(page.locator(".filters")).to_have_count(0)
            else:
                expect(kind).to_have_value("")
                expect(vacancies).not_to_be_checked()
                kind.select_option(str(item.definition_id))
                vacancies.check()
                position()
                assert page.locator(".occurrence .day").all_inner_texts() == [
                    f"{d:02d}/01/2027" for d in range(1, 26)]
            page.locator("[aria-label='Vorige maand']").click()
            expect(month).to_have_value("2026-12")
            page.locator("[aria-label='Volgende maand']").click()
            position()
            month.fill("2027-02")
            month.press("Tab")
            expect(page.locator(".schedule")).to_contain_text("deze maand")
            page.get_by_text("Vandaag", exact=True).click()
            position()
        page.locator(".planning-tabs").get_by_text("Mijn planning").click()
        page.locator("[aria-label='Volgende maand']").click()
        expect(month).to_have_value("2027-02")
        page.locator(".planning-tabs").get_by_text("Volledige planning", exact=True).click()
        expect(kind).to_have_value(str(item.definition_id))
        expect(vacancies).to_be_checked()
        page.get_by_text("Vandaag", exact=True).click()
        position()
        expect(kind).to_have_value(str(item.definition_id))
        expect(vacancies).to_be_checked()
        for logout in (False, True):
            kind.select_option(str(item.definition_id))
            vacancies.check()
            if logout:
                page.locator(".account summary").click()
                page.get_by_text("Uitloggen").click()
                page.locator("[name=email]").fill(person.email)
                page.locator("[name=password]").fill("test-access-42!")
                page.get_by_role("button", name="Inloggen").click()
            else:
                page.locator('#tabs [href="/overview/"]').click()
            page.locator("#tabs [data-planning]").click()
            page.locator(".planning-tabs").get_by_text("Volledige planning").click()
            expect(kind).to_have_value("")
            expect(vacancies).not_to_be_checked()


# US-604 AC-08, AC-10, AC-17, AC-18 — Distinguish same-name occurrences and multiple tasks when
# toggling team details.
def test_independent_teams(live_server, client, person):
    grant(person, "Volunteer")
    first = occurrence("Market", 9, 2, 1, person.volunteer)
    assign(person, add_task(first, "Groenten"))
    second = occurrence("Market", 14, 2, 1, person.volunteer)
    with visit(live_server, client, person) as page:
        page.goto("/personal/assignments/?month=2027-01")
        for item, interval, tasks in ((first, "09:00–11:00", ["Groenten", "Kassa"]),
                                      (second, "14:00–16:00", ["Kassa"])):
            summary = page.locator(f'[aria-controls="team-{item.pk}"]')
            rows = summary.locator(".personal-row")
            expect(rows).to_have_count(len(tasks))
            for name in tasks:
                row = rows.filter(has_text=name)
                for value in ("15/01/2027", interval, "Market", name):
                    expect(row).to_contain_text(value)
            summary.click()
            expect(page.locator(f"#team-{item.pk}")).to_be_visible()
        expect(page.locator(f"#team-{first.pk} mark")).to_have_text(["Jos (ik)"] * 2)
        expect(page.locator(".personal-month h2")).to_contain_text("1 dag ingepland")
        page.locator(f'[aria-controls="team-{first.pk}"]').click()
        expect(page.locator(f"#team-{first.pk}")).to_be_hidden()
        expect(page.locator(f"#team-{second.pk}")).to_be_visible()
        expect(page.locator(".personal-group summary .personal-row")).to_have_count(3)
        page.locator(".planning-tabs").get_by_text("Volledige planning").click()
        for item, count in ((first, 2), (second, 1)):
            summary = page.locator(f"#activity-{item.pk}")
            expect(summary).to_contain_text("Je bent ingepland")
            expect(summary).to_have_css("background-color", "rgb(253, 212, 162)")
            summary.click()
            marks = summary.locator("..").locator("mark")
            expect(marks).to_have_text(["Jos (ik)"] * count)
            for mark in marks.all():
                expect(mark).to_have_css("background-color", "rgb(253, 212, 162)")


# US-601 AC-06, AC-12, US-602 AC-12, AC-14, AC-16, AC-17 — Adjust both calendar endpoints and
# exercise the generated file through its live tab.
@pytest.mark.parametrize("event", ["refresh", "expired", "missing"])
def test_report_lifetime(live_server, client, person, event):
    from django.contrib.sessions.models import Session
    from io import BytesIO
    from pypdf import PdfReader

    grant(person, "Coordinator")
    item = occurrence("Market", 10, 2, 1)
    occurrence("Included", 14, 2, 1, day=DAY + timedelta(days=1))
    with patch("reporting.views.render_pdf", wraps=render_pdf) as renderer, visit(live_server, client, person) as page:
        page.goto(f"/planning/?scope=activity&occurrence={item.pk}")
        page.locator("#report").click()
        for field, number in (("start", 14), ("end", 16)):
            endpoint = page.locator(f"[data-report] [name={field}]")
            expect(endpoint).to_have_value("2027-01-15")
            endpoint.focus()
            page.locator("#calendar .days button").nth(number - 1).click()
            expect(endpoint).to_have_value(f"2027-01-{number}")
        page.locator(".show-review").click()
        page.locator("[data-generate] button").click()
        expect(page.locator("[data-available]")).to_be_visible()
        stamp = page.locator("[data-stamp]").inner_text()
        assert "14/01/2027 – 16/01/2027" in stamp
        if event == "missing":
            temporary.discard(lambda report: report.owner == person.pk)
            page.locator("[data-download]").click()
            missing = page.locator("[data-missing]")
            expect(missing).to_contain_text("Het rapport is niet meer beschikbaar.")
            expect(missing.locator("a")).to_have_text(["Nieuw rapport aanmaken", "Terug naar planning"])
            missing.locator("a").first.click()
            for field, day in (("start", 14), ("end", 16)):
                endpoint = page.locator(f"[data-report] [name={field}]")
                expect(endpoint).to_have_value(f"2027-01-{day}")
                expect(endpoint).to_be_editable()
            expect(page.locator(".check-results")).to_contain_text("Controleresultaten")
            endpoint.fill("2027-01-17")
            expect(page.locator("[data-generate]")).to_be_hidden()
            page.locator(".show-review").click()
            expect(page.locator("[data-generate]")).to_be_visible()
        else:
            page.locator("[data-preview]").click()
            expect(page.locator("#preview iframe")).to_be_visible()
            if event == "expired":
                sessions = Session.objects.filter(session_key=client.cookies[settings.SESSION_COOKIE_NAME].value)
                elsewhere(sessions.update, expire_date=timezone.now() - timedelta(seconds=1))
                expect(page.locator("h1")).to_have_text("Inloggen")
                expect(page.locator("#preview iframe, [data-available]")).to_have_count(0)
            else:
                page.locator("[data-preview]").click()
                expect(page.locator("#preview iframe")).to_have_count(0)
                copies = []
                for refresh in (False, True):
                    if refresh:
                        elsewhere(item.delete)
                        page.reload()
                    expect(page.locator("[data-stamp]")).to_have_text(stamp)
                    with page.expect_download() as downloaded:
                        page.locator("[data-download]").click()
                    copies.append(downloaded.value.path().read_bytes())
                assert copies[0] == copies[1]
                text = PdfReader(BytesIO(copies[0])).pages[0].extract_text()
                for value in ("14/01/2027", "16/01/2027", "Market", "Included"):
                    assert value in text
        assert renderer.call_count == 1


# US-602 AC-13 — Leave before downloading, then reopen the URL in the same authenticated browser.
@pytest.mark.parametrize("destination", ["planning", "overview", "close"])
def test_report_departure(live_server, client, person, destination):
    grant(person, "Coordinator")
    occurrence("Market", 9, 1, 1)
    with visit(live_server, client, person) as page:
        page.goto("/planning/report/?start=2027-01-15&end=2027-01-15&check=1")
        with page.expect_response("**/report/file/status/") as response:
            page.locator("[data-generate] button").click()
        expect(page.locator("[data-available]")).to_be_visible()
        token = response.value.json()["token"]
        ready = page.url
        prompts = []

        # US-602 — Record unexpected confirmation requests without blocking teardown.
        def record(dialog):
            prompts.append(dialog.message)
            dialog.accept()

        page.on("dialog", record)
        if destination == "close":
            replacement = page.context.new_page()
            page.close(run_before_unload=True)
            page = replacement
        elif destination == "overview":
            page.locator('#tabs [href="/overview/"]').click()
            expect(page.locator("h1")).to_contain_text("Welkom")
        else:
            page.get_by_text("Terug naar planning", exact=False).first.click()
            expect(page.locator("#id_month")).to_be_visible()
        page.goto(ready)
        expect(page.locator("[data-missing]")).to_be_visible()
        assert not prompts
    assert client.post("/planning/report/file/download/", {"token": token}).status_code == 410
