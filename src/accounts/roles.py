"""US-104/105 and US-111. Profiles persist independently of current grants."""
from django.contrib.auth.models import Group
from django.core.exceptions import PermissionDenied
from django.db import transaction

from reporting.temporary import discard
from volunteers.models import Volunteer, VolunteerAvailabilityList
from .models import Administrator, Coordinator, User

PROFILES = {"Volunteer": Volunteer, "Coordinator": Coordinator, "Administrator": Administrator}


def roles(user):
    assigned = user.groups.values_list("name", flat=True)
    return [role for role in PROFILES if role in assigned]


def permissions(user):
    if not user.is_active or user.status != User.Status.APPROVED:
        return set()
    return set(user.groups.filter(
        name__in=PROFILES, permissions__content_type__app_label="accounts"
    ).values_list("permissions__codename", flat=True))


def last_admin(user):
    return "Administrator" in roles(user) and not User.objects.filter(
        groups__name="Administrator", is_active=True, status=User.Status.APPROVED
    ).exclude(pk=user.pk).exists()


@transaction.atomic
def grant(user, role):
    # Q-004: registration approval never grants an implicit role.
    if role not in PROFILES or user.status != User.Status.APPROVED or not user.is_active:
        raise PermissionDenied
    profile, _ = PROFILES[role].objects.get_or_create(user=user)
    if role == "Volunteer":
        VolunteerAvailabilityList.objects.get_or_create(volunteer=profile)
    user.groups.add(Group.objects.get(name=role))


@transaction.atomic
def revoke(user, role):
    if role not in roles(user) or (role == "Administrator" and last_admin(user)):
        raise PermissionDenied
    user.groups.remove(Group.objects.get(name=role))
    if role == "Coordinator":
        discard(lambda report: report.owner == user.pk)
    if not roles(user):
        user.session_version += 1
        user.save(update_fields=["session_version"])
