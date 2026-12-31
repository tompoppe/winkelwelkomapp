"""UX-307 review state is carried by links, local to one Planning visit."""
from calendar import monthrange
from datetime import date
from urllib.parse import urlencode

from django.db import transaction
from django.utils import timezone
from django.utils.formats import date_format

from .checks import check_activities, show_results
from .monthly import assigned_days


# US-107, US-307, US-603, US-604 — Use the month input's ISO value for links across profile and
# planning tabs.
def month_key(day):
    return day.isoformat()[:7]


# US-107, US-307, US-603, US-604 — Carry navigation across year boundaries and omit links beyond
# the supported calendar.
def adjacent(month, step):
    year, index = divmod(month.year * 12 + month.month - 1 + step, 12)
    return month_key(date(year, index + 1, 1)) if 1 <= year <= 9999 else None


# US-307, US-603, US-604 — In the current month start at today's first occurrence or the next
# available one. Fall back to the last row after the final start.
def initial_position(starts, month):
    today = timezone.localdate()
    if month != today.replace(day=1) or not starts:
        return 0
    return next((i for i, start in enumerate(starts) if timezone.localdate(start) >= today),
                len(starts) - 1)


# US-110, US-203, US-604 — A join can match several tasks for one person. Deduplicate occurrences
# before extracting their personal task rows.
def personal_schedule(context, activities):
    """UX-604: one disclosure per scheduled occurrence, regardless of task count."""
    person, month = context["person"], context["month"]
    groups = list(activities.filter(
        tasks__assignments__volunteer=person,
        start__year=month.year, start__month=month.month,
    ).distinct())
    for activity in groups:
        activity.personal_tasks = [
            task for task in activity.tasks.all()
            if any(link.volunteer_id == person.pk for link in task.assignments.all())
        ]
    context.update(
        personal_activities=groups,
        assigned=assigned_days(person, month),
        limit=person.availability.limits.filter(month=month).first(),
        position=initial_position([activity.start for activity in groups], month),
    )


# US-110, US-203, US-307, US-503, US-504, US-505, US-601, US-603, US-604 — Check the selected
# scope before applying display filters. Only visible rows contribute to displayed staffing
# totals.
@transaction.atomic
def review(request, context, activities):
    month = context["month"]
    query = request.GET
    personal = context["section"] == "assignments"
    coordinator = "assist" in request.grants and not context.get("assisting")
    context["manage"] = coordinator and not personal
    scope = query.get("scope", "month") if coordinator else "month"
    state = {"month": month_key(month)}
    if scope == "range":
        state.update(scope=scope, start=query.get("start", ""), end=query.get("end", ""))
    elif scope == "activity":
        state.update(scope=scope, occurrence=query.get("occurrence", ""))
    else:
        scope = "month"
    context["clear_query"] = urlencode(state)
    if query.get("kind"):
        state["kind"] = query["kind"]
    if query.get("open"):
        state["open"] = "1"
    if coordinator and query.get("warnings"):
        state["warnings"] = "1"
    context.update(
        review=state, scope="month" if personal else scope, tab_query=urlencode(state),
        previous=adjacent(month, -1), following=adjacent(month, 1),
        current=month_key(timezone.localdate()),
    )
    # Only the full tab applies the saved filters. Choosing a new personal
    # month discards an earlier single-activity or range scope.
    if personal:
        context["month_query"] = urlencode({
            key: value for key, value in state.items() if key in ("month", "kind", "open", "warnings")
        })
        personal_schedule(context, activities)
        return
    context["review_url"] = request.path + "?" + urlencode(state)
    if coordinator:
        context["choices"] = list(activities.prefetch_related(None).only("pk", "name", "start", "end"))
    # Use copied names, even if a definition has been retired or removed.
    context["kinds"] = dict(activities.order_by("name").values_list("definition_id", "name").distinct())
    if scope == "activity":
        selected = next((item for item in context["choices"] if str(item.pk) == state["occurrence"]), None)
        if not selected:
            context["review_error"] = "Kies een bestaande activiteit."
            return
        start = end = timezone.localdate(selected.start)
        activities = activities.filter(pk=selected.pk)
        interval = " – ".join(date_format(timezone.localtime(t), "DATETIME_FORMAT")
                              for t in (selected.start, selected.end))
        context["scope_label"] = f"{selected.name} · {interval}"
    else:
        start, end = month, month.replace(day=monthrange(month.year, month.month)[1])
        if scope == "range":
            try:
                start, end = date.fromisoformat(state["start"]), date.fromisoformat(state["end"])
            except ValueError:
                context["review_error"] = "Kies een geldige begin- en einddatum."
                return
            if end < start:
                context["review_error"] = "De einddatum moet op of na de begindatum liggen."
                return
        activities = activities.filter(start__date__range=(start, end))
        context["scope_label"] = (f"{start:%d/%m/%Y} – {end:%d/%m/%Y}" if scope == "range"
                                  else date_format(month, "F Y"))

    activities = list(activities)
    if coordinator:
        check = check_activities(activities)
        context["report_query"] = urlencode({"review": context["review_url"], "start": start, "end": end})

    rows = []
    filled = required = vacancies = 0
    target = context.get("person")
    for item in activities:
        if state.get("kind") and str(item.definition_id) != state["kind"]:
            continue
        if state.get("warnings") and not item.warning_count:
            continue
        tasks = item.tasks.all()
        item.vacancies = item.total_unfilled
        if state.get("open") and not item.vacancies:
            continue
        item.filled = sum(task.filled for task in tasks)
        item.required = sum(task.number_of_volunteers for task in tasks)
        item.assigned_to_target = target and any(
            assignment.volunteer_id == target.pk
            for task in tasks for assignment in task.assignments.all()
        )
        filled += item.filled
        required += item.required
        vacancies += item.vacancies
        rows.append(item)
    if coordinator:
        visible = {item.pk for item in rows}
        context["check"] = check
        if context.get("checking"):
            show_results(query, context, activities, visible)
        context["visible_warnings"] = len(check.validation.for_activities(visible).warnings)
    context.update(
        activities=rows, total={"filled": filled, "required": required, "vacancies": vacancies},
        no_matches=bool(activities) and not rows,
        position=initial_position([item.start for item in rows], month) if scope == "month" else 0,
    )
