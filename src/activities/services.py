"""Epic 3. Management views authorize the Coordinator inside the write transaction."""
from datetime import UTC, datetime

from django.core.exceptions import ValidationError
from django.core.signing import Signer
from django.db import transaction
from django.utils.timezone import get_default_timezone

from .models import Activity, ActivityDefinition, MannedActivityTask


# US-110, US-302, US-306, US-307, US-503, US-504, US-505, US-601, US-603, US-604 — Prefetch the
# copied tasks, placements and display identities for planning, activity management and report
# review.
def schedule():
    # US-302/307: read snapshots without joining possibly deleted definitions.
    return Activity.objects.prefetch_related("tasks__assignments__volunteer__user")


# US-301, US-305, US-306 — The through-table count exposes missing tasks. The signature also
# detects edits that leave the task IDs unchanged.
def configuration(source):
    """US-301/305 and Q-010: never let an inner join hide a dangling link."""
    if source is None or source.retired:
        raise ValidationError("configuration", code="configuration")
    tasks = list(source.tasks.all())
    links = ActivityDefinition.tasks.through.objects.filter(activitydefinition_id=source.pk)
    if not tasks or len(tasks) != links.count() or any(
        task.retired or task.number_of_volunteers < 1 for task in tasks
    ):
        raise ValidationError("configuration", code="configuration")
    # Q-011: bind the reviewed preview to every value that will be copied.
    snapshot = (source.pk, source.name, source.description, [
        (t.pk, t.name, t.definition, t.number_of_volunteers) for t in tasks
    ])
    return tasks, Signer(salt="activity-preview").signature(repr(snapshot))


# US-301, US-303, US-304 — Accept only Belgian wall times that map to exactly one UTC instant.
def local_instant(day, clock):
    """US-303 / Q-012: gaps have no valid round trip, folds have two instants."""
    zone = get_default_timezone()
    wall = datetime.combine(day, clock)
    candidates = {wall.replace(tzinfo=zone, fold=fold).astimezone(UTC) for fold in (0, 1)}
    valid = [t for t in candidates if t.astimezone(zone).replace(tzinfo=None) == wall]
    if len(valid) != 1:
        raise ValidationError("clock", code="clock")
    return valid[0]


# US-301, US-303, US-304 — Compare elapsed time in UTC and exclude the edited occurrence from
# duplicate detection.
def interval(definition_id, first, start_time, last, end_time, current=None):
    # US-303/304: staffing and copied names never participate in uniqueness.
    start, end = local_instant(first, start_time), local_instant(last, end_time)
    if end <= start:
        raise ValidationError("order", code="order")
    if Activity.objects.filter(definition_id=definition_id, start=start, end=end).exclude(
        pk=current
    ).exists():
        raise ValidationError("duplicate", code="duplicate")
    return start, end


# US-301, US-303, US-305, US-306 — All selected dates share a reviewed configuration. Failure on
# any date rolls back the entire batch.
@transaction.atomic
def create_batch(source, intervals, preview):
    # US-301 AC-03: @protected acquires SQLite's IMMEDIATE transaction before
    # form validation. Recheck the preview and retain the DB uniqueness guard.
    source = ActivityDefinition.objects.get(pk=source.pk)
    tasks, version = configuration(source)
    if version != preview:
        raise ValidationError("changed", code="changed")
    created = []
    for start, end in intervals:
        activity = Activity.objects.create(
            definition=source, name=source.name, description=source.description,
            start=start, end=end,
        )
        # US-305: only the server supplies the set. Every date owns its copies.
        MannedActivityTask.objects.bulk_create([
            MannedActivityTask(activity=activity, definition=t, name=t.name,
                               description=t.definition, number_of_volunteers=t.number_of_volunteers)
            for t in tasks
        ])
        created.append(activity)
    return created


# US-302, US-306 — Lowering demand must preserve every existing placement, including volunteers
# who have since lost eligibility.
@transaction.atomic
def change_staffing(task, required):
    # US-306: count live Volunteers even if a preview was fetched earlier.
    if type(required) is not int or required < 1:
        raise ValidationError("positive", code="positive")
    filled = task.assignments.values("volunteer_id").distinct().count()
    if required < filled:
        raise ValidationError("overstaffed", code="overstaffed", params={"filled": filled})
    task.number_of_volunteers = required
    task.save(update_fields=["number_of_volunteers"])
