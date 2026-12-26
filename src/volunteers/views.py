from django.contrib import messages
from django.db import DatabaseError, transaction
from django.http import Http404
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils import timezone
from django.utils.formats import date_format

from accounts.access import protected
from accounts.copy import ROLES
from accounts.models import User, identity
from accounts.roles import PROFILES
from activities.services import schedule
from planning.monthly import assigned_days
from validation.monthly import MonthlyComparison
from .forms import FORMS, SAVED, PeriodForm
from .models import Volunteer, VolunteerAvailabilityList


def focus_key(role, pk):
    # Preserve existing Volunteer return links. Profile tables can share a PK.
    return str(pk) if role == "Volunteer" else f"{role.lower()}-{pk}"


@protected("directory")
def directory(request):
    query = request.GET.get("q", "")
    # Q-008: join the stored profiles, including those without a current role.
    people = User.objects.filter(
        is_active=True, name_key__contains=identity(query),
    ).exclude(pk=request.user.pk).order_by("name_key").values(
        "name", "volunteer", "coordinator", "administrator",
    )
    for person in people:
        person["profiles"] = []
        for role in PROFILES:
            pk = person[role.lower()]
            if pk is not None:
                route = "other" if role == "Volunteer" else role.lower()
                person["profiles"].append({
                    "label": ROLES[role], "url": reverse(route, args=[pk]),
                    "focus": focus_key(role, pk),
                })
    return render(request, "directory.html", {
        "people": people, "q": query, "focus": request.GET.get("focus"),
    })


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


@protected("directory")
def profile(request, pk=None, role="Volunteer"):
    """US-106/107: an unavailable field is different from an empty value."""
    if pk is None and "personal" not in request.grants:
        return render(request, "denied.html", status=403)
    context = {
        "other": pk is not None, "q": request.GET.get("q", ""),
        "focus": focus_key(role, pk), "label": ROLES[role],
        "volunteer": role == "Volunteer",
    }
    model = PROFILES[role]
    try:
        if pk is None:
            person = Volunteer.current().get(user=request.user)
        else:
            person = model.objects.select_related("user").exclude(user=request.user).get(
                pk=pk, user__is_active=True,
            )
    except model.DoesNotExist:
        return render(request, "profile.html", context, status=404)
    except DatabaseError:
        return render(request, "profile.html", context, status=503)
    context["person"] = person
    if role != "Volunteer":
        return render(request, "profile.html", context)
    context["can_assist"] = (
        pk is not None and "assist" in request.grants and Volunteer.current().filter(pk=pk).exists()
    )
    context["show_comparison"] = "schedule" in request.grants
    try:
        context["tasks"] = list(person.tasks.all().filter(retired=False))
    except DatabaseError:
        context["tasks_failed"] = True
    if select_period(request, context):
        load_month(person, context)
    return render(request, "profile.html", context)


def update(person, section, data):
    # US-110 AC-04/05: update current values only. Keep unresolved task identities.
    if section == "tasks":
        selected = data["tasks"]
        person.tasks.remove(*person.tasks.filter(retired=False).exclude(pk__in=selected))
        person.tasks.add(*selected)
    elif section == "availability":
        dates = person.availability.dates
        if data["available"] == "yes":
            dates.get_or_create(date=data["date"])
        else:
            dates.filter(date=data["date"]).delete()
    elif section == "remove":
        person.availability.limits.filter(month=data["month"]).delete()
    else:
        person.availability.limits.update_or_create(
            month=data["month"], defaults={"days": data["days"]},
        )
    return SAVED[section].format(
        name=person.user.name,
        date=date_format(data["date"], "DATE_FORMAT") if "date" in data else "",
        month=date_format(data["month"], "F Y") if "month" in data else "",
    )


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

    options = {"volunteer": person} if section == "tasks" else {}
    form = context["form"] = FORMS[section](post, initial=initial, **options)
    if form.is_valid():
        if section == "limits":
            form.cleaned_data["month"] = month
        messages.success(request, update(person, section, form.cleaned_data))
        return redirect(destination)
    if section == "tasks" and form.errors:
        context["invalid_tasks"] = True
    return render(request, "work.html", context)


@protected(write=True)
def work(request, section, pk=None):
    # US-110: the target lives in the URL, never in the actor's session.
    if ("assist" if pk is not None else "personal") not in request.grants:
        return render(request, "denied.html", status=403)
    try:
        target = {"pk": pk} if pk is not None else {"user": request.user}
        person = Volunteer.current().get(**target)
    except Volunteer.DoesNotExist:
        return render(request, "denied.html", status=404)
    context = {"person": person, "assisting": pk is not None, "section": section}
    if section != "limits" and "month" in request.GET:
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
    elif section == "planning":
        return planning_page(request, context)
    elif section == "assignments":
        context["assignments"] = person.assignments.select_related("task__activity").order_by(
            "task__activity__start"
        )
    else:
        raise Http404
    return render(request, "work.html", context)


@protected("schedule")
def planning(request):
    return planning_page(request, {"section": "planning", "manage": "assist" in request.grants})


def planning_page(request, context):
    # US-307: assisted Volunteer views never receive management controls.
    try:
        context["activities"] = list(schedule())
    except DatabaseError:
        context["planning_failed"] = True
        return render(request, "work.html", context, status=503)
    return render(request, "work.html", context)
