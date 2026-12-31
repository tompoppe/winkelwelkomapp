"""UX-503–505: show shared violations in Planning, results and assignment detail."""
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import datetime

from django.utils import timezone

from activities.models import MannedActivityTask
from validation.planning import Category, PlanningSnapshot, Validation
from volunteers.models import Volunteer
from .assignments import explain, related_names


LABELS = {
    Category.UNAVAILABLE: "Niet-beschikbare vrijwilligers",
    Category.MONTHLY_MAXIMUM: "Maandmaximum overschreden",
    Category.MULTIPLE_TASKS: "Meerdere taken per activiteit",
    Category.SAME_DAY: "Meerdere opdrachten per dag",
    Category.OVERLAP: "Overlappende activiteiten",
    Category.DUPLICATE: "Dubbele toewijzingen binnen een taak",
}


# US-503, US-504, US-505, US-601 — Keep the original selection and vacancy total alongside the
# warnings so narrower views can still explain their scope.
@dataclass(frozen=True)
class PlanningCheck:
    validation: Validation
    activity_ids: set[int]
    vacancies: int
    completed: datetime

    # US-504, US-505, US-601 — One warning can contribute to several row badges. Count the
    # underlying issues once.
    @property
    def total(self):
        return len(self.validation.warnings)

    # US-504, US-505, US-601 — Distinguish a related occurrence outside the review from one
    # hidden by a display filter.
    def location(self, activity_id, visible_ids):
        if activity_id not in self.activity_ids:
            return "Buiten de geselecteerde periode"
        if activity_id not in visible_ids:
            return "Buiten huidige filters"
        return ""

    # US-504, US-505, US-601 — Provide links to contributing assignments, optionally omitting the
    # one already open.
    def items(self, warning, names, visible_ids, exclude=None):
        for assignment in warning.assignments:
            slot = assignment.task
            if slot.task_id == exclude:
                continue
            activity, task = names[slot.task_id]
            yield {"activity": activity, "task": task, "slot": slot,
                   "who": warning.volunteer_id, "location": self.location(slot.activity_id, visible_ids)}

    # US-504, US-505, US-601 — Initialise every category so the review shows zero counts
    # alongside populated groups.
    def categories(self, visible_ids, validation):
        """Show each issue once with all its assignments, even outside the review."""
        warnings = validation.warnings
        names = related_names(warnings)
        people = dict(Volunteer.objects.filter(
            pk__in={w.volunteer_id for w in warnings}
        ).values_list("pk", "user__name"))
        groups = {category: [] for category in Category}
        for warning in warnings:
            groups[warning.category].append({
                "name": people[warning.volunteer_id],
                "assignments": list(self.items(warning, names, visible_ids)),
                "comparison": warning.comparison,
            })
        return [(key.value, LABELS[key], rows) for key, rows in groups.items()]

    # US-504, US-505, US-601 — Resolve the current occupant before following a warning link that
    # may predate a replacement.
    def detail(self, visible_ids, task_id, who):
        task = MannedActivityTask.objects.select_related("activity").prefetch_related(
            "assignments__volunteer__user"
        ).filter(pk=task_id).first()
        if not task:
            return
        person = next((row["volunteer"] for row in task.occupants if row["volunteer"].pk == who), None)
        if not person:
            return
        # An outside assignment may have additional issues unrelated to this
        # review. Explain them here without adding them to the scoped counts.
        validation = self.validation
        if task.activity_id not in self.activity_ids:
            validation = PlanningSnapshot.load([who]).validate()
        warnings = validation.for_assignment(who, task_id).warnings
        names = related_names(warnings)
        issues = []
        for warning in sorted(warnings, key=lambda w: list(Category).index(w.category)):
            issues.append({
                "title": HEADINGS[warning.category],
                "text": explain(warning, names, task_id, linked=True),
                "related": list(self.items(warning, names, visible_ids, exclude=task_id)),
            })
        return {"person": person, "task": task, "issues": issues,
                "location": self.location(task.activity_id, visible_ids)}


HEADINGS = {
    **LABELS,
    Category.UNAVAILABLE: "Niet beschikbaar",
    Category.DUPLICATE: "Dubbele toewijzing",
}


# US-503, US-504, US-505, US-601 — Build the return URL incrementally so leaving a detail
# restores the focused activity and expanded category.
def show_results(query, context, activities, visible):
    check = context["check"]
    validation = check.validation
    results = context["review_url"] + "&check=1"
    if "focus_activity" in query:
        activity = next((a for a in activities if str(a.pk) == query["focus_activity"]), None)
        if activity:
            context["focus_activity"] = activity
            validation = validation.for_activities([activity.pk])
            results += f"&focus_activity={activity.pk}"
        else:
            context["changed"] = True
    context.update(results_url=results, result_count=len(validation.warnings))
    category = query.get("category")
    if category in LABELS:
        context["expanded"] = category
        results += "&category=" + category
    if "warning_task" in query:
        ids = [query.get(field, "") for field in ("warning_task", "who")]
        if all(v.isascii() and v.isdecimal() and len(v) <= 18 for v in ids):
            detail = check.detail(visible, *map(int, ids))
            if detail:
                context.update(detail=detail, origin=results)
                return
        context["changed"] = True
    context["categories"] = check.categories(visible, validation)


# US-503, US-504, US-505, US-601 — Annotate the prefetched objects used by the templates and
# report capture. Vacancies are independent of warning counts.
def check_activities(activities):
    """Read entire workloads for participants, then restrict by occurrence identity."""
    ids = {activity.pk for activity in activities}
    participants = {link.volunteer_id for activity in activities for task in activity.tasks.all()
                    for link in task.assignments.all()}
    validation = PlanningSnapshot.load(participants).validate().for_activities(ids)
    # A shared issue can touch several tasks in one occurrence. Index its
    # position once per occurrence/task without adding their badge counts.
    by_activity = defaultdict(set)
    by_task = defaultdict(set)
    by_assignment = Counter()
    for index, warning in enumerate(validation.warnings):
        for item in warning.assignments:
            by_activity[item.task.activity_id].add(index)
            by_task[item.task.task_id].add(index)
            by_assignment[item.volunteer_id, item.task.task_id] += 1
    for activity in activities:
        activity.warning_count = len(by_activity[activity.pk])
        for task in activity.tasks.all():
            task.warning_count = len(by_task[task.pk])
            task.review_occupants = task.occupants
            for row in task.review_occupants:
                row["warning_count"] = by_assignment[row["volunteer"].pk, task.pk]
    return PlanningCheck(validation, ids, sum(a.total_unfilled for a in activities), timezone.now())
