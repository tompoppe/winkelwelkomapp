"""Compare operational planning, validation, personal schedules and downloaded snapshots."""
from datetime import datetime, timedelta, timezone as utc
from io import BytesIO
from unittest.mock import patch

import pytest
from django.db import DatabaseError, connection
from django.test import Client
from django.test.utils import CaptureQueriesContext
from django.utils import timezone
from pypdf import PdfReader

from accounts.models import User
from accounts.roles import grant
from activities.models import Activity
from planning.models import Assignment
from reporting import temporary
from reporting.pdf import render_pdf
from validation.planning import Category as C
from volunteers.models import Volunteer
from test_assignments import choice, path
from test_planning_checks import DAY, MONTH, occurrence, volunteer
from test_report_review import REPORT, file_request

pytestmark = pytest.mark.django_db
PERIOD = {"start": "2027-01-14", "end": "2027-01-16", "check": "1"}


# US-103, US-304, US-308, US-502, US-504, US-601–US-604 — Submit the exact period and
# signed baseline that the Coordinator reviewed, including when a second check is required.
def submit(client, review, period=PERIOD):
    return client.post(REPORT, dict(period, baseline=review.context["baseline"], flow=review.context["flow"]))


# US-103, US-304, US-308, US-502, US-504, US-601, US-602, US-604 — Compare the real download
# with the inline version before using either as evidence of the immutable snapshot.
def generate(client, period=PERIOD):
    ready = submit(client, client.get(REPORT, period), period)
    report = ready.context["file"]
    download = file_request(client, "download", report.access)
    assert download.status_code == 200 and download["Content-Type"] == "application/pdf"
    assert download.content == file_request(client, "preview", report.access).content
    return report, download.content


# US-103, US-304, US-308, US-502, US-504, US-601, US-602, US-604 — Ignore layout line breaks
# but retain the printed order of dates, tasks and people across all pages.
def printed(data):
    return " ".join(word for page in PdfReader(BytesIO(data)).pages for word in page.extract_text().split())


# US-103 AC-05 — Q-022 masks old identities in new views but cannot change a previously saved download.
def test_anonymous_planning(client, volunteer, admin):
    with patch("django.utils.timezone.now", return_value=datetime(2027, 1, 15, 11, tzinfo=utc.utc)):
        client.force_login(admin)
        for offset in (-1, 1):
            occurrence(f"Market {offset}", 9, 2, 1, volunteer, DAY + timedelta(days=offset))
        volunteer.availability.dates.create(date=DAY)
        before = list(Assignment.objects.values())
        old, saved = generate(client)
        assert printed(saved).count("Jos") == 2
        target = volunteer.user
        assert client.post(f"/users/{target.pk}/delete/", {"confirm": "anonymise"}).url == "/users/"
        target.refresh_from_db()
        assert file_request(client, "download", old.access).status_code == 410
        assert list(Assignment.objects.values()) == before and volunteer.availability.dates.get().date == DAY
        _, fresh = generate(client)
        for text in (printed(fresh), client.get("/planning/", MONTH).content.decode()):
            assert target.name in text and "Jos" not in text
            assert "test@example.org" not in text and target.email not in text
        assert printed(saved).count("Jos") == 2 and target.name not in printed(saved)


# US-304 AC-01, US-504 AC-07, US-601 AC-04 — Moving one reported shift resolves the old overlap and
# creates one on the new day.
def test_move_after_check(client, volunteer, mailoutbox):
    moving = occurrence("Morning", 9, 2, 1, volunteer)
    old = occurrence("Old", 10, 2, 1, volunteer)
    new = occurrence("New", 14, 2, 1, volunteer, DAY + timedelta(days=1))
    before = list(Assignment.objects.values())
    original = list(Activity.objects.values())
    report, saved = generate(client)
    assert list(Activity.objects.values()) == original
    assert "Morning · 09:00" in printed(saved)

    # US-304, US-504 — Both warnings must move to the new pair without a manual check.
    def conflicts():
        result = client.get("/planning/", MONTH).context["check"]
        return {warning.category: {a.task.activity_id for a in warning.assignments}
                for warning in result.validation.warnings if warning.category in (C.SAME_DAY, C.OVERLAP)}

    assert conflicts() == {c: {old.pk, moving.pk} for c in (C.OVERLAP, C.SAME_DAY)}
    data = {"start_date": "16/01/2027", "end_date": "16/01/2027", "start_time": "13:15", "end_time": "15:30"}
    assert client.post(f"/planning/{moving.pk}/dates/", data).status_code == 302
    moving.refresh_from_db()
    assert [timezone.localtime(t).strftime("%d/%m/%Y %H:%M") for t in (moving.start, moving.end)] == [
        "16/01/2027 13:15", "16/01/2027 15:30"]
    assert conflicts() == {c: {new.pk, moving.pk} for c in (C.OVERLAP, C.SAME_DAY)}
    assert list(Assignment.objects.values()) == before and not mailoutbox
    assert file_request(client, "download", report.access).content == saved


# US-308 AC-01, AC-05 — Delete assigned work in each lifecycle phase and revalidate the surviving
# schedule.
@pytest.mark.parametrize("hour", [7, 12, 17])
def test_delete_reported_occurrence(client, volunteer, admin, hour):
    removed = occurrence("Removed", 10, 4, 1, volunteer)
    kept = occurrence("Kept", 16, 1, 1)
    instant = datetime(2027, 1, 15, hour, tzinfo=utc.utc)
    with patch("django.utils.timezone.now", return_value=instant):
        client.force_login(admin)
        report, saved = generate(client)
        assert client.get("/planning/", MONTH).context["check"].total == 1
        assert client.post(f"/planning/{removed.pk}/delete/", {"confirm": removed.pk}).status_code == 302
        overview = client.get("/planning/", MONTH)
        assert overview.context["activities"] == [kept] and overview.context["check"].total == 0
        assert not Assignment.objects.exists() and not removed.tasks.exists()
        assert file_request(client, "download", report.access).content == saved
        _, latest = generate(client)
        assert "Removed" in printed(saved) and "Jos" in printed(saved)
        assert "Kept" in printed(latest) and "Removed" not in printed(latest) and "Jos" not in printed(latest)


# US-502 AC-05 — Removing an occupant alone changes live coverage and leaves earlier bytes intact.
def test_reported_removal(client, volunteer):
    work = occurrence("Market", 10, 2, 1, volunteer).tasks.get()
    report, saved = generate(client)
    remove = path(work, "remove", volunteer)
    assert client.post(remove, choice(client, remove)).status_code == 302
    page = client.get("/planning/", MONTH)
    assert page.context["check"].vacancies == 1 and b"Jos" not in page.content.split(b'class="occupants"')[1].split(b"</td>")[0]
    assert "Kassa Jos 0" in printed(saved) and file_request(client, "download", report.access).content == saved


# US-601 AC-01, AC-03, US-602 AC-01, AC-04, AC-06, AC-07, AC-08, AC-10 — Inspect printed rows,
# privacy, logo and static PDF structure across the full period.
def test_pdf_boundaries(client, volunteer, admin, mailoutbox):
    guest = User.objects.create_user("private@example.org", name="Eva", status="approved")
    Volunteer.objects.create(pk=9876543, user=guest)
    grant(guest, "Volunteer")
    work = occurrence("Morning", 9, 3, 3, volunteer).tasks.get()
    guest.volunteer.tasks.add(work.definition)
    Assignment.objects.create(task=work, volunteer=guest.volunteer)
    occurrence("Clash", 11, 2, 1, volunteer)
    occurrence("Evening", 18, 2, 2, day=DAY + timedelta(days=1))
    occurrence("Early", 10, 2, 1, day=DAY - timedelta(days=1))
    for offset in (-2, 2):
        occurrence("Outside", 10, 2, 1, day=DAY + timedelta(days=offset))
    for who in (guest.volunteer, volunteer):
        who.availability.dates.create(date=DAY.replace(day=27))
        who.availability.limits.create(month=DAY.replace(day=1), days=23)
    before = list(Assignment.objects.values())
    assert client.get(REPORT, PERIOD).context["check"].validation.counts[C.OVERLAP] == 1
    instant = datetime(2027, 1, 15, 23, 45, tzinfo=utc.utc)
    with patch("django.utils.timezone.now", return_value=instant):
        client.force_login(admin)
        report, data = generate(client)
    assert not mailoutbox and before == list(Assignment.objects.values())
    for extension in ("csv", "xlsx"):
        response = client.post(REPORT + f"file/{extension}/", {"token": report.access})
        assert response.status_code == 404
    assert report.filename.endswith(".pdf") and data.startswith(b"%PDF")
    pdf = PdfReader(BytesIO(data))
    root = pdf.trailer["/Root"]
    assert not {"/AcroForm", "/OpenAction", "/AA", "/Names"}.intersection(root)
    for page in pdf.pages:
        assert not page.get("/Annots") and not page.get("/AA") and len(page.images) == 1
    text = printed(data)
    assert "Aangemaakt op 16/01/2027 om 00:45" in text
    assert text.index("Early") < text.index("Morning") < text.index("Clash") < text.index("Evening")
    assert "Kassa Eva, Jos 1" in text or "Kassa Jos, Eva 1" in text
    assert "Kassa Jos 0" in text and "Kassa — 2" in text
    for private in ("Outside", "@", "27/01/2027", "23 werkdagen", "Maandlimiet",
                    "9876543", "volunteer_id", "task_id", "waarschuwing", "Overlappende", "beschikbaar"):
        assert private not in text


# US-601 AC-02, AC-18 — Recheck a withdrawal, then edit the source during rendering to distinguish
# the checked snapshot.
def test_withdrawal_and_render_race(client, volunteer):
    item = occurrence("Reviewed", 9, 2, 1, volunteer)
    date = volunteer.availability.dates.create(date=DAY)
    initial = client.get(REPORT, PERIOD)
    assert initial.context["check"].total == 0
    date.delete()
    changed = submit(client, initial)
    assert changed.context["check"].validation.counts[C.UNAVAILABLE] == 1
    assert changed.context["changes"] and "file" not in changed.context

    # US-601 — A concurrent edit after capture must not leak into the printed schedule.
    def edit_then_render(snapshot, generated):
        Activity.objects.filter(pk=item.pk).update(name="Later")
        return render_pdf(snapshot, generated)

    with patch("reporting.views.render_pdf", side_effect=edit_then_render):
        token = submit(client, changed).context["file"].access
    data = file_request(client, "download", token).content
    assert data == file_request(client, "preview", token).content
    assert "Reviewed" in printed(data) and "Later" not in printed(data)
    assert "Later" in printed(generate(client)[1])


# US-601 AC-05, US-603 AC-11, US-604 AC-13 — Recheck privileges on direct generation and exclude
# management actions from personal planning.
@pytest.mark.parametrize("role", ["Administrator", "Volunteer"])
def test_direct_generation(client, volunteer, role):
    occurrence("Market", 10, 1, 1, volunteer)
    review = client.get(REPORT, PERIOD)
    user = User.objects.create_user("reader@example.org", name="Reader", status="approved")
    grant(user, role)
    restricted = Client()
    restricted.force_login(user)
    assert submit(restricted, review).status_code == 403
    if role == "Volunteer":
        full = restricted.get("/personal/planning/", MONTH)
        assert "check" not in full.context
        for marker in (b"data-manage", b"warning_task", b"task-warnings", b"Niet beschikbaar", b"Planningsrapport"):
            assert marker not in full.content
        grant(user, "Coordinator")
        assert restricted.get("/personal/planning/", MONTH).context["check"]
        assert generate(restricted)[1].startswith(b"%PDF")
        for viewer in (user, volunteer.user):
            restricted.force_login(viewer)
            page = restricted.get("/personal/assignments/", MONTH).content.decode().split("personal-month")[1]
            for control in ("<button", "<form", "data-manage", "/replace/", "/assign/", "/remove/",
                            "Accepteren", "Weigeren", "Vervangen", "Ruilen", "Inschrijven"):
                assert control not in page


# US-601 AC-08 — Generate a date range entirely before or after a fixed clock.
@pytest.mark.parametrize("year", [2026, 2028])
def test_non_current_period(client, volunteer, admin, year):
    occurrence("Market", 9, 1, 1)
    with patch("django.utils.timezone.now", return_value=datetime(year, 1, 1, tzinfo=utc.utc)):
        client.force_login(admin)
        assert "Market" in printed(generate(client)[1])


# US-601 AC-10, AC-17 — Preserve editable dates when an empty or failed check cannot create a file.
def test_no_report_without_check(client, volunteer):
    with patch("reporting.views.render_pdf") as renderer, patch("reporting.views.temporary.store") as store:
        empty = client.get(REPORT, PERIOD)
        item = occurrence("Market", 9, 1, 1)
        review = client.get(REPORT, PERIOD)
        with patch("reporting.views.check_activities", side_effect=DatabaseError):
            failed = submit(client, review)
        item.delete()
        final = submit(client, review)
        assert empty.context["empty"] and final.context["empty"]
        assert failed.status_code == 503 and failed.context["previous_time"] == review.context["check"].completed
        for response in (empty, failed, final):
            assert "file" not in response.context
            for key in ("start", "end"):
                field = str(response.context["form"][key])
                assert PERIOD[key] in field and "disabled" not in field and "readonly" not in field
        renderer.assert_not_called()
        store.assert_not_called()


# US-602 AC-02, US-604 AC-03 — Compare replaced, newly assigned and deleted work in personal
# planning and both downloads.
def test_publication_changes(client, volunteer):
    reader = Client()
    reader.force_login(volunteer.user)
    old = occurrence("Original", 9, 1, 1, volunteer).tasks.get()
    new = occurrence("New shift", 11, 1, 1).tasks.get()
    removed = occurrence("Deleted", 14, 1, 1)
    replacement = User.objects.create_user("eva@example.org", name="Eva", status="approved")
    grant(replacement, "Volunteer")
    replacement.volunteer.tasks.add(old.definition)
    mine = "/personal/assignments/"
    assert b"Original" in reader.get(mine, MONTH).content
    report, first = generate(client)
    swap = path(old, "replace", volunteer)
    assert client.post(swap, choice(client, swap, replacement.volunteer)).status_code == 302
    assert client.post(path(new), choice(client, path(new), volunteer)).status_code == 302
    assert client.post(f"/planning/{removed.pk}/delete/", {"confirm": removed.pk}).status_code == 302
    current = reader.get(mine, MONTH).content.decode()
    assert "Original" not in current and "New shift" in current
    _, last = generate(client)
    assert "Deleted" in printed(first) and "Deleted" not in printed(last)
    assert "Kassa Jos 0" in printed(first).split("New shift")[0]
    assert "Kassa Eva 0" in printed(last).split("New shift")[0]
    assert "Kassa Jos 0" in printed(last).split("New shift")[1]
    assert file_request(client, "download", report.access).content == first


# US-602 AC-11 — Explicit departure removes the in-memory file and all handles without creating an
# archive.
def test_no_archive(client, volunteer):
    occurrence("Market", 9, 1, 1)
    with CaptureQueriesContext(connection) as writes:
        report, _ = generate(client)
        assert file_request(client, "leave", report.access).status_code == 204
    assert report.resume not in temporary._reports
    assert not any(q["sql"].startswith(("INSERT", "UPDATE")) and "django_session" not in q["sql"] for q in writes)
    grant(volunteer.user, "Coordinator")
    other = Client()
    other.force_login(volunteer.user)
    for viewer in (client, other):
        for action, token in (("download", report.access), ("resume", report.resume)):
            assert file_request(viewer, action, token).status_code == 410
        assert b"data-download" not in viewer.get(REPORT).content
