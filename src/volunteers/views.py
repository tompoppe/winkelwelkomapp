from django.contrib import messages
from django.db import DatabaseError
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from django.utils.formats import date_format

from accounts.access import protected
from accounts.copy import ROLES
from accounts.models import User, identity
from accounts.roles import PROFILES
from activities.models import Activity
from .forms import FORMS, SAVED
from .models import Volunteer, VolunteerAvailabilityList


def current():
    # Only personal work and assistance require a current Volunteer role.
    return Volunteer.objects.select_related("user").filter(
        user__is_active=True, user__status=User.Status.APPROVED,
        user__groups__name="Volunteer",
    ).order_by("user__name_key")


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
            person = current().get(user=request.user)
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
        pk is not None and "assist" in request.grants and current().filter(pk=pk).exists()
    )
    context["month"] = timezone.localdate().replace(day=1)
    try:
        context["tasks"] = list(person.tasks.all())
    except DatabaseError:
        context["tasks_failed"] = True
    try:
        context["limit"] = person.availability.limits.filter(month=context["month"]).first()
    except (DatabaseError, VolunteerAvailabilityList.DoesNotExist):
        context["limit_failed"] = True
    return render(request, "profile.html", context)


def update(person, section, data):
    # US-110 AC-04/05: update current values only. Keep unresolved task identities.
    availability = person.availability
    if section == "tasks":
        person.tasks.set(data["tasks"])
    elif section == "availability":
        if data["available"] == "yes":
            availability.dates.get_or_create(date=data["date"])
        else:
            availability.dates.filter(date=data["date"]).delete()
    elif data["days"] is None:
        availability.limits.filter(month=data["month"]).delete()
    else:
        availability.limits.update_or_create(month=data["month"], defaults={"days": data["days"]})
    return SAVED[section].format(
        name=person.user.name,
        date=date_format(data["date"], "DATE_FORMAT") if "date" in data else "",
        month=date_format(data["month"], "F Y") if "month" in data else "",
    )


def schedule():
    return Activity.objects.prefetch_related("tasks__assignments__volunteer__user")


@protected(write=True)
def work(request, section, pk=None):
    # US-110: the target lives in the URL, never in the actor's session.
    if ("assist" if pk is not None else "personal") not in request.grants:
        return render(request, "denied.html", status=403)
    person = get_object_or_404(current(), pk=pk) if pk is not None else get_object_or_404(
        current(), user=request.user
    )
    context = {"person": person, "assisting": pk is not None, "section": section}
    if section in FORMS:
        month = timezone.localdate().replace(day=1)
        initial = {"month": month}
        if section == "tasks":
            initial["tasks"] = person.tasks.all()
        if section == "limits":
            initial["days"] = person.availability.limits.filter(month=month).values_list(
                "days", flat=True
            ).first()
        form = FORMS[section](request.POST if request.method == "POST" else None, initial=initial)
        if form.is_valid():
            messages.success(request, update(person, section, form.cleaned_data))
            return redirect(request.path)
        context["form"] = form
    elif section == "planning":
        context["activities"] = schedule()
    elif section == "assignments":
        context["assignments"] = person.assignments.select_related("task__activity").order_by(
            "task__activity__start"
        )
    else:
        raise Http404
    return render(request, "work.html", context)


@protected("schedule")
def planning(request):
    return render(request, "work.html", {"section": "planning", "activities": schedule()})
