
import pytest
from django.core.exceptions import PermissionDenied, ValidationError
from django.utils import timezone

from accounts.models import User
from accounts.roles import grant, permissions, revoke
from activities.models import ActivityDefinition
from planning.models import Assignment

pytestmark = pytest.mark.django_db


def test_default_provisioning():
    assert {
        activity.name: dict(activity.tasks.values_list("name", "number_of_volunteers"))
        for activity in ActivityDefinition.objects.all()
    } == {
        "Winkelopening": {"Receptie": 1, "Kassa": 1, "Groenten": 2},
        "Goederen Transport": {"Chauffeur": 1, "Bijrijder": 1},
        "Winkel Onderhoud": {"Poetsen": 1, "Rekken bijvullen": 1},
    }


def test_us104_105_profile_restoration_and_assignment_protection(person, task):
    grant(person, "Volunteer")
    profile = person.volunteer
    assert not profile.tasks.exists()
    assert not profile.availability.dates.exists()
    assert not profile.availability.limits.exists()
    with pytest.raises(ValidationError, match="Niet inzetbaar"):
        Assignment.objects.create(volunteer=profile, task=task)
    profile.tasks.add(task.definition)
    assignment = Assignment.objects.create(volunteer=profile, task=task)
    day = timezone.localdate()
    profile.availability.dates.create(date=day)
    profile.availability.limits.create(month=day.replace(day=1), days=0)
    revoke(person, "Volunteer")
    assert not permissions(person)
    grant(person, "Volunteer")
    person.refresh_from_db()
    assert person.volunteer.pk == profile.pk
    assert profile.assignments.get() == assignment
    assert profile.availability.dates.get().date == day
    assert profile.availability.limits.get().days == 0
    assert profile.tasks.get() == task.definition


def test_us105_last_administrator(person):
    grant(person, "Administrator")
    grant(person, "Coordinator")
    with pytest.raises(PermissionDenied):
        revoke(person, "Administrator")
    assert permissions(person) == {"manage_accounts", "assist", "directory", "schedule"}


def test_q004_pending(person):
    person.status = User.Status.PENDING
    person.save()
    with pytest.raises(PermissionDenied):
        grant(person, "Volunteer")
