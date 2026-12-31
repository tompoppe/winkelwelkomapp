from contextlib import nullcontext
from functools import wraps
from urllib.parse import urlencode, urlsplit

from django.contrib import messages
from django.core.exceptions import ValidationError
from django.db import DatabaseError, transaction
from django.db.models import Q
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils.timezone import localtime

from accounts.access import protected
from accounts.roles import roles
from .forms import CreateForm, ERRORS, MoveForm, SAVED, StaffingForm
from .models import Activity, ActivityDefinition
from .services import change_staffing, configuration, create_batch, schedule


# US-301, US-302, US-303, US-304, US-305, US-306, US-307, US-308, US-501, US-502, US-601, US-602 —
# Restrict activity, assignment and report management to coordinators even on direct requests.
def coordinator(*, write=False, deleting=False):
    """US-301–308: check the acting role even on direct requests to Planning."""
    # US-301, US-302, US-303, US-304, US-305, US-306, US-307, US-308, US-501, US-502, US-601,
    # US-602 — Apply the scheduling grant first, then restrict management operations to
    # coordinators.
    def decorate(view):
        # US-301, US-302, US-303, US-304, US-305, US-306, US-307, US-308, US-501, US-502, US-601,
        # US-602 — Validate the return path and isolate failed writes before rendering recovery
        # options.
        @protected("schedule", write=write)
        @wraps(view)
        def checked(request, **kwargs):
            if "Coordinator" not in roles(request.user):
                return render(request, "denied.html", status=403)
            # Carry the originating overview through create, edit and delete.
            origin = request.GET.get("review", "")
            base = origin.partition("?")[0]
            if base in ("/planning/", "/personal/planning/") and "?" in origin:
                request.review_url = base + "?" + urlsplit(origin).query
                request.review_suffix = "?" + urlencode({"review": request.review_url})
            else:
                request.review_url = request.review_suffix = ""
            try:
                # A savepoint rolls back the full operation before rendering errors.
                with transaction.atomic() if request.method == "POST" else nullcontext():
                    return view(request, **kwargs)
            except Activity.DoesNotExist:
                messages.error(request, SAVED["gone"])
                return back_to_planning(request)
            except DatabaseError:
                return render(request, "activities/error.html", {
                    "deleting": deleting and request.method == "POST",
                }, status=503)
        return checked
    return decorate


# US-301, US-307, US-308 — Prefer the saved review so the browser can restore expanded rows.
# Direct visits fall back to an anchor.
def back_to_planning(request, anchor="planning"):
    if request.review_url:
        return redirect(request.review_url + "#return")
    return redirect(reverse("planning") + "#" + anchor)


# US-301, US-303, US-305, US-306 — Preview the selected type before accepting dates. A single
# result opens its detail page while a batch returns to planning.
@coordinator(write=True)
def create(request):
    sources = list(ActivityDefinition.objects.filter(retired=False).order_by("name"))
    context = {"sources": sources}
    selected = request.GET.get("type")
    post = request.POST if request.method == "POST" else None
    template = "activities/create.html"
    if not selected and post is None:
        return render(request, template, context)

    source = next((s for s in sources if str(s.pk) == selected), None)
    try:
        tasks, version = configuration(source)
    except ValidationError:
        # Q-011: even a temporarily broken association must not discard dates.
        context["problem"] = ERRORS["configuration"]
        if post is not None:
            context["retry"] = CreateForm(post, source=source)
        return render(request, template, context)

    form = CreateForm(post, source=source)
    context.update(source=source, tasks=tasks, form=form, preview=version)
    if post is not None and post.get("preview") != version:
        form.add_error(None, ERRORS["changed"])
    elif form.is_valid():
        created = create_batch(source, form.cleaned_data["intervals"], form.cleaned_data["preview"])
        if len(created) == 1:
            messages.success(request, SAVED["create"])
            return redirect(reverse("activity", args=[created[0].pk]) + request.review_suffix)
        messages.success(request, SAVED["batch"])
        return back_to_planning(request, f"activity-{created[0].pk}")
    return render(request, template, context)


# US-302, US-305, US-306 — Display the occurrence's own tasks and current occupancy even if its
# template has changed.
@coordinator()
def detail(request, pk):
    return render(request, "activities/detail.html", {"activity": schedule().get(pk=pk)})


# US-302, US-304 — Convert stored instants back to local form values before editing either
# endpoint.
@coordinator(write=True)
def move(request, pk):
    activity = Activity.objects.get(pk=pk)
    start, end = localtime(activity.start), localtime(activity.end)
    form = MoveForm(request.POST if request.method == "POST" else None, activity=activity, initial={
        "start_date": start.date(), "start_time": start.time(),
        "end_date": end.date(), "end_time": end.time(),
    })
    if form.is_valid():
        # US-304: move the same occurrence. BR-008 derives counts from its new
        # start, so retaining the assignment links also updates monthly totals.
        activity.start, activity.end = form.cleaned_data["interval"]
        activity.save(update_fields=["start", "end"])
        messages.success(request, SAVED["move"])
        return redirect(reverse("activity", args=[pk]) + request.review_suffix)
    return render(request, "activities/edit.html", {"activity": activity, "form": form})


# US-302, US-306 — Resolve the task within the requested occurrence so a mismatched URL cannot
# edit another activity.
@coordinator(write=True)
def staff(request, pk, task_id):
    activity = schedule().get(pk=pk)
    task = next((t for t in activity.tasks.all() if t.pk == task_id), None)
    if task is None:
        return render(request, "denied.html", status=404)
    form = StaffingForm(request.POST if request.method == "POST" else None,
                        initial={"required": task.number_of_volunteers})
    if form.is_valid():
        try:
            change_staffing(task, form.cleaned_data["required"])
        except ValidationError as exc:
            form.below_actual(exc.params["filled"])
        else:
            messages.success(request, SAVED["staff"])
            return redirect(reverse("activity", args=[pk]) + request.review_suffix + f"#task-{task_id}")
    return render(request, "activities/edit.html", {"activity": activity, "form": form, "task": task})


# US-308 — Only an explicit confirmation for this occurrence triggers deletion. Use start time
# and ID to locate the next row.
@coordinator(write=True, deleting=True)
def remove(request, pk):
    activity = Activity.objects.get(pk=pk)
    if request.method == "POST" and request.POST.get("confirm") == str(pk):
        # US-308 / BR-014: cascade only to this occurrence's tasks and links.
        # Reports and shared configuration are outside this deletion tree.
        following = Activity.objects.filter(
            Q(start__gt=activity.start) | Q(start=activity.start, pk__gt=pk)
        )
        activity.delete()
        next_activity = following.first()
        messages.success(request, SAVED["delete"])
        anchor = f"activity-{next_activity.pk}" if next_activity else "planning"
        return back_to_planning(request, anchor)
    return render(request, "activities/delete.html", {"activity": activity})
