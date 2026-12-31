
import pytest
from django.core.exceptions import PermissionDenied, ValidationError
from django.utils import timezone

from accounts.models import User
from accounts.roles import grant, permissions, revoke
from activities.models import ActivityDefinition
from planning.models import Assignment

pytestmark = pytest.mark.django_db


# Supports US-201 AC-01, US-301 AC-01, US-305 AC-01, US-306 AC-01 — Verify the shared configuration
# installed by migrations before testing changes to volunteer profiles.
def test_default_provisioning():
    assert {
        activity.name: dict(activity.tasks.values_list("name", "number_of_volunteers"))
        for activity in ActivityDefinition.objects.all()
    } == {
        "Winkelopening": {"Receptie": 1, "Kassa": 1, "Groenten": 2},
        "Goederen Transport": {"Chauffeur": 1, "Bijrijder": 1},
        "Winkel Onderhoud": {"Poetsen": 1, "Rekken bijvullen": 1},
    }


# US-104 AC-05, AC-06, US-105 AC-02, AC-03, AC-04, US-201 AC-02, AC-05, US-401 AC-01, US-501 AC-02.
# Supports US-103 AC-04 — Regranting a role reuses the profile while assignments protect it from
# deletion.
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


# US-105 AC-05 — Enforce the last-administrator safeguard in the domain service.
def test_us105_last_administrator(person):
    grant(person, "Administrator")
    grant(person, "Coordinator")
    with pytest.raises(PermissionDenied):
        revoke(person, "Administrator")
    assert permissions(person) == {"manage_accounts", "assist", "directory", "schedule"}


# Supports US-102 AC-03, US-104 AC-03 — Q-004 forbids granting roles before approval.
def test_q004_pending(person):
    person.status = User.Status.PENDING
    person.save()
    with pytest.raises(PermissionDenied):
        grant(person, "Volunteer")
