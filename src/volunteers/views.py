from calendar import monthrange

from django.contrib import messages
from django.db import DatabaseError, transaction
from django.db.models import Exists, OuterRef
from django.http import Http404, JsonResponse, HttpResponseNotAllowed
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils import timezone
from django.utils.formats import date_format
from django.utils.html import format_html, format_html_join

from accounts.access import protected
from accounts.copy import ROLES
from accounts.models import User, identity
from accounts.roles import PROFILES
from activities.models import ActivityTaskDefinition
from activities.services import schedule
from planning.monthly import assigned_days
from planning.overview import adjacent, review
from validation.monthly import MonthlyComparison
from .forms import FORMS, SAVED, PeriodForm, limit_signer
from .models import Volunteer, VolunteerAvailabilityList


# US-107 — Return keyboard focus to the specific profile link in a multi-role directory entry.
def focus_key(role, pk):
    # Preserve existing Volunteer return links. Profile tables can share a PK.
    return str(pk) if role == "Volunteer" else f"{role.lower()}-{pk}"


# US-107, US-110 — List each account once and use current memberships to decide which profile
# links to expose.
@protected("directory")
def directory(request):
    query = request.GET.get("q", "")
    # Q-019: keep accounts searchable even when none of their roles remain.
    memberships = User.groups.through.objects.filter(user_id=OuterRef("pk"))
    people = User.objects.filter(
        is_active=True, name_key__contains=identity(query),
    ).exclude(pk=request.user.pk).order_by("name_key").values(
        "name", "volunteer", "coordinator", "administrator",
        **{f"has_{role}": Exists(memberships.filter(group__name=role)) for role in PROFILES},
    )
    for person in people:
        person["profiles"] = []
        for role in PROFILES:
            pk = person[role.lower()]
            if pk is not None and person[f"has_{role}"]:
                route = "other" if role == "Volunteer" else role.lower()
                person["profiles"].append({
                    "label": ROLES[role], "url": reverse(route, args=[pk]),
                    "focus": focus_key(role, pk),
                })
    return render(request, "directory.html", {
        "people": people, "q": query, "focus": request.GET.get("focus"),
    })


# US-107, US-110, US-202, US-203, US-307, US-503, US-504, US-505, US-603, US-604 — Prefer
# submitted values so validation errors stay on the selected month. Default to the local month on
# initial navigation.
def select_period(request, context):
    if request.method == "POST":
        data = request.POST
    elif "month" in request.GET:
        data = request.GET
    else:
        data = {"month": timezone.localdate().strftime("%Y-%m")}
    period = context["period"] = PeriodForm(data)
    if period.is_valid():
        context["month"] = period.cleaned_data["month"]
        return context["month"]


# US-106, US-107, US-110, US-202, US-203, US-403 — Load counts and maxima independently so one
# failed read leaves the other value visible.
def load_month(person, context):
    month = context["month"]
    try:
        limit = person.availability.limits.filter(month=month).first()
        context["limit"] = limit
    except (DatabaseError, VolunteerAvailabilityList.DoesNotExist):
        context["limit_failed"] = True
        limit = None
    if context["show_comparison"]:
        try:
            count = assigned_days(person, month)
            context["assigned"] = count
        except DatabaseError:
            context["count_failed"] = True
        else:
            if limit is not None:
                context["comparison"] = MonthlyComparison(count, limit.days)


# US-107, US-110, US-203 — Resolve another user's current profile. Assistance starts through a
# separate route and comparison data requires scheduling access.
@protected("directory")
def profile(request, pk, role="Volunteer"):
    """US-106/107: an unavailable field is different from an empty value."""
    context = {
        "q": request.GET.get("q", ""),
        "focus": focus_key(role, pk), "label": ROLES[role],
        "volunteer": role == "Volunteer",
    }
    model = PROFILES[role]
    try:
        person = model.objects.select_related("user").exclude(user=request.user).get(
            pk=pk, user__is_active=True, user__groups__name=role,
        )
    except model.DoesNotExist:
        return render(request, "profile.html", context, status=404)
    except DatabaseError:
        return render(request, "profile.html", context, status=503)
    context["person"] = person
    if role != "Volunteer":
        return render(request, "profile.html", context)
    context["can_assist"] = (
        "assist" in request.grants and Volunteer.current().filter(pk=pk).exists()
    )
    context.update(
        profile_panel=True, readonly=True, show_comparison="schedule" in request.grants,
        section="tasks" if request.GET.get("tab") == "tasks" else "availability",
    )
    month = select_period(request, context)
    if context["section"] == "tasks":
        try:
            selected = set(person.tasks.all().filter(retired=False).values_list("pk", flat=True))
            choices = list(ActivityTaskDefinition.objects.filter(retired=False))
            context.update(choices=choices, selected=selected)
        except DatabaseError:
            context["tasks_failed"] = True
    elif month:
        load_month(person, context)
        # Q-020 grants read-only access to the displayed month. Never send
        # editor baselines or availability from other months to this page.
        last = month.replace(day=monthrange(month.year, month.month)[1])
        context.update(previous=adjacent(month, -1), following=adjacent(month, 1),
                       today=timezone.localdate(),
                       days=[month.replace(day=i) for i in range(1, last.day + 1)])
        try:
            context["available"] = set(person.availability.dates.filter(
                date__range=(month, last)
            ).values_list("date", flat=True))
        except (DatabaseError, VolunteerAvailabilityList.DoesNotExist):
            context["dates_failed"] = True
    return render(request, "profile.html", context)


# US-110, US-201, US-202, US-401, US-402, US-403 — Apply validated changes within the caller's
# transaction. Calendar saves reuse the single-month operations and return one combined receipt.
def update(person, section, data):
    # US-110 AC-04/05: update current values only. Keep unresolved task identities.
    if section == "tasks":
        selected = data["tasks"]
        person.tasks.remove(*person.tasks.filter(retired=False).exclude(pk__in=selected))
        person.tasks.add(*selected)
    elif section == "availability":
        dates = person.availability.dates
        dates.filter(date__in=data["removed"]).delete()
        for day in data["added"]:
            dates.get_or_create(date=day)
        changes = []
        for label, days in (("Toegevoegd", data["added"]), ("Ingetrokken", data["removed"])):
            if days:
                changes.append((label, ", ".join(date_format(day, "DATE_FORMAT") for day in sorted(days))))
        for month, days in sorted(data["changes"].items()):
            action = "remove" if days is None else "limits"
            update(person, action, {"month": month, "days": days})
            label = "Maandlimiet " + date_format(month, "F Y")
            value = "verwijderd" if days is None else f"{days} werkdag" + ("" if days == 1 else "en")
            changes.append((label, value))
        return format_html(
            "Beschikbaarheid opgeslagen voor {}.<ul class='mb-0'>{}</ul>",
            person.user.name, format_html_join("", "<li>{}: {}.</li>", changes),
        )
    elif section == "remove":
        person.availability.limits.filter(month=data["month"]).delete()
    else:
        person.availability.limits.update_or_create(
            month=data["month"], defaults={"days": data["days"]},
        )
    return SAVED[section].format(
        name=person.user.name,
        month=date_format(data["month"], "F Y") if "month" in data else "",
    )


# US-106, US-110, US-201, US-202, US-203, US-401, US-402, US-403 — A month fragment refreshes the
# comparison and signed limit without replacing the cross-month draft. JSON saves return the
# destination for a fresh read.
def edit(request, context):
    person, section = context["person"], context["section"]
    post = request.POST if request.method == "POST" else None
    initial = {}
    destination = request.get_full_path()
    if section == "tasks":
        initial["tasks"] = list(person.tasks.all().filter(retired=False))
    elif section == "limits":
        month = select_period(request, context)
        if not month:
            return render(request, "work.html", context)
        destination = f"{request.path}?month={month.isoformat()[:7]}"
        limits = context["limits"] = list(person.availability.limits.order_by("month"))
        saved = context["limit"] = next((item for item in limits if item.month == month), None)
        if saved:
            initial["days"] = saved.days
        if post is not None and post.get("action") == "remove":
            if saved:
                messages.success(request, update(person, "remove", {"month": month}))
            return redirect(destination)

    if section == "availability":
        month = context.setdefault("month", timezone.localdate().replace(day=1))
        initial["month"] = month.isoformat()[:7]
        context["today"] = timezone.localdate()
        # A committed request can lose its response. Scope any pending
        # confirmation to this actor, assistance route and Volunteer.
        context["availability_tag"] = f"availability-{request.user.pk}-{person.pk}-{request.path}"
        if post is None:
            context["show_comparison"] = "schedule" in request.grants
            load_month(person, context)
            saved = context.get("limit")
            context["limit_token"] = limit_signer(person).sign_object(
                [month.isoformat(), saved.days if saved else None]
            )
            if request.GET.get("fragment") == "limit":
                return render(request, "profile_limit.html", context)
    options = {"volunteer": person} if section in ("tasks", "availability") else {}
    form = context["form"] = FORMS[section](post, initial=initial, **options)
    if form.is_valid():
        if section == "limits":
            form.cleaned_data["month"] = month
        if section == "availability":
            destination = f"{request.path}?month={form.cleaned_data['month'].isoformat()[:7]}"
        messages.success(request, update(person, section, form.cleaned_data),
                         extra_tags=context.get("availability_tag", ""))
        if section == "availability" and request.headers.get("Accept") == "application/json":
            return JsonResponse({"location": destination})
        return redirect(destination)
    if section == "availability" and form.errors and request.headers.get("Accept") == "application/json":
        return JsonResponse({
            "error": next(iter(form.errors.values()))[0], "today": context["today"].isoformat(),
        }, status=400)
    if section == "tasks" and form.errors:
        context["invalid_tasks"] = True
    return render(request, "work.html", context)


# US-106, US-110, US-201, US-202, US-203, US-401, US-402, US-403, US-603, US-604 — Choose the
# required grant from the route before resolving a profile. Only editor sections accept writes.
@protected(write=True)
def work(request, section, pk=None):
    # US-110: the target lives in the URL, never in the actor's session.
    denied = {"return_directory": pk is not None}
    if ("assist" if pk is not None else "personal") not in request.grants:
        return render(request, "denied.html", denied, status=403)
    try:
        target = {"pk": pk} if pk is not None else {"user": request.user}
        person = Volunteer.current().get(**target)
    except Volunteer.DoesNotExist:
        return render(request, "denied.html", denied, status=404)
    except DatabaseError:
        return render(request, "profile.html", {"unavailable": True}, status=503)
    context = {"person": person, "assisting": pk is not None, "section": section}
    context["profile_panel"] = section in ("tasks", "availability")
    if section in ("tasks", "availability") and "month" in request.GET:
        period = PeriodForm(request.GET)
        if period.is_valid():
            context["month"] = period.cleaned_data["month"]
    if section in FORMS:
        try:
            with transaction.atomic():
                return edit(request, context)
        except (DatabaseError, VolunteerAvailabilityList.DoesNotExist, OverflowError):
            context.pop("form", None)
            context["unavailable"] = True
            return render(request, "work.html", context, status=503)
    if section not in ("planning", "assignments"):
        raise Http404
    if request.method != "GET":
        return HttpResponseNotAllowed(["GET"])
    return planning_page(request, context)


# US-203, US-307, US-503, US-504, US-505, US-603, US-604 — Dual-role users start on their own
# assignments. Coordinators without a volunteer profile start on the full schedule.
@protected("schedule")
def planning(request):
    if "personal" in request.grants:
        return work(request, "assignments")
    return planning_page(request, {"section": "planning"})


# US-110, US-203, US-307, US-503, US-504, US-505, US-601, US-603, US-604 — Assistance permits
# consultation only. Review actions require the coordinator's own full planning view.
def planning_page(request, context):
    checking = "check" in request.GET
    if checking and (context["section"] != "planning" or context.get("assisting")
                     or "assist" not in request.grants):
        return render(request, "denied.html", status=403)
    context["checking"] = checking
    if "person" in context:
        context["personal_tab"] = (
            f"Planning van {context['person'].user.name}" if context["assisting"] else "Mijn planning"
        )
    month = select_period(request, context)
    if not month:
        return render(request, "work.html", context)
    try:
        review(request, context, schedule())
        if context["manage"]:
            context["assignment_tag"] = f"assignment-{request.user.pk}"
    except (DatabaseError, VolunteerAvailabilityList.DoesNotExist):
        context.pop("check", None)
        context["planning_failed"] = True
        return render(request, "work.html", context, status=503)
    if context.get("detail"):
        return render(request, "planning/warnings.html", context)
    if checking and context.get("check"):
        return render(request, "planning/results.html", context)
    return render(request, "work.html", context)
