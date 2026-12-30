"""US-601 Q601-1. Compare detached values, never live ORM objects or just totals."""
from datetime import datetime

from django.core import signing
from django.utils.timezone import localtime

from planning.checks import LABELS
from volunteers.models import Volunteer


def interval(name, start, end):
    return {"name": name, "start": localtime(start).isoformat(), "end": localtime(end).isoformat()}


def capture(start, end, activities, check, categories):
    """Copy the checked schedule and its separate validation context inside the read."""
    schedule = {}
    for activity in activities:
        tasks = {}
        for task in activity.tasks.all():
            tasks[str(task.pk)] = {
                "name": task.name, "required": task.number_of_volunteers, "open": task.unfilled,
                "people": {str(row["volunteer"].pk): row["volunteer"].user.name
                           for row in task.review_occupants},
            }
        schedule[str(activity.pk)] = {
            **interval(activity.name, activity.start, activity.end), "tasks": tasks,
        }

    warnings = {}
    for key, _, issues in categories:
        warnings[key] = []
        for issue in issues:
            rows = issue["assignments"]
            comparison = issue["comparison"]
            warnings[key].append({
                "who": str(rows[0]["who"]), "name": issue["name"],
                "limit": [comparison.assigned, comparison.maximum] if comparison else None,
                "assignments": [
                    {**interval(row["activity"], row["slot"].start, row["slot"].end),
                     "activity_id": row["slot"].activity_id, "task_id": row["slot"].task_id,
                     "task": row["task"]} for row in rows
                ],
            })
    return {
        "period": [start.isoformat(), end.isoformat()], "completed": check.completed.isoformat(),
        "schedule": schedule, "warnings": warnings, "open": check.vacancies,
    }


def review_salt(request):
    # Separate browser sessions, with one signed baseline per form and no archive.
    return f"report.review.v1:{request.user.pk}:{request.session.session_key}"


def previous_review(request, start, end):
    try:
        previous = signing.loads(request.POST.get("baseline", ""), salt=review_salt(request))
    except signing.BadSignature:
        return None
    if previous["period"] == [start.isoformat(), end.isoformat()]:
        return previous


def label(item):
    start, end = (datetime.fromisoformat(item[key]) for key in ("start", "end"))
    finish = end.strftime("%H:%M" if end.date() == start.date() else "%d/%m/%Y %H:%M")
    return f'{item["name"]} · {start:%d/%m/%Y %H:%M}–{finish}'


def totals(review):
    warnings = review["warnings"]
    return {
        "Activiteiten": len(review["schedule"]), "Openstaande plaatsen": review["open"],
        **{title: len(warnings[key]) for key, title in LABELS.items()},
        "Totaal unieke waarschuwingen": sum(map(len, warnings.values())),
    }


def active_volunteers(previous):
    # Q-022 also covers people removed from the review period before anonymisation.
    ids = {who for activity in previous["schedule"].values()
           for task in activity["tasks"].values() for who in task["people"]}
    return {str(pk) for pk in Volunteer.objects.filter(
        pk__in=ids, user__is_active=True
    ).values_list("pk", flat=True)}


def task_text(activity, task, active=None):
    names = [name if active is None or who in active else "Anoniem"
             for who, name in task["people"].items()]
    return (f'{label(activity)} · {task["name"]} · {", ".join(names) or "Geen toewijzingen"}'
            f' · {len(names)}/{task["required"]} ingepland · {task["open"]} open')


def warning_text(issue, active=None):
    name = issue["name"] if active is None or issue["who"] in active else "Anoniem"
    if issue["limit"]:
        assigned, maximum = issue["limit"]
        name += f" · {assigned} van {maximum} werkdagen"
    return name + " · " + " / ".join(
        f'{label(row)} · {row["task"]}' for row in issue["assignments"]
    )


def changes(previous, current):
    active = active_volunteers(previous)
    old, new = previous["schedule"], current["schedule"]
    for key in dict.fromkeys([*old, *new]):
        before, after = old.get(key), new.get(key)
        if before == after:
            continue
        if not before or not after:
            activity = after or before
            text = [task_text(activity, task, None if after else active)
                    for task in activity["tasks"].values()] or [label(activity)]
            yield ("Activiteit toegevoegd" if after else "Activiteit verwijderd",
                   [] if after else text, text if after else [])
            continue
        if any(before[k] != after[k] for k in ("name", "start", "end")):
            yield ("Activiteit gewijzigd",
                   [task_text(before, task, active) for task in before["tasks"].values()] or [label(before)],
                   [task_text(after, task) for task in after["tasks"].values()] or [label(after)])
        left, right = before["tasks"], after["tasks"]
        for task_id in dict.fromkeys([*left, *right]):
            a, b = left.get(task_id), right.get(task_id)
            if a == b:
                continue
            if not a or not b:
                title = "Taak toegevoegd" if b else "Taak verwijderd"
            elif a["people"] != b["people"]:
                removed = a["people"].keys() - b["people"].keys()
                added = b["people"].keys() - a["people"].keys()
                if removed and added:
                    title = "Vrijwilliger vervangen"
                elif removed or added:
                    title = "Toewijzing verwijderd" if removed else "Toewijzing toegevoegd"
                else:
                    title = "Naam vrijwilliger gewijzigd"
            else:
                title = "Taak of vereiste bezetting gewijzigd"
            yield (title, [task_text(before, a, active)] if a else [],
                   [task_text(after, b)] if b else [])

    for key, title in LABELS.items():
        first, last = previous["warnings"][key], current["warnings"][key]
        for issue in first:
            if issue not in last:
                yield f"Waarschuwing vervallen · {title}", [warning_text(issue, active)], []
        for issue in last:
            if issue not in first:
                yield f"Nieuwe waarschuwing · {title}", [], [warning_text(issue)]


def compare(previous, current):
    differences = list(changes(previous, current))
    if not differences:
        # Only the successful final read may supply the next increment's document.
        return {"checked_schedule": {key: current[key] for key in ("period", "completed", "schedule")}}
    first, last = totals(previous), totals(current)
    return {
        "changes": differences,
        "previous_time": datetime.fromisoformat(previous["completed"]),
        "comparison": [(key, value, last[key], f"{last[key] - value:+d}" if last[key] != value else "")
                       for key, value in first.items()],
    }
