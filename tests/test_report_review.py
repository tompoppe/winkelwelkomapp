"""US-601–US-603 — Report review, downloadable snapshots and current planning."""
from datetime import datetime, timedelta
from unittest.mock import patch
from urllib.parse import parse_qs
from zoneinfo import ZoneInfo

import pytest
from django.db import DatabaseError

from accounts.roles import grant, revoke
from activities.models import Activity
from planning.checks import LABELS
from planning.models import Assignment

pytestmark = pytest.mark.django_db
REPORT = "/planning/report/"
DAY = {"start": "2027-01-31", "end": "2027-01-31", "check": "1"}
BRUSSELS = ZoneInfo("Europe/Brussels")


# US-103, US-105, US-111, US-302, US-306–US-308, US-502, US-504, US-505, US-601–US-603 — Start
# report requests with explicit coordinator access so revocation can be exercised mid-flow.
@pytest.fixture
def coordinator(person, client):
    grant(person, "Coordinator")
    client.force_login(person)
    return person


# US-103, US-105, US-111, US-302, US-306–US-308, US-502, US-504, US-505, US-601–US-603 — An activity
# crossing into February still belongs in a January report by its Belgian start date.
@pytest.fixture
def overnight(task):
    activity = task.activity
    activity.start = datetime(2027, 1, 31, 22, tzinfo=BRUSSELS)
    activity.end = activity.start + timedelta(hours=4)
    activity.save()
    return activity


# US-302, US-306, US-308, US-502, US-504, US-505, US-601–US-603 — Copy a separately staffed
# occurrence.
def occurrence(source, start, hours=2):
    item = Activity.objects.create(
        definition=source.definition, name=source.name, start=start,
        end=start + timedelta(hours=hours))
    task = source.tasks.get()
    return item.tasks.create(definition=task.definition, name=task.name, number_of_volunteers=2)


# US-105 AC-01, US-111 AC-06, US-601 AC-05, US-603 AC-03, AC-11 — Recheck coordinator access when
# opening or continuing a report.
def test_coordinator_only_access_and_revocation(client, admin, person):
    client.force_login(admin)
    assert client.get(REPORT, DAY).status_code == 403
    grant(person, "Volunteer")
    client.force_login(person)
    assert b"Planningsrapport" not in client.get("/personal/planning/").content
    assert client.get(REPORT, DAY).status_code == 403
    grant(person, "Coordinator")
    assert b"Planningsrapport" in client.get("/personal/planning/").content
    assert b"Planningsrapport" not in client.get("/personal/assignments/").content
    assert client.get(REPORT, DAY).status_code == 200
    revoke(person, "Coordinator")
    assert client.get(REPORT, DAY).status_code == 403


# US-601 AC-06, AC-08, AC-12, AC-13. Supports US-307 AC-03 — Initialise dates from planning and
# preserve the return path.
@pytest.mark.parametrize("scope, first, last", [
    ("month", "2028-02-01", "2028-02-29"),
    ("range", "2026-12-31", "2027-01-01"),
    ("activity", "2027-01-31", "2027-01-31"),
])
def test_preselection_and_origin(client, coordinator, overnight, scope, first, last):
    page = client.get("/planning/", {"month": "2028-02", "scope": scope, "start": first,
                                      "end": last, "occurrence": overnight.pk, "kind": "999", "open": 1})
    link = page.context["report_query"]
    assert parse_qs(link) == {"review": [page.context["review_url"]], "start": [first], "end": [last]}
    with patch("reporting.views.check_activities") as check:
        initial = client.get(REPORT + "?" + link)
        check.assert_not_called()
    assert initial.context["form"].initial == {"start": first, "end": last}
    assert initial.context["back"] == page.context["review_url"] + "#return"
    assert b"Rapport aanmaken" not in initial.content


# US-601 AC-09 — Reject invalid endpoints before querying the schedule.
@pytest.mark.parametrize("start,end,field,message", [
    ("", "2027-01-01", "start", "Selecteer een begindatum."),
    ("2027-01-01", "", "end", "Selecteer een einddatum."),
    ("2027-01-02", "2027-01-01", "end", "De einddatum mag niet vóór de begindatum liggen."),
])
def test_field_errors_before_check(client, coordinator, start, end, field, message):
    with patch("reporting.views.check_activities") as check:
        page = client.get(REPORT, {"start": start, "end": end, "check": 1})
        check.assert_not_called()
    assert page.context["form"].errors[field] == [message]
    assert f'aria-describedby="id_{field}_error"' in page.content.decode()
    assert b'aria-invalid="true"' in page.content


# US-601 AC-01, AC-07, AC-08, AC-10 — Include unstaffed work and both local start-date boundaries.
def test_inclusive_belgian_starts_and_unstaffed_activities(client, coordinator, overnight):
    first = occurrence(overnight, datetime(2026, 12, 31, 0, 5, tzinfo=BRUSSELS))
    occurrence(overnight, first.activity.start - timedelta(minutes=10))
    occurrence(overnight, datetime(2027, 2, 1, 0, 5, tzinfo=BRUSSELS))
    page = client.get(REPORT, dict(DAY, start="2026-12-31", kind=999, warnings=1))
    check = page.context["check"]
    assert check.activity_ids == {overnight.pk, first.activity_id}
    assert check.vacancies == 2 + overnight.tasks.get().number_of_volunteers
    assert check.total == 0
    assert all(label in page.content.decode() for label in LABELS.values())
    assert b"Totaal unieke waarschuwingen" in page.content
    empty = client.get(REPORT, dict(DAY, start="2027-01-01", end="2027-01-30"))
    assert b"Er zijn geen activiteiten gepland voor de geselecteerde periode. Kies een andere periode." in empty.content


# US-504 AC-11, US-505 AC-08, US-601 AC-03 — Retain external warning context while counting shared
# issues only once.
def test_fresh_check_shared_warning_and_external_context(client, coordinator, overnight, admin):
    grant(admin, "Volunteer")
    volunteer = admin.volunteer
    first = overnight.tasks.get()
    volunteer.tasks.add(first.definition)
    Assignment.objects.create(volunteer=volunteer, task=first)
    second = occurrence(overnight, overnight.start + timedelta(minutes=15))
    outside = occurrence(overnight, overnight.start + timedelta(hours=3))
    before = client.get(REPORT, DAY).context["check"]
    Assignment.objects.create(volunteer=volunteer, task=outside)
    page = client.get(REPORT, dict(DAY, focus_activity=second.activity_id))
    assert page.context["check"].total == before.total + 1
    assert page.context["check"].activity_ids == {overnight.pk, second.activity_id}
    assert page.context["check"].vacancies == before.vacancies
    assert b"Buiten de geselecteerde periode" in page.content
    assert b"Anna" in page.content and admin.email.encode() not in page.content
    detail = client.get(REPORT, dict(DAY, warning_task=outside.pk, who=volunteer.pk))
    assert b"Waarschuwingen bij toewijzing" in detail.content
    assert detail.context["origin"].startswith(REPORT)
    assert b"Vervangen" not in detail.content


# Supports US-601 AC-17 — A failed check must preserve the selected dates for another attempt.
def test_failed_check_retains_period_and_retry(client, coordinator, overnight):
    with patch("reporting.views.check_activities", side_effect=DatabaseError):
        page = client.get(REPORT, DAY)
    assert page.status_code == 503
    assert b"Opnieuw proberen" in page.content and b"2027-01-31" in page.content
    assert b"Totaal unieke waarschuwingen" not in page.content
    assert client.get(REPORT, DAY).context["check"].activity_ids == {overnight.pk}


# US-103, US-105, US-111, US-302, US-306, US-308, US-502, US-504, US-505, US-601–US-603 — Submit the
# baseline returned by the previous review so intervening edits are observable.
def final_check(client, page, **changes):
    data = {"start": DAY["start"], "end": DAY["end"], "baseline": page.context["baseline"]}
    return client.post(REPORT, {**data, **changes})


# US-103, US-105, US-111, US-302, US-306, US-308, US-502, US-504, US-505, US-601–US-603 — Include an
# eligible occupant in the PDF.
def staff(user, task):
    grant(user, "Volunteer")
    user.volunteer.tasks.add(task.definition)
    return Assignment.objects.create(volunteer=user.volunteer, task=task)


# US-504 AC-07, AC-11, US-505 AC-11, US-601 AC-03, AC-04, AC-10, AC-13, AC-14, AC-16, AC-17, AC-18,
# US-602 AC-08 — Detect substitutions despite equal totals and compare the next attempt against the
# updated review.
def test_equal_count_replacement_and_repeated_checks(client, coordinator, overnight, admin):
    task = overnight.tasks.get()
    link = staff(admin, task)
    first = client.get(REPORT, DAY)
    link.delete()
    staff(coordinator, task)
    refreshed = final_check(client, first)
    assert refreshed.context["previous_time"] == first.context["check"].completed
    assert all(not delta for _, _, _, delta in refreshed.context["comparison"])
    assert "checked_schedule" not in refreshed.context
    html = refreshed.content.decode()
    assert "Vrijwilliger vervangen" in html and "Anna" in html and "Jos" in html
    assert "De planning is gewijzigd sinds de laatste controle." in html
    task.number_of_volunteers += 1
    task.save()
    again = final_check(client, refreshed)
    assert again.context["previous_time"] == refreshed.context["check"].completed
    assert b"(+1)" in again.content and b"Anna" not in again.content
    assert "checked_schedule" not in again.context
    accepted = final_check(client, again)
    snapshot = accepted.context["checked_schedule"]
    assert snapshot["completed"] == accepted.context["check"].completed.isoformat()
    assert snapshot["period"] == ["2027-01-31", "2027-01-31"]
    assert "warnings" not in snapshot
    task.assignments.all().delete()
    overnight.delete()
    copied = next(iter(snapshot["schedule"].values()))["tasks"][str(task.pk)]
    assert list(copied["people"].values()) == ["Jos"]
    assert copied["open"] == 1
    empty = final_check(client, accepted)
    assert empty.context["empty"] and "baseline" not in empty.context


# US-504 AC-08, AC-11, US-505 AC-03, US-601 AC-02, AC-13, AC-15 — Distinguish external edits
# affecting a reviewed warning from unrelated schedule changes.
def test_relevant_external_changes_and_irrelevant_edits(client, coordinator, overnight, admin):
    task = overnight.tasks.get()
    staff(admin, task)
    first = client.get(REPORT, DAY)
    outside = occurrence(overnight, overnight.start + timedelta(hours=3))
    admin.volunteer.availability.dates.create(date="2027-02-14")
    assert final_check(client, first).context["checked_schedule"]
    Assignment.objects.create(volunteer=admin.volunteer, task=outside)
    changed = final_check(client, first)
    assert b"Nieuwe waarschuwing" in changed.content
    assert b"Overlappende activiteiten" in changed.content
    assert changed.context["check"].vacancies == first.context["check"].vacancies
    assert "checked_schedule" not in changed.context
    outside.activity.start += timedelta(minutes=15)
    outside.activity.save()
    shifted = final_check(client, changed)
    assert shifted.context["changes"]
    assert shifted.context["check"].total == changed.context["check"].total
    assert b"01:15" in shifted.content
    admin.volunteer.availability.dates.create(date="2027-01-31")
    resolved = final_check(client, shifted)
    assert b"Waarschuwing vervallen" in resolved.content and b"(-1)" in resolved.content


# US-103 AC-05, US-601 AC-13 — Q-022 masks the prior name when showing changes after anonymisation.
def test_anonymised_identity_is_masked_in_former_review(client, coordinator, overnight, admin):
    from accounts.management_views import anonymise

    staff(admin, overnight.tasks.get())
    first = client.get(REPORT, DAY)
    anonymise(admin)
    page = final_check(client, first)
    assert "checked_schedule" not in page.context
    assert b"Anna" not in page.content
    assert admin.name.encode() in page.content
    assert "Anna" not in str(page.context["changes"])
    assert final_check(client, page).context["checked_schedule"]


# US-601 AC-13, AC-17 — Retry a failed final read against the last successful baseline.
def test_final_failure_retries_against_last_success(client, coordinator, overnight):
    first = client.get(REPORT, DAY)
    with patch("reporting.views.check_activities", side_effect=DatabaseError):
        failed = final_check(client, first)
    assert failed.status_code == 503
    assert failed.context["previous_time"] == first.context["check"].completed
    assert b"Opnieuw proberen" in failed.content and "checked_schedule" not in failed.context
    overnight.name = "Aangepast"
    overnight.save()
    page = final_check(client, failed)
    assert b"Activiteit gewijzigd" in page.content and b"Aangepast" in page.content
    assert page.context["previous_time"] == first.context["check"].completed


# US-601 AC-05, AC-06 — Require a fresh check when the period, session or signed review no longer
# matches.
def test_period_session_and_invalid_baselines_require_fresh_review(client, coordinator, overnight):
    first = client.get(REPORT, DAY)
    for page in [final_check(client, first, start="2027-01-01"),
                 final_check(client, first, baseline="invalid")]:
        assert page.context["fresh_review"]
        assert "checked_schedule" not in page.context and "changes" not in page.context
    client.logout()
    client.force_login(coordinator)
    assert final_check(client, first).context["fresh_review"]
    grant(coordinator, "Volunteer")
    revoke(coordinator, "Coordinator")
    assert final_check(client, first).status_code == 403


# US-103, US-105, US-111, US-302, US-304, US-306, US-308, US-502, US-504, US-601–US-604 — Request a
# file action.
def file_request(client, action, token):
    return client.post(f"/planning/report/file/{action}/", {"token": token})


# US-302 AC-03, US-308 AC-05, US-504 AC-11, US-601 AC-01, AC-03, AC-04, AC-08, AC-18, US-602 AC-01,
# AC-02, AC-04, AC-06, AC-07, AC-08, AC-09, AC-10, AC-12 — Verify printable PDF content and byte
# identity across preview and download.
def test_download_exact_snapshot_and_printable_content(client, coordinator, overnight, admin):
    from io import BytesIO
    from pypdf import PdfReader

    staff(admin, overnight.tasks.get())
    extra = occurrence(overnight, overnight.start - timedelta(hours=5))
    extra.name = "Groenten & fruit"
    extra.save()
    ready = final_check(client, client.get(REPORT, DAY))
    token = ready.context["file"].access
    first = file_request(client, "download", token)
    assert first["Content-Disposition"] == 'attachment; filename="Planning_2027-01-31_2027-01-31.pdf"'
    assert first["Content-Type"] == "application/pdf" and "no-store" in first["Cache-Control"]
    preview = file_request(client, "preview", token)
    assert preview["Content-Disposition"].startswith("inline")
    assert preview.content == first.content
    pdf = PdfReader(BytesIO(first.content))
    assert len(pdf.pages) == 1
    assert tuple(map(round, pdf.pages[0].mediabox[2:])) == (595, 842)
    text = " ".join(pdf.pages[0].extract_text().split())
    assert text.count("Zondag 31 januari 2027") == 1
    assert text.index("Groenten & fruit") < text.index("22:00")
    for value in ("Winkel Welkom — Planning", "31/01/2027", "Aangemaakt op", "Pagina 1",
                  "Kassa Anna 0", "Groenten & fruit — 2", "01/02/2027 02:00", "momentopname"):
        assert value in text
    for private in (admin.email, "waarschuwing", "Maandmaximum", "beschikbaar", "volunteer_id"):
        assert private not in text
    overnight.delete()
    with patch("reporting.views.render_pdf") as renderer:
        assert file_request(client, "download", token).content == first.content
        renderer.assert_not_called()
    new = final_check(client, client.get(REPORT, DAY))
    assert new.context["file"].data != first.content
    assert b"Nieuw rapport aanmaken" in client.get(new.context["ready_url"]).content


# US-601 AC-11, US-602 AC-11, AC-12, AC-13, AC-16 — Q-023 rotates reload credentials and limits file
# release to the originating tab.
def test_reload_rotates_credentials_and_leave_only_ends_one_tab(client, coordinator, overnight):
    review = client.get(REPORT, DAY)
    first, second = [final_check(client, review).context["file"] for _ in range(2)]
    access, resume = first.access, first.resume
    assert file_request(client, "suspend", access).status_code == 204
    assert file_request(client, "download", access).status_code == 410
    with patch("reporting.views.render_pdf") as renderer:
        restored = file_request(client, "resume", resume).json()
        assert file_request(client, "resume", resume).status_code == 410
        assert file_request(client, "download", restored["token"]).content == first.data
        renderer.assert_not_called()
    file_request(client, "leave", restored["token"])
    assert file_request(client, "resume", restored["resume"]).status_code == 410
    assert file_request(client, "preview", restored["token"]).status_code == 410
    assert file_request(client, "download", second.access).content == second.data


# US-103 AC-05, US-105 AC-01, US-111 AC-07, US-602 AC-05, AC-14, AC-16, AC-17 — Invalidate access
# when the owner loses authority or a printed identity is anonymised.
def test_access_ends_on_role_loss_logout_or_anonymisation(client, coordinator, overnight, admin):
    from accounts.management_views import anonymise
    from django.test import Client

    grant(coordinator, "Volunteer")
    staff(admin, overnight.tasks.get())
    ready = final_check(client, client.get(REPORT, DAY))
    file = ready.context["file"]
    other = Client()
    other.force_login(coordinator)
    assert file_request(other, "download", file.access).status_code == 410
    assert file_request(other, "resume", file.resume).status_code == 410
    anonymise(admin)
    assert file_request(client, "preview", file.access).status_code == 410
    review = client.get(ready.context["restart"])
    fresh = final_check(client, review).context["file"]
    assert file_request(client, "preview", fresh.access).status_code == 200
    revoke(coordinator, "Coordinator")
    for action in ("preview", "download", "status", "resume"):
        assert file_request(client, action, fresh.access).status_code == 403
    grant(coordinator, "Coordinator")
    assert file_request(client, "download", fresh.access).status_code == 410
    another = final_check(client, client.get(REPORT, DAY)).context["file"]
    client.logout()
    assert file_request(client, "download", another.access).status_code == 302
    client.force_login(coordinator)
    assert file_request(client, "download", another.access).status_code == 410


# US-601 AC-16. Supports US-602 AC-17 — Require another check after PDF rendering fails so retry
# cannot serve stale data.
def test_render_failure_rechecks_before_retry(client, coordinator, overnight):
    review = client.get(REPORT, DAY)
    with patch("reporting.views.render_pdf", side_effect=OSError):
        failed = final_check(client, review)
    assert failed.status_code == 503 and b"Het aanmaken van het rapport is mislukt" in failed.content
    assert "file" not in failed.context
    overnight.name = "Nieuwe naam"
    overnight.save()
    with patch("reporting.views.render_pdf") as renderer:
        assert final_check(client, failed).context["changes"]
        renderer.assert_not_called()


# US-601 AC-11, US-602 AC-06, AC-07 — Verify pagination keeps an occurrence together when it fits on
# a fresh page.
def test_long_schedule_uses_whole_activity_page_breaks(client, coordinator, overnight):
    from io import BytesIO
    from pypdf import PdfReader

    for index in range(15):
        task = occurrence(overnight, overnight.start - timedelta(hours=index + 1))
        task.activity.name = f"Blok-{index:02}"
        task.activity.save()
        task.name = f"Taak-{index:02}"
        task.save()
    ready = final_check(client, client.get(REPORT, DAY))
    pages = PdfReader(BytesIO(ready.context["file"].data)).pages
    assert len(pages) > 1
    for number, page in enumerate(pages, 1):
        content = page.extract_text()
        assert f"Pagina {number}" in content
        for index in range(15):
            assert (f"Blok-{index:02}" in content) == (f"Taak-{index:02}" in content)


# US-602 AC-11, AC-13. Supports US-601 AC-16 — Q-023 replaces only the file belonging to the
# generating flow.
def test_replacement_is_local_to_originating_flow(client, coordinator, overnight):
    first = client.get(REPORT, DAY)
    second = client.get(REPORT, DAY)
    old = final_check(client, first, flow=first.context["flow"]).context["file"]
    other = final_check(client, second, flow=second.context["flow"]).context["file"]
    replacement = final_check(client, first, flow=first.context["flow"]).context["file"]
    assert file_request(client, "download", old.access).status_code == 410
    assert file_request(client, "resume", old.resume).status_code == 410
    for report in (replacement, other):
        assert file_request(client, "download", report.access).content == report.data


# US-302, US-306, US-308, US-502, US-602, US-603 — Read the actual downloadable snapshot so the
# comparison includes what the recipient sees, even after the underlying schedule has changed.
def published_text(client, token):
    from io import BytesIO
    from pypdf import PdfReader

    response = file_request(client, "download", token)
    assert response.status_code == 200 and response["Content-Type"] == "application/pdf"
    pdf = PdfReader(BytesIO(response.content))
    return " ".join(word for page in pdf.pages for word in page.extract_text().split())


# US-602 AC-03 — Scheduled copies retain their names, source IDs and assignments
# when the catalogue changes before generation.
@pytest.mark.parametrize("change", ["rename", "delete"])
def test_pdf_uses_scheduled_copies(client, coordinator, overnight, admin, change):
    task = overnight.tasks.get()
    staff(admin, task)
    original_ids = overnight.definition_id, task.definition_id
    for source, name in ((overnight.definition, "Nieuwe opening"), (task.definition, "Nieuwe kassa")):
        if change == "delete":
            source.delete()
        else:
            source.name = name
            source.save()
    overnight.refresh_from_db()
    task.refresh_from_db()
    assert (overnight.definition_id, task.definition_id) == original_ids
    ready = final_check(client, client.get(REPORT, DAY))
    text = published_text(client, ready.context["file"].access)
    assert "Winkelopening" in text and "Kassa Anna 0" in text
    assert "Nieuwe opening" not in text and "Nieuwe kassa" not in text


# US-302 AC-03, US-306 AC-01, US-308 AC-05, US-502 AC-05, US-602 AC-02, US-603 AC-02 — Compare three
# edits with the earlier PDF. A separate viewer keeps account-menu names out of the result.
def test_full_planning_after_publication(client, coordinator, overnight, admin):
    from django.test import Client
    from accounts.models import User

    task = overnight.tasks.get()
    # US-306 AC-01, US-603 AC-02 — Start both occurrences at the same staffing default.
    task.definition.number_of_volunteers = 2
    task.definition.save()
    task.number_of_volunteers = 2
    task.save()
    staff(admin, task)
    extra = occurrence(overnight, overnight.start - timedelta(hours=5)).activity
    extra.name = "Vroege opening"
    extra.save()
    replacement = User.objects.create_user("eva@example.org", name="Eva", status=User.Status.APPROVED)
    grant(replacement, "Volunteer")
    replacement.volunteer.tasks.add(task.definition)
    viewer = User.objects.create_user("jan@example.org", name="Jan", status=User.Status.APPROVED)
    grant(viewer, "Volunteer")
    reader = Client()
    reader.force_login(viewer)
    planning = "/personal/planning/?month=2027-01"
    initial = reader.get(planning).content.decode()
    assert "Anna" in initial and "1/2" in initial and extra.name in initial
    token = final_check(client, client.get(REPORT, DAY)).context["file"].access
    original_bytes = file_request(client, "download", token).content
    original = published_text(client, token)
    assert "Kassa Anna 1" in original and extra.name in original

    base = f"/planning/{overnight.pk}/tasks/{task.pk}/"
    assert client.post(base, {"required": 3}).status_code == 302
    task.definition.refresh_from_db()
    assert task.definition.number_of_volunteers == extra.tasks.get().number_of_volunteers == 2
    swap = base + f"{admin.volunteer.pk}/replace/"
    confirmation = client.get(swap).context["confirmation"]
    assert client.post(swap, {
        "confirmation": confirmation, "confirm": "replace", "volunteer": replacement.volunteer.pk,
    }).status_code == 302
    assert client.post(f"/planning/{extra.pk}/delete/", {"confirm": extra.pk}).status_code == 302

    current = reader.get(planning)
    assert current.context["activities"] == [overnight]
    body = current.content.decode()
    assert "Kassa" in body and "Eva" in body and "1/3" in body
    assert "Anna" not in body and extra.name not in body
    assert file_request(client, "download", token).content == original_bytes
