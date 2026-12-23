from django.contrib import messages
from django.db import DatabaseError
from django.db.models import OuterRef, Subquery
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.utils.formats import date_format

from accounts.access import protected
from accounts.models import User, identity
from activities.models import Activity
from .forms import FORMS, SAVED
from .models import Volunteer, VolunteerAvailabilityList


def current():
    # Q-007: historical profiles remain linked, outside profile access and assistance.
    return Volunteer.objects.select_related("user").filter(
        user__is_active=True, user__status=User.Status.APPROVED,
        user__groups__name="Volunteer",
    ).order_by("user__name_key")


@protected()
def directory(request):
    query = request.GET.get("q", "")
    people = User.objects.exclude(pk=request.user.pk).filter(
        name_key__contains=identity(query),
    ).order_by("name_key").values("name")
    if "directory" in request.grants:
        profiles = current().filter(user_id=OuterRef("pk")).order_by()
        people = people.annotate(profile_id=Subquery(profiles.values("pk")))
    return render(request, "directory.html", {
        "people": people,
        "q": query, "focus": request.GET.get("focus"),
    })


@protected("directory")
def profile(request, pk=None):
    """US-106/107: an unavailable field is different from an empty value."""
    if pk is None and "personal" not in request.grants:
        return render(request, "denied.html", status=403)
    context = {"other": pk is not None, "q": request.GET.get("q", ""),
               "month": timezone.localdate().replace(day=1)}
    try:
        person = current().get(pk=pk) if pk else current().get(user=request.user)
    except (DatabaseError, Volunteer.DoesNotExist):
        return render(request, "profile.html", context)
    context["person"] = person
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
