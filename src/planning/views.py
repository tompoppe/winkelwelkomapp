"""Coordinator-only assignment selection and confirmation (UX-501/502)."""
from urllib.parse import parse_qs, urlsplit

from django.contrib import messages
from django.core.exceptions import ValidationError
from django.core.signing import Signer
from django.db import DatabaseError, transaction
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.template.loader import render_to_string

from activities.models import MannedActivityTask
from activities.views import coordinator
from validation.planning import PlanningSnapshot, ScheduledTask
from volunteers.models import Volunteer
from .assignments import STALE, apply_change, candidate_list, eligible, explain, related_names

TITLES = {"assign": "Vrijwilliger toewijzen", "remove": "Toewijzing verwijderen",
          "replace": "Vrijwilliger vervangen"}


# US-501, US-502 — Bind the reviewed operation to the coordinator and every outgoing row. The
# incoming choice is validated at submission.
def confirmation(request, task, operation, outgoing, occupant):
    # Reject a confirmation for a different task, interval or outgoing link.
    return Signer(salt="assignment").sign_object([
        request.user.pk, task.activity_id, task.pk, task.activity.start.isoformat(),
        task.activity.end.isoformat(), operation, outgoing,
        sorted(occupant["ids"]) if occupant else [],
    ])


# US-501, US-502 — Return the same navigation target to the asynchronous editor and a normal form
# submission.
def finish(request, url):
    if request.headers.get("Accept") == "application/json":
        return JsonResponse({"location": url})
    return redirect(url)


# US-501, US-502, US-504, US-505 — Reload affected workloads after the write so the receipt
# covers both sides of a swap and any remaining warnings.
def saved_summary(task, incoming, outgoing):
    ids = {pk for pk in (incoming, outgoing) if pk is not None}
    people = Volunteer.objects.select_related("user").in_bulk(ids)
    month = ScheduledTask.from_task(task).day.replace(day=1)
    snapshot = PlanningSnapshot.load(ids)
    result = snapshot.validate()
    names = related_names(result.warnings)
    changes = []
    for pk in (outgoing, incoming):
        if pk is None:
            continue
        workload = snapshot.workload(pk)
        warnings = [explain(w, names) for w in result.warnings if w.volunteer_id == pk and any(
            a.task.day.replace(day=1) == month for a in w.assignments
        )]
        changes.append({"name": people[pk].user.name, "days": workload.assigned_days(month),
                        "maximum": workload.limits.get(month), "warnings": warnings})
    return render_to_string("planning/saved.html", {
        "task": task, "incoming": people.get(incoming), "outgoing": people.get(outgoing),
        "month": month, "changes": changes,
    })


# US-501, US-502 — Catch database failures outside the savepoint so a failed summary also rolls
# back the change.
@coordinator(write=True)
def edit(request, pk, task_id, operation, outgoing=None):
    try:
        # Keep the read, recheck, write and resulting figures consistent.
        with transaction.atomic():
            return assignment_page(request, pk, task_id, operation, outgoing)
    except DatabaseError:
        failure = "De toewijzingen zijn niet beschikbaar."
        if request.method == "POST":
            failure = ("Vervangen is niet gelukt. De oorspronkelijke toewijzing is behouden."
                       if operation == "replace" else "Opslaan is niet gelukt. Er is niets gewijzigd.")
        if request.headers.get("Accept") == "application/json":
            return JsonResponse({"error": failure}, status=503)
        return render(request, "planning/edit.html", {"failure": failure}, status=503)


# US-501, US-502, US-505 — Rebuild the confirmation from current rows. Cancellation can return to
# a warning, while a successful edit returns to a fresh review.
def assignment_page(request, pk, task_id, operation, outgoing):
    task = MannedActivityTask.objects.select_related("activity").prefetch_related(
        "assignments__volunteer__user"
    ).filter(pk=task_id, activity_id=pk).first()
    fallback = "/personal/planning/" if "personal" in request.grants else "/planning/"
    if not task:
        return render(request, "planning/edit.html", {"failure": STALE}, status=404)
    slot = ScheduledTask.from_task(task)
    back = (request.review_url or f"{fallback}?month={slot.day:%Y-%m}") + "#return"
    cancel = back
    origin = parse_qs(urlsplit(request.review_url).query)
    if outgoing and "check" in origin:
        cancel = f"{request.review_url}&warning_task={task.pk}&who={outgoing}"
    occupants = {row["volunteer"].pk: row for row in task.occupants}
    occupant = occupants.get(outgoing)
    if outgoing is not None and not occupant:
        messages.error(request, STALE)
        return finish(request, back)
    token = confirmation(request, task, operation, outgoing, occupant)
    context = {
        "task": task, "activity": task.activity, "back": cancel, "from_warning": cancel != back, "operation": operation,
        "title": TITLES[operation], "occupants": occupants.values(), "outgoing": occupant,
        "confirmation": token, "month": slot.day.replace(day=1),
    }
    if request.method == "POST":
        choice = request.POST.get("volunteer", "")
        incoming = None
        try:
            if request.POST.get("confirmation") != token:
                raise ValidationError(STALE)
            if operation != "remove":
                if not choice.isascii() or not choice.isdecimal() or len(choice) > 18:
                    raise ValidationError("Kies een vrijwilliger.")
                incoming = int(choice)
            if request.POST.get("confirm") != operation:
                raise ValidationError("Bevestig de wijziging.")
            apply_change(task, outgoing, incoming)
        except ValidationError as error:
            context["error"] = error.messages[0]
            if request.headers.get("Accept") == "application/json":
                messages.error(request, context["error"])
                return finish(request, request.get_full_path())
        else:
            task.refresh_from_db()
            summary = saved_summary(task, incoming, outgoing)
            messages.success(request, summary, extra_tags=f"assignment-{request.user.pk}")
            return finish(request, back)

    if operation != "remove":
        if operation == "assign" and not task.unfilled:
            context["full"] = True
        else:
            context["candidates"] = candidate_list(task, occupants)
            if not context["candidates"]:
                context["all_assigned"] = eligible(task).exists()
    return render(request, "planning/edit.html", context)
