"""Read-only US-504/505 checks, shared by saved planning and candidate previews."""
from collections import Counter, defaultdict
from dataclasses import dataclass, replace
from datetime import UTC, date, datetime
from enum import StrEnum

from django.db import transaction
from django.utils import timezone

from planning.models import Assignment
from volunteers.models import AvailableDate, MonthLimit
from .monthly import MonthlyComparison


# US-501, US-502, US-504, US-505, US-601 — Share warning identifiers across preview, review and
# report comparison.
class Category(StrEnum):
    UNAVAILABLE = "unavailable"
    MONTHLY_MAXIMUM = "monthly_maximum"
    MULTIPLE_TASKS = "multiple_tasks"
    SAME_DAY = "same_day"
    OVERLAP = "overlap"
    DUPLICATE = "duplicate"


# US-501, US-502, US-504, US-505, US-601 — Keep instants for overlap checks and derive the
# Belgian start day for availability and monthly limits.
@dataclass(frozen=True)
class ScheduledTask:
    task_id: int
    activity_id: int
    start: datetime
    end: datetime

    # US-501, US-502 — Copy the scheduled interval for projection without retaining a mutable ORM
    # instance.
    @classmethod
    def from_task(cls, task):
        return cls(task.pk, task.activity_id, task.activity.start, task.activity.end)

    # US-501, US-502, US-504, US-505, US-601 — An overnight shift belongs to its local start day
    # even when its end falls in another month.
    @property
    def day(self):
        return timezone.localdate(self.start, timezone.get_default_timezone())


# US-503, US-504, US-505, US-601 — One volunteer on one scheduled task contributes once to
# workload even when several stored rows refer to that placement.
@dataclass(frozen=True)
class LogicalAssignment:
    volunteer_id: int
    task: ScheduledTask
    # Empty for a proposed assignment. Legacy duplicates keep all source IDs.
    reference_ids: tuple[int, ...] = ()


# US-501, US-502, US-504, US-505, US-601 — All contributing assignments belong to the same
# person. Only a monthly excess carries a comparison.
@dataclass(frozen=True)
class Warning:
    category: Category
    assignments: tuple[LogicalAssignment, ...]
    comparison: MonthlyComparison | None = None

    # US-501, US-502, US-504, US-505, US-601 — A warning groups placements for one person, even
    # across several activities.
    @property
    def volunteer_id(self):
        return self.assignments[0].volunteer_id


# US-504, US-505, US-601 — Filter complete issues after validation so a selection boundary cannot
# hide the other side of a conflict.
@dataclass(frozen=True)
class Validation:
    warnings: tuple[Warning, ...]

    # US-504, US-505, US-601 — Include categories with no violations so each review uses the same
    # keys.
    @property
    def counts(self):
        counts = Counter(w.category for w in self.warnings)
        return {category: counts[category] for category in Category}

    # US-504, US-505, US-601 — Scope by occurrence after checking the whole workload.
    def for_activities(self, activity_ids):
        """Q504-2: select violations once, retaining all outside context."""
        ids = set(activity_ids)
        return Validation(tuple(
            w for w in self.warnings if any(a.task.activity_id in ids for a in w.assignments)
        ))

    # US-504, US-505, US-601 — Match both identifiers because several volunteers can share a
    # task.
    def for_assignment(self, volunteer_id, task_id):
        return Validation(tuple(
            w for w in self.warnings if w.volunteer_id == volunteer_id
            and any(a.task.task_id == task_id for a in w.assignments)
        ))


# US-501, US-502, US-505, US-601 — Sweep occurrences in start order. Each still-active group
# yields one overlapping pair regardless of how many tasks each contains.
def _overlaps(by_activity):
    # Compare instants, including across daylight-saving transitions. An
    # interval ending exactly when another begins shares no scheduled time.
    active = []
    for group in sorted(by_activity.values(), key=lambda rows: rows[0].task.start.astimezone(UTC)):
        start = group[0].task.start.astimezone(UTC)
        active = [prior for prior in active if prior[0].task.end.astimezone(UTC) > start]
        for prior in active:
            yield Warning(Category.OVERLAP, tuple(prior + group))
        active.append(group)


# US-501, US-502, US-504, US-505, US-601 — Evaluate limits, availability and conflicts together
# across one volunteer's assignments.
@dataclass(frozen=True)
class Workload:
    """One person's complete schedule, including work outside the displayed period."""
    assignments: tuple[LogicalAssignment, ...]
    available: frozenset[date]
    limits: dict[date, int]

    # US-501, US-502, US-504 — Mirror the database count in planning.monthly for projected
    # workloads that have no saved rows yet.
    def assigned_days(self, month):
        first = month.replace(day=1)
        return len({a.task.day for a in self.assignments if a.task.day.replace(day=1) == first})

    # US-501, US-502, US-504, US-505, US-601 — Group by the unit of each rule. A single
    # assignment may contribute to several distinct categories.
    def warnings(self):
        by_day = defaultdict(list)
        by_month = defaultdict(list)
        by_activity = defaultdict(list)
        for item in self.assignments:
            if len(item.reference_ids) > 1:
                yield Warning(Category.DUPLICATE, (item,))
            day = item.task.day
            by_day[day].append(item)
            by_month[day.replace(day=1)].append(item)
            by_activity[item.task.activity_id].append(item)

        for day, rows in by_day.items():
            if day not in self.available:
                yield Warning(Category.UNAVAILABLE, tuple(rows))
            # Q-021: several tasks in one occurrence are a single daily commitment.
            if len({item.task.activity_id for item in rows}) > 1:
                yield Warning(Category.SAME_DAY, tuple(rows))
        for month, rows in by_month.items():
            maximum = self.limits.get(month)
            if maximum is not None:
                comparison = MonthlyComparison(len({a.task.day for a in rows}), maximum)
                if comparison.exceeded:
                    yield Warning(Category.MONTHLY_MAXIMUM, tuple(rows), comparison)
        for rows in by_activity.values():
            if len(rows) > 1:
                yield Warning(Category.MULTIPLE_TASKS, tuple(rows))
        yield from _overlaps(by_activity)


# US-501, US-502, US-504, US-505, US-601 — A restricted snapshot limits people only. Their
# complete schedules are needed for cross-period conflicts.
@dataclass(frozen=True)
class PlanningSnapshot:
    people: dict[int, Workload]
    volunteer_ids: frozenset[int] | None = None

    # US-501, US-502, US-504, US-505, US-601 — None requests all volunteers. An empty participant
    # set deliberately selects nobody.
    @classmethod
    @transaction.atomic
    def load(cls, volunteer_ids=None):
        """Read a consistent snapshot in three queries. Never filter by date here."""
        links = Assignment.objects.all()
        dates = AvailableDate.objects.all()
        limits = MonthLimit.objects.all()
        ids = None if volunteer_ids is None else frozenset(volunteer_ids)
        if ids is not None:
            links = links.filter(volunteer_id__in=ids)
            dates = dates.filter(availability__volunteer_id__in=ids)
            limits = limits.filter(availability__volunteer_id__in=ids)
        rows = links.order_by("task__activity__start", "task_id", "pk").values_list(
            "volunteer_id", "task_id", "task__activity_id", "task__activity__start",
            "task__activity__end", "pk",
        )
        return cls.from_rows(
            rows, dates.values_list("availability__volunteer_id", "date"),
            limits.values_list("availability__volunteer_id", "month", "days"), volunteer_ids=ids,
        )

    # US-501, US-502, US-504, US-505, US-601 — Index query results by volunteer, including
    # candidates who have preferences but no placements.
    @classmethod
    def from_rows(cls, rows, dates, limits, *, volunteer_ids=None):
        # Q505-1: collapse repeated references before every other check.
        tasks = {}
        links = defaultdict(lambda: defaultdict(list))
        available = defaultdict(set)
        maxima = defaultdict(dict)
        for person, task, activity, start, end, pk in rows:
            tasks[task] = ScheduledTask(task, activity, start, end)
            links[person][task].append(pk)
        for person, day in dates:
            available[person].add(day)
        for person, month, days in limits:
            maxima[person][month] = days
        return cls({
            person: Workload(
                tuple(LogicalAssignment(person, tasks[key], tuple(ids)) for key, ids in links[person].items()),
                frozenset(available[person]), maxima[person],
            )
            for person in sorted(links.keys() | available.keys() | maxima.keys())
        }, volunteer_ids)

    # US-501, US-502 — An included candidate with no records has an empty workload. A person
    # omitted from the query has an unknown workload.
    def workload(self, volunteer_id):
        if self.volunteer_ids is not None and volunteer_id not in self.volunteer_ids:
            raise ValueError("Volunteer was not included in this snapshot.")
        return self.people.get(volunteer_id, Workload((), frozenset(), {}))

    # US-501, US-502, US-504, US-505, US-601 — Each rule concerns one volunteer, so the complete
    # result is the union of individual workloads' warnings.
    def validate(self):
        return Validation(tuple(w for person in self.people.values() for w in person.warnings()))

    # US-501, US-502 — Copy the person index and replace only affected workloads so every
    # candidate preview starts from the same saved state.
    def project(self, task: ScheduledTask, *, incoming=None, outgoing=None):
        """Preview an addition, removal or swap without writing any records.

        IDs are Volunteer IDs. Candidates must be included when loading a
        restricted snapshot. Check permissions, eligibility and capacity
        again in the eventual write transaction.
        """
        if incoming is None and outgoing is None:
            raise ValueError("An incoming or outgoing Volunteer is required.")
        people = self.people.copy()
        if incoming is not None:
            current = self.workload(incoming)
            if any(a.task.task_id == task.task_id for a in current.assignments):
                raise ValueError("Volunteer already assigned to this task.")
            people[incoming] = replace(
                current, assignments=(*current.assignments, LogicalAssignment(incoming, task)),
            )
        if outgoing is not None:
            current = self.workload(outgoing)
            remaining = tuple(a for a in current.assignments if a.task.task_id != task.task_id)
            if len(remaining) == len(current.assignments):
                raise ValueError("Outgoing Volunteer is not assigned to this task.")
            people[outgoing] = replace(current, assignments=remaining)
        return replace(self, people=people)
