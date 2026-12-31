"""US-501/502: eligibility, projected choices and atomic assignment changes."""
from django.core.exceptions import ValidationError
from django.db import transaction
from django.utils.formats import date_format
from django.utils.timezone import localtime

from activities.models import MannedActivityTask
from validation.planning import Category, PlanningSnapshot, ScheduledTask
from volunteers.models import Eligibility, Volunteer
from .models import Assignment

INELIGIBLE = "Deze vrijwilliger komt niet meer in aanmerking voor deze taak."
FULL = "Deze taak is al volledig bezet."
DUPLICATE = "Deze vrijwilliger is al aan deze taak toegewezen."
STALE = "De planning is gewijzigd. Controleer de huidige toewijzingen."


# US-201, US-501, US-502 — Intersect current volunteers with the eligibility links for the copied
# task's original definition.
def eligible(task):
    # Query retained foreign keys directly. The original definition may be gone.
    matches = Eligibility.objects.filter(task_id=task.definition_id).values("volunteer_id")
    return Volunteer.current().filter(pk__in=matches).order_by("user__name_key", "pk")


# US-501, US-502, US-504, US-505 — Compare each candidate against the same saved schedule. Show
# only projected warnings involving the proposed task.
def candidate_list(task, occupants):
    people = list(eligible(task).exclude(pk__in=occupants))
    if not people:
        return []
    slot = ScheduledTask.from_task(task)
    month = slot.day.replace(day=1)
    snapshot = PlanningSnapshot.load(person.pk for person in people)
    candidates = []
    for person in people:
        current = snapshot.workload(person.pk)
        # All six rules are per person. Removing a different occupant cannot
        # affect this candidate's warnings, including on a full task.
        projected = snapshot.project(slot, incoming=person.pk).workload(person.pk)
        warnings = [w for w in projected.warnings()
                    if any(a.task.task_id == task.pk for a in w.assignments)]
        candidates.append({
            "person": person, "available": slot.day in current.available,
            "days": current.assigned_days(month), "maximum": current.limits.get(month),
            "projected": projected.assigned_days(month), "warnings": warnings,
        })
    names = related_names(w for candidate in candidates for w in candidate["warnings"])
    for candidate in candidates:
        candidate["warnings"] = [explain(w, names, task.pk) for w in candidate["warnings"]]
    return candidates


# US-501, US-502, US-504, US-505, US-601 — Resolve copied labels in bulk, including tasks outside
# the visible period.
def related_names(warnings):
    ids = {a.task.task_id for w in warnings for a in w.assignments}
    return {pk: (activity, task) for pk, activity, task in
            MannedActivityTask.objects.filter(pk__in=ids).values_list("pk", "activity__name", "name")}


# US-501, US-502, US-504, US-505, US-601 — Candidate cards need inline context. Detail pages link
# related assignments separately and can show the precise overlap.
def explain(warning, names, current_task=None, *, linked=False):
    first = warning.assignments[0].task
    if warning.category == Category.UNAVAILABLE:
        return f"Niet beschikbaar op {first.day:%d/%m/%Y}."
    if warning.category == Category.MONTHLY_MAXIMUM:
        comparison = warning.comparison
        return (f"Maandmaximum overschreden in {date_format(first.day, 'F Y')} "
                f"({comparison.assigned} van {comparison.maximum} werkdagen).")
    if warning.category == Category.DUPLICATE:
        return ("Dubbele toewijzing voor " + names[first.task_id][1] +
                ". Voor de bezetting en de planningscontrole telt deze toewijzing slechts één keer mee.")
    if linked and warning.category == Category.OVERLAP:
        start = localtime(max(a.task.start for a in warning.assignments))
        end = localtime(min(a.task.end for a in warning.assignments))
        return (f"De activiteiten overlappen van {start:%d/%m/%Y %H:%M} "
                f"tot {end:%d/%m/%Y %H:%M}.")
    if linked:
        return {
            Category.MULTIPLE_TASKS: "Ook ingepland voor andere taken tijdens deze activiteit.",
            Category.SAME_DAY: f"Ook ingepland op {first.day:%d/%m/%Y} voor de volgende opdrachten.",
        }[warning.category]
    label = {
        Category.MULTIPLE_TASKS: "Meerdere taken in dezelfde activiteit",
        Category.SAME_DAY: "Meerdere opdrachten op dezelfde dag",
        Category.OVERLAP: "Overlappende activiteiten",
    }[warning.category]
    related = []
    for assignment in warning.assignments:
        slot = assignment.task
        if slot.task_id == current_task:
            continue
        activity, task = names[slot.task_id]
        interval = " – ".join(date_format(localtime(value), "DATETIME_FORMAT") for value in (slot.start, slot.end))
        related.append(f"{activity} ({task}) · {interval}")
    return label + ": " + ", ".join(related) + "."


# US-501, US-502 — Missing outgoing means addition and missing incoming means removal. Only
# eligibility, occupancy and capacity block the change here.
@transaction.atomic
def apply_change(task, outgoing, incoming):
    """Called under the Coordinator write transaction with a freshly read task."""
    links = task.assignments.all()
    occupied = set(links.values_list("volunteer_id", flat=True))
    if outgoing is not None and outgoing not in occupied:
        raise ValidationError(STALE)
    if incoming is not None:
        if incoming in occupied:
            raise ValidationError(DUPLICATE)
        if not eligible(task).filter(pk=incoming).exists():
            raise ValidationError(INELIGIBLE)
        if len(occupied - {outgoing}) >= task.number_of_volunteers:
            raise ValidationError(FULL)
    if outgoing is None:
        Assignment.objects.create(task=task, volunteer_id=incoming)
    elif incoming is None:
        links.filter(volunteer_id=outgoing).delete()
    else:
        # Keep one occupied row throughout the swap, even at full staffing.
        previous = links.filter(volunteer_id=outgoing).order_by("pk")
        link = previous.first()
        previous.exclude(pk=link.pk).delete()
        link.volunteer_id = incoming
        link.save(update_fields=["volunteer"])
