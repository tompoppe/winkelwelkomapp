"""Increment 5A: validation of saved planning and hypothetical changes."""
from datetime import UTC, date, datetime, timedelta
from zoneinfo import ZoneInfo

import pytest
from django.utils import timezone

from accounts.roles import grant
from activities.models import Activity, MannedActivityTask
from planning.models import Assignment
from validation.monthly import MonthlyComparison
from validation.planning import Category as C, PlanningSnapshot, ScheduledTask

BRUSSELS = ZoneInfo("Europe/Brussels")
JAN = date(2027, 1, 1)
DAY = date(2027, 1, 15)


# US-501–US-505 — Construct local instants for availability, month and overlap boundaries.
def local(day, hour):
    return datetime(day.year, day.month, day.day, hour, tzinfo=BRUSSELS)


# US-501–US-505 — Match the snapshot query's column order so tests can model duplicate legacy rows
# that the current schema prevents.
def row(task, start, end, *, person=1, activity=None, pk=None):
    return person, task, activity or task, start, end, pk or task


# US-501–US-505 — Compare rule membership independently of warning order or multiplicity.
def categories(result):
    return {w.category for w in result.warnings}


# US-504 AC-10, US-505 AC-05 — A shared warning can appear on several activity badges while
# contributing only once to the complete review.
def test_q504_shared_warnings_are_counted_once():
    rows = [row(i, local(DAY, start), local(DAY, end))
            for i, (start, end) in enumerate([(9, 12), (11, 14), (15, 17)], 1)]
    result = PlanningSnapshot.from_rows(rows, [], [(1, JAN, 0)]).validate()
    assert list(result.counts.values()) == [1, 1, 0, 1, 1, 0]
    assert [len(result.for_activities([i]).warnings) for i in [1, 2, 3]] == [4, 4, 3]
    assert len(result.for_activities([1, 2, 3]).warnings) == 4
    visible = result.for_activities([3])
    assert C.OVERLAP not in categories(visible)
    assert all(len(w.assignments) == 3 for w in visible.warnings)
    assert len(result.for_assignment(1, 1).warnings) == 4
    assert result.for_activities([]).counts == {key: 0 for key in C}
    assert not result.for_assignment(2, 1).warnings


# US-505 AC-03 — Keep related work across New Year without importing unrelated warnings into the
# review.
def test_cross_year_overlap_includes_context_without_unrelated_warnings():
    previous = date(2026, 12, 31)
    rows = [
        row(1, local(previous, 22), local(JAN, 2)),
        row(2, local(JAN, 1), local(JAN, 3)),
        row(3, local(JAN, 3), local(JAN, 4), person=2),
    ]
    snapshot = PlanningSnapshot.from_rows(rows, [(1, JAN), (2, JAN)], [])
    result = snapshot.validate()
    assert categories(result) == {C.UNAVAILABLE, C.OVERLAP}
    january = result.for_activities([2, 3])
    assert categories(january) == {C.OVERLAP}
    assert [a.task.activity_id for a in january.warnings[0].assignments] == [1, 2]
    assert not result.for_activities([3]).warnings
    assert snapshot.workload(1).assigned_days(JAN) == 1


# US-503 AC-03, US-504 AC-03, US-505 AC-04, AC-05 — Collapse duplicate placements before checking
# the remaining rules.
def test_duplicate_references_do_not_multiply_conflicts():
    rows = [row(1, local(DAY, 9), local(DAY, 12), pk=i) for i in (1, 2, 3)]
    duplicate = PlanningSnapshot.from_rows(rows, [(1, DAY)], [])
    assert list(duplicate.validate().counts.values()) == [0, 0, 0, 0, 0, 1]
    assert duplicate.workload(1).assignments[0].reference_ids == (1, 2, 3)
    assert duplicate.workload(1).assigned_days(JAN) == 1
    rows.extend([
        row(2, local(DAY, 9), local(DAY, 12), activity=1, pk=4),
        row(3, local(DAY, 11), local(DAY, 13), pk=5),
    ])
    result = PlanningSnapshot.from_rows(rows, [], [(1, JAN, 0)]).validate()
    assert list(result.counts.values()) == [1, 1, 1, 1, 1, 1]
    assert categories(result.for_assignment(1, 2)) == set(C) - {C.DUPLICATE}
    assert categories(result.for_assignment(1, 3)) == set(C) - {C.DUPLICATE, C.MULTIPLE_TASKS}
    overlap, = [w for w in result.warnings if w.category == C.OVERLAP]
    assert len(overlap.assignments) == 3
    swap = duplicate.project(duplicate.workload(1).assignments[0].task, outgoing=1, incoming=2)
    assert not swap.workload(1).assignments and len(swap.workload(2).assignments) == 1
    assert C.DUPLICATE not in categories(swap.validate())


# US-505 AC-02. Supports US-505 AC-03 — Count each overlapping pair once and treat adjacent
# intervals as disjoint.
def test_each_overlapping_pair_once_and_touching_intervals_are_separate():
    rows = [row(i, local(DAY, start), local(DAY, end))
            for i, (start, end) in enumerate([(9, 15), (10, 12), (11, 12), (12, 14)], 1)]
    result = PlanningSnapshot.from_rows(reversed(rows), [(1, DAY)], []).validate()
    pairs = [tuple(a.task.activity_id for a in w.assignments)
             for w in result.warnings if w.category == C.OVERLAP]
    assert sorted(pairs) == [(1, 2), (1, 3), (1, 4), (2, 3)]
    assert result.counts[C.SAME_DAY] == 1
    assert result.counts[C.MULTIPLE_TASKS] == 0


# US-504 AC-02, US-505 AC-02 — Compare elapsed instants during the repeated hour while grouping
# starts by Belgian day.
def test_repeated_hour_uses_instants_and_belgian_date():
    first = datetime(2027, 10, 31, 2, 10, tzinfo=BRUSSELS)
    second = first.replace(fold=1)
    rows = [row(i, start, start.astimezone(UTC) + timedelta(minutes=20))
            for i, start in enumerate([first, second], 1)]
    with timezone.override("America/New_York"):
        result = PlanningSnapshot.from_rows(rows, [(1, first.date())], []).validate()
        assert categories(result) == {C.SAME_DAY}


# US-503 AC-10, US-504 AC-03, AC-04 — Check the entire month for each person before restricting
# displayed activities.
def test_scope_uses_entire_month_and_counts_people_independently():
    rows = [row(i, local(day, 9), local(day, 12), person=person, pk=person * 10 + i)
            for person in (1, 2, 3) for i, day in enumerate([JAN, DAY, DAY + timedelta(days=1)], 1)]
    snapshot = PlanningSnapshot.from_rows(rows, [], [(1, JAN, 1), (2, JAN, 3)])
    scoped = snapshot.validate().for_activities([2])
    assert scoped.counts[C.UNAVAILABLE] == 3
    excess, = [w for w in scoped.warnings if w.category == C.MONTHLY_MAXIMUM]
    assert excess.volunteer_id == 1 and excess.comparison == MonthlyComparison(3, 1)
    assert excess.comparison.difference == 2 and len(excess.assignments) == 3
    assert not scoped.for_assignment(1, 2).counts[C.SAME_DAY]


# US-501 AC-08, US-502 AC-04, US-504 AC-03, US-505 AC-01 — Compare hypothetical changes against the
# original workload to catch state leaking between previews.
def test_preview_tracks_distinct_days_and_independent_changes():
    slot = ScheduledTask(2, 1, local(DAY, 9), local(DAY, 12))
    rows = [row(1, slot.start, slot.end), row(2, slot.start, slot.end, activity=1, person=2)]
    original = PlanningSnapshot.from_rows(rows, [(1, DAY), (2, DAY)], [(1, JAN, 1)])
    swap = original.project(slot, incoming=1, outgoing=2)
    assert swap.workload(2).assigned_days(JAN) == 0
    assert swap.workload(1).assigned_days(JAN) == 1
    assert categories(swap.validate().for_assignment(1, 2)) == {C.MULTIPLE_TASKS}

    # Q-021: only a second occurrence on the same Belgian date adds a daily issue.
    later = ScheduledTask(4, 4, local(DAY, 14), local(DAY, 16))
    mixed = swap.project(later, incoming=1)
    result = mixed.validate()
    assert result.counts[C.SAME_DAY] == result.counts[C.MULTIPLE_TASKS] == 1
    assert categories(result.for_assignment(1, 2)) == {C.MULTIPLE_TASKS, C.SAME_DAY}
    assert categories(result.for_assignment(1, 4)) == {C.SAME_DAY}
    assert categories(mixed.project(later, outgoing=1).validate()) == {C.MULTIPLE_TASKS}

    extra = ScheduledTask(3, 3, local(JAN, 9), local(JAN, 12))
    projected = swap.project(extra, incoming=1)
    assert projected.workload(1).assigned_days(JAN) == 2
    assert categories(projected.validate().for_assignment(1, 3)) == {C.UNAVAILABLE, C.MONTHLY_MAXIMUM}
    assert projected.project(extra, outgoing=1) == swap
    assert not original.validate().warnings
    with pytest.raises(ValueError):
        original.project(slot, incoming=2)
    with pytest.raises(ValueError):
        original.project(slot, outgoing=1, incoming=3)


# US-501 AC-08, US-502 AC-08, US-504 AC-05, AC-06, US-505 AC-05 — Verify projected results against
# saved workloads without persisting the preview.
@pytest.mark.django_db
def test_saved_snapshot_and_preview_match_without_writes(person, admin, task, django_assert_num_queries):
    for user in (person, admin):
        grant(user, "Volunteer")
        user.volunteer.tasks.add(task.definition)
    incoming, outgoing = person.volunteer, admin.volunteer
    first = local(DAY, 10)
    task.activity.start, task.activity.end = first, first + timedelta(hours=2)
    task.activity.save()
    earlier = Activity.objects.create(
        definition=task.activity.definition, name=task.activity.name,
        start=local(DAY, 9), end=local(DAY, 11),
    )
    work = MannedActivityTask.objects.create(
        activity=earlier, definition=task.definition, name=task.name, number_of_volunteers=1,
    )
    Assignment.objects.create(volunteer=incoming, task=work)
    link = Assignment.objects.create(volunteer=outgoing, task=task)
    outgoing.availability.dates.create(date=DAY)
    incoming.availability.limits.create(month=JAN, days=0)
    saved = PlanningSnapshot.load()
    slot = ScheduledTask.from_task(task)
    with django_assert_num_queries(0):
        preview = saved.project(slot, outgoing=outgoing.pk, incoming=incoming.pk)
        predicted = preview.validate().for_assignment(incoming.pk, task.pk)
        assert categories(predicted) == {C.UNAVAILABLE, C.MONTHLY_MAXIMUM, C.SAME_DAY, C.OVERLAP}
        assert not preview.workload(outgoing.pk).assignments
        assert not saved.validate().for_activities([task.activity_id]).warnings
    assert Assignment.objects.get(task=task) == link
    link.volunteer = incoming
    link.save()
    assert PlanningSnapshot.load().validate().for_assignment(incoming.pk, task.pk).counts == predicted.counts
    incoming.tasks.clear()
    incoming.availability.dates.create(date=DAY)
    incoming.availability.limits.update(days=1)
    refreshed = PlanningSnapshot.load([incoming.pk]).validate()
    assert categories(refreshed) == {C.SAME_DAY, C.OVERLAP}
    earlier.delete()
    assert not PlanningSnapshot.load().validate().warnings


# US-502 AC-04, US-504 AC-01, US-505 AC-02. Supports US-501 AC-08 — Distinguish same-day work from
# overlapping work and repeated task types from duplicate placements.
def test_same_day_nonoverlapping_tasks_and_same_task_on_different_dates():
    rows = [row(1, local(DAY, 8), local(DAY, 9)), row(2, local(DAY, 12), local(DAY, 15))]
    original = PlanningSnapshot.from_rows(rows, [(1, DAY)], [])
    assert categories(original.validate()) == {C.SAME_DAY}
    removed = original.project(ScheduledTask(2, 2, rows[1][2], rows[1][3]), outgoing=1)
    assert not removed.validate().warnings
    assert removed.workload(1).assigned_days(JAN) == 1
    other = ScheduledTask(3, 3, local(JAN, 8), local(JAN, 9))
    added = removed.project(other, incoming=1)
    assert categories(added.validate()) == {C.UNAVAILABLE}
    assert added.workload(1).assigned_days(JAN) == 2


# US-504 AC-01. Supports US-501 AC-08, US-502 AC-08 — A candidate with no saved rows has a known
# empty workload. An omitted candidate cannot be projected.
@pytest.mark.django_db
def test_restricted_preview_distinguishes_empty_from_unloaded(person, admin, task):
    grant(person, "Volunteer")
    grant(admin, "Volunteer")
    candidate = person.volunteer.pk
    snapshot = PlanningSnapshot.load([candidate])
    slot = ScheduledTask.from_task(task)
    projected = snapshot.project(slot, incoming=candidate)
    assert categories(projected.validate()) == {C.UNAVAILABLE}
    assert snapshot.workload(candidate).assigned_days(slot.day) == 0
    with pytest.raises(ValueError, match="not included"):
        projected.project(slot, incoming=admin.volunteer.pk, outgoing=candidate)
    assert not Assignment.objects.exists()
