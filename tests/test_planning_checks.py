"""Increment 5C: automatic and manual Coordinator review (UX-503/504)."""
from datetime import date, datetime, timedelta
from unittest.mock import patch
from zoneinfo import ZoneInfo

import pytest
from django.db import DatabaseError

from accounts.roles import grant
from activities.models import Activity, ActivityDefinition, ActivityTaskDefinition, MannedActivityTask
from planning.checks import LABELS
from planning.models import Assignment
from validation.planning import Category

pytestmark = pytest.mark.django_db
MONTH = {"month": "2027-01"}
DAY = date(2027, 1, 15)


# US-103, US-107, US-108, US-110, US-202, US-301–US-305, US-307, US-308, US-401, US-402,
# US-501–US-505, US-601–US-604 — Vary staffing independently of timing to separate vacancies from
# volunteer conflicts.
def occurrence(name, hour, duration, required, volunteer=None, day=DAY):
    source, _ = ActivityDefinition.objects.get_or_create(name=name)
    start = datetime(day.year, day.month, day.day, hour, tzinfo=ZoneInfo("Europe/Brussels"))
    activity = Activity.objects.create(
        definition=source, name=name, start=start, end=start + timedelta(hours=duration),
    )
    task = MannedActivityTask.objects.create(
        activity=activity, definition=ActivityTaskDefinition.objects.get(name="Kassa"),
        name="Kassa", number_of_volunteers=required,
    )
    if volunteer:
        volunteer.tasks.add(task.definition)
        Assignment.objects.create(task=task, volunteer=volunteer)
    return activity


# US-103, US-107, US-108, US-110, US-202, US-301–US-308, US-401, US-402, US-501–US-505,
# US-601–US-604 — Keep the acting Coordinator separate from the Volunteer whose workload triggers
# warnings.
@pytest.fixture
def volunteer(client, person, admin):
    grant(person, "Volunteer")
    grant(admin, "Coordinator")
    client.force_login(admin)
    return person.volunteer


# US-110, US-202, US-402, US-502–US-505, US-603 — Combine related occurrences so display filters can
# hide part of a shared issue.
@pytest.fixture
def example(volunteer):
    volunteer.availability.limits.create(month=DAY.replace(day=1), days=0)
    return (occurrence("Winkelopening", 9, 3, 2, volunteer),
            occurrence("Goederentransport", 11, 3, 1, volunteer),
            occurrence("Onderhoud", 15, 2, 3, volunteer))


# US-503 AC-04, AC-07, AC-08, AC-09, AC-10, US-504 AC-09, AC-10, US-505 AC-05, US-603 AC-05, AC-09 —
# Count shared issues once in totals even when several rows carry badges.
def test_q504_badges_filter_and_summary(client, example):
    page = client.get("/planning/", MONTH)
    activities = page.context["activities"]
    assert [a.warning_count for a in activities] == [4, 4, 3]
    assert [a.tasks.all()[0].warning_count for a in activities] == [4, 4, 3]
    assert page.context["visible_warnings"] == 4
    assert page.context["check"].total == 4
    assert page.context["check"].vacancies == 3
    assert b"Controleer planning" in page.content
    assert b"Laatst gecontroleerd op" in page.content
    query = dict(MONTH, kind=example[2].definition_id, warnings=1, open=1)
    filtered = client.get("/planning/", query)
    assert filtered.context["activities"] == [example[2]]
    assert filtered.context["visible_warnings"] == 3
    assert filtered.context["total"]["vacancies"] == 2
    assert filtered.context["check"].total == 4
    assert filtered.context["clear_query"] == "month=2027-01"
    page = client.get("/planning/", dict(query, check=1))
    summary = page.context["check"]
    assert list(summary.validation.counts.values()) == [1, 1, 0, 1, 1, 0]
    assert len(summary.activity_ids) == 3 and summary.vacancies == 3
    html = page.content.decode()
    assert "Controleresultaten — januari 2027" in html
    assert all(label in html for label in LABELS.values())
    assert "Buiten huidige filters" in html and "Buiten de geselecteerde periode" not in html
    assert "Goederentransport" in html and "Winkelopening" in html
    assert "warnings=1#return" in html and "test@example.org" not in html


# US-503 AC-01, AC-04, AC-08, AC-09, US-504 AC-10, US-603 AC-08, AC-10 — Distinguish a fully
# filtered list from an empty review scope.
def test_q503_filter_combinations_no_matches_and_empty_scope(client, example):
    empty = occurrence("Onderhoud", 18, 1, 4)
    for vacancies, warnings, expected in [
        (False, False, [*example, empty]), (True, False, [example[0], example[2], empty]),
        (False, True, list(example)), (True, True, [example[0], example[2]]),
    ]:
        query = dict(MONTH, warnings="1" if warnings else "", open="1" if vacancies else "")
        result = client.get("/planning/", query).context
        assert result["activities"] == expected
        assert result["check"].vacancies == 7
    query = dict(MONTH, kind=example[1].definition_id, warnings=1, open=1)
    page = client.get("/planning/", query)
    assert page.context["visible_warnings"] == 0 and page.context["check"].total == 4
    assert b"geselecteerde filters" in page.content and b"Controleresultaten" in page.content
    assert b"data-fold-all" not in page.content
    page = client.get("/planning/", {"month": "2027-02", "check": 1})
    check = page.context["check"]
    assert check.total == check.vacancies == len(check.activity_ids) == 0
    assert page.content.count(b'class="category empty"') == 6


# US-503 AC-06, AC-10, US-504 AC-09, US-505 AC-03 — Retain overlap context beyond both
# single-activity and date-range selections.
def test_external_overlap_single_and_range(client, volunteer):
    occurrence("Nacht", 22, 4, 3, volunteer, date(2026, 12, 31))
    morning = occurrence("Vroeg", 1, 2, 1, volunteer, date(2027, 1, 1))
    volunteer.availability.dates.create(date=date(2027, 1, 1))
    for selection in (MONTH, dict(scope="activity", occurrence=morning.pk),
                      dict(scope="range", start="2027-01-01", end="2027-01-01")):
        page = client.get("/planning/", dict(selection, check=1))
        check = page.context["check"]
        assert check.activity_ids == {morning.pk} and check.vacancies == 0
        assert check.total == check.validation.counts[Category.OVERLAP] == 1
        assert b"Buiten de geselecteerde periode" in page.content and b"31/12/2026" in page.content
        assert b"01/01/2027" in page.content


# US-202 AC-07, US-402 AC-05, US-503 AC-05, US-504 AC-05, AC-07, AC-08, AC-09, US-505 AC-06 —
# Refresh saved checks after changes and surface read failures separately.
def test_recheck_changes_and_failure(client, volunteer, example):
    manual = dict(MONTH, check=1)
    volunteer.availability.dates.create(date=DAY)
    assert client.get("/planning/", MONTH).context["check"].total == 3
    volunteer.availability.limits.update(days=1)
    assert client.get("/planning/", manual).context["check"].total == 2
    example[0].delete()
    example[1].tasks.update(number_of_volunteers=3)
    check = client.get("/planning/", MONTH).context["check"]
    assert check.total == 1 and check.vacancies == 4
    example[1].tasks.get().assignments.all().delete()
    check = client.get("/planning/", manual).context["check"]
    assert check.total == 0 and check.vacancies == 5
    with patch("planning.checks.PlanningSnapshot.load", side_effect=DatabaseError):
        for query in (MONTH, manual):
            page = client.get("/planning/", query)
            assert page.status_code == 503
            assert b"controle is niet voltooid" in page.content and b"Opnieuw proberen" in page.content
            assert b"Laatst gecontroleerd" not in page.content and b"Geen activiteiten gepland" not in page.content


# US-110 AC-02, US-504 AC-09, US-505 AC-07, US-603 AC-03, AC-11. Supports US-503 AC-08 — Restrict
# operational reviews to coordinators outside assistance.
def test_operational_access_only(client, person, volunteer, example, admin):
    assisted = f"/assist/{volunteer.pk}/planning/"
    grant(admin, "Volunteer")
    assert b"Controleer planning" in client.get("/personal/planning/", MONTH).content
    assert client.get("/personal/assignments/", dict(MONTH, check=1)).status_code == 403
    with patch("planning.checks.PlanningSnapshot.load", side_effect=AssertionError):
        for url in (assisted, "/personal/planning/"):
            if url != assisted:
                client.force_login(person)
            response = client.get(url, dict(MONTH, warnings=1))
            assert response.status_code == 200 and len(response.context["activities"]) == 3
            assert b"waarschuwing" not in response.content.lower()
            assert b"Controleer planning" not in response.content
            assert client.get(url, dict(MONTH, check=1)).status_code == 403


# US-502–US-505, US-603 — Build a detail request within the selected review so tests can follow
# links outside its scope.
def warning_query(activity, volunteer, **extra):
    return dict(MONTH, check=1, warning_task=activity.tasks.get().pk, who=volunteer.pk, **extra)


# US-503 AC-10, US-504 AC-01, AC-10, US-505 AC-05, AC-08, AC-09 — Follow hidden placements while
# preserving the original issue grouping.
def test_hidden_assignment_review_and_shared_issues(client, example, volunteer):
    first, second, maintenance = example
    query = warning_query(first, volunteer, category="overlap", kind=maintenance.definition_id)
    response = client.get("/planning/", query)
    html = response.content.decode()
    assert "Buiten huidige filters" in html and "4 waarschuwingen" in html
    assert "Niet beschikbaar op 15/01/2027" in html and "1 van 0 werkdagen" in html
    assert "1 van 2 ingepland · 1 open plaats" in html
    assert "Goederentransport" in html and "Onderhoud" in html
    assert "09:00" in html and "14:00" in html
    assert "overlappen van 15/01/2027 11:00 tot 15/01/2027 12:00" in html
    assert f'warning_task={second.tasks.get().pk}&amp;who={volunteer.pk}' in html
    assert "category=overlap#category-overlap" in html and "<article>" in html
    origin = client.get(response.context["origin"])
    assert origin.context["expanded"] == "overlap"
    assert origin.context["activities"] == [maintenance]
    assert origin.context["visible_warnings"] == 3 and origin.context["result_count"] == 4
    activity = client.get("/planning/", dict(MONTH, check=1, focus_activity=maintenance.pk))
    assert activity.context["result_count"] == 3
    assert b"Goederentransport" in activity.content
    assert "warning_task=" not in activity.content.decode().split("Overlappende activiteiten")[1]
    assert Assignment.objects.count() == 3


# US-505 AC-08 — A related placement outside the review can have further conflicts of its own.
def test_outside_assignment_has_own_explanations(client, volunteer):
    night = occurrence("Nacht", 22, 4, 3, volunteer, date(2026, 12, 31))
    morning = occurrence("Vroeg", 1, 2, 1, volunteer, date(2027, 1, 1))
    volunteer.availability.dates.create(date=date(2027, 1, 1))
    query = warning_query(night, volunteer, focus_activity=morning.pk)
    page = client.get("/planning/", query)
    assert page.context["result_count"] == 1 and page.context["check"].vacancies == 0
    assert len(page.context["detail"]["issues"]) == 2
    assert b"Buiten de geselecteerde periode" in page.content
    assert b"Niet beschikbaar op 31/12/2026" in page.content
    assert b"Vroeg" in page.content and b"01/01/2027 02:00" in page.content
    assert b"Meerdere opdrachten" not in page.content


# US-502 AC-07, AC-09, US-505 AC-06, AC-09, AC-10 — Recompute the review after correcting an
# assignment from detail.
def test_correction_returns_to_current_results(client, volunteer):
    from urllib.parse import urlencode

    from accounts.models import User

    volunteer.availability.dates.create(date=DAY)
    first = occurrence("Winkelopening", 9, 3, 1, volunteer)
    occurrence("Vervoer", 11, 2, 1, volunteer)
    query = warning_query(first, volunteer, category="overlap", warnings=1)
    page = client.get("/planning/", query)
    assert len(page.context["detail"]["issues"]) == 2
    other = User.objects.create_user("other@example.org", name="Noor", status="approved")
    grant(other, "Coordinator")
    client.force_login(other)
    assert len(client.get("/planning/", query).context["detail"]["issues"]) == 2
    task = first.tasks.get()
    for operation in ("replace", "remove"):
        url = f"/planning/{first.pk}/tasks/{task.pk}/{volunteer.pk}/{operation}/?" + urlencode({
            "review": page.context["origin"],
        })
        confirmation = client.get(url)
        assert client.get(confirmation.context["back"]).context["detail"]["task"] == task
        assert Assignment.objects.count() == 2
    result = client.post(url, {"confirmation": confirmation.context["confirmation"], "confirm": "remove"},
                         follow=True)
    assert result.context["check"].total == 0 and result.context["check"].vacancies == 1
    assert result.context["activities"] == [] and b"1 open" in result.content
    stale = client.get("/planning/", query)
    assert b"De planning is gewijzigd" in stale.content and b"Verwijderen" not in stale.content


# US-504 AC-10, US-505 AC-07, US-603 AC-11 — Enforce access on direct detail requests and
# distinguish failed reads.
def test_detail_permissions_and_failed_read(client, admin, person, volunteer, example):
    from accounts.roles import revoke

    query = warning_query(example[0], volunteer)
    with patch("planning.checks.PlanningCheck.detail", side_effect=DatabaseError):
        page = client.get("/planning/", query)
        assert page.status_code == 503 and b"Opnieuw proberen" in page.content
        assert b"Controleresultaten" not in page.content
    assert client.get(f"/assist/{volunteer.pk}/planning/", query).status_code == 403
    revoke(admin, "Coordinator")
    assert client.get("/planning/", query).status_code == 403
    client.force_login(person)
    assert client.get("/personal/planning/", query).status_code == 403


# US-503 AC-03, US-504 AC-04, AC-09, US-505 AC-01, AC-02, AC-04, AC-08 — Count duplicate source rows
# as one placement with a separate duplicate warning.
@pytest.mark.parametrize("copies,other,expected", [
    (2, None, {Category.DUPLICATE}),
    (3, None, {Category.DUPLICATE}),
    (1, "task", {Category.MULTIPLE_TASKS}),
    (2, "task", {Category.MULTIPLE_TASKS, Category.DUPLICATE}),
    (1, "later", {Category.SAME_DAY}),
    (2, "overlap", {Category.DUPLICATE, Category.SAME_DAY, Category.OVERLAP}),
    (3, "unavailable", {Category.DUPLICATE, Category.UNAVAILABLE, Category.MONTHLY_MAXIMUM}),
])
def test_q505_logical_assignment_counts(client, volunteer, copies, other, expected):
    from validation.planning import PlanningSnapshot

    first = occurrence("Winkelopening", 9, 3, 2, volunteer)
    query = warning_query(first, volunteer, focus_activity=first.pk)
    if other == "task":
        definition = ActivityTaskDefinition.objects.exclude(name="Kassa").first()
        volunteer.tasks.add(definition)
        task = first.tasks.create(definition=definition, name=definition.name, number_of_volunteers=1)
        Assignment.objects.create(task=task, volunteer=volunteer)
    elif other in ("overlap", "later"):
        occurrence("Vervoer", 11 if other == "overlap" else 14, 2, 1, volunteer)
    if other == "unavailable":
        volunteer.availability.limits.create(month=DAY.replace(day=1), days=0)
    else:
        volunteer.availability.dates.create(date=DAY)

    # The database enforces uniqueness. Simulate imported duplicate references
    # at the read boundary, keeping the real task, interval and person.
    original = PlanningSnapshot.from_rows

    # US-505 — Inject legacy references that current database constraints would reject.
    def imported(rows, dates, limits, **kwargs):
        rows = list(rows)
        return original(rows + [rows[0]] * (copies - 1), dates, limits, **kwargs)

    before = list(Assignment.objects.values_list("pk", flat=True))
    with patch.object(PlanningSnapshot, "from_rows", side_effect=imported):
        page = client.get("/planning/", query)
        assert page.context["activities"][0].warning_count == len(expected)
        assert page.context["result_count"] == len(expected)
        assert {w.category for w in page.context["check"].validation.warnings} == expected
        assert len(page.context["detail"]["issues"]) == len(expected)
        assert b"1 van 2 ingepland" in page.content
        if copies > 1:
            assert b"slechts" in page.content
        if other == "unavailable":
            assert b"1 van 0 werkdagen" in page.content
        summary = client.get(page.context["origin"])
        assert {key for key, label, rows in summary.context["categories"] if rows} == expected
    assert list(Assignment.objects.values_list("pk", flat=True)) == before


# US-502 AC-02, AC-08, US-504 AC-07, US-505 AC-10, AC-11 — Replacing one occupant must preserve
# unrelated warning context.
def test_replace_from_warning_preserves_other_issues(client, volunteer, example):
    from urllib.parse import urlencode

    from accounts.models import User

    task = example[0].tasks.get()
    candidate = User.objects.create_user("new@example.org", name="Jean", status="approved")
    grant(candidate, "Volunteer")
    candidate.volunteer.tasks.add(task.definition)
    query = warning_query(example[0], volunteer, category="overlap", kind=example[2].definition_id)
    origin = client.get("/planning/", query).context["origin"]
    url = f"/planning/{example[0].pk}/tasks/{task.pk}/{volunteer.pk}/replace/?" + urlencode({"review": origin})
    form = client.get(url)
    assert b"Niet beschikbaar op 15/01/2027" in form.content
    page = client.post(url, {
        "confirmation": form.context["confirmation"], "confirm": "replace",
        "volunteer": candidate.volunteer.pk,
    }, follow=True)
    assert task.assignments.get().volunteer == candidate.volunteer
    assert page.context["check"].validation.counts[Category.OVERLAP] == 0
    assert page.context["check"].validation.counts[Category.UNAVAILABLE] == 2
    assert page.context["check"].vacancies == 3
    assert page.context["activities"] == [example[2]]
    assert page.context["visible_warnings"] == 3 and page.context["result_count"] == 4
