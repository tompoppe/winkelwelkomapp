"""US-104/105 and US-111. Profiles persist independently of current grants."""
from django.contrib.auth.models import Group
from django.core.exceptions import PermissionDenied
from django.db import transaction

from reporting.temporary import discard
from volunteers.models import Volunteer, VolunteerAvailabilityList
from .models import Administrator, Coordinator, User

PROFILES = {"Volunteer": Volunteer, "Coordinator": Coordinator, "Administrator": Administrator}


# US-102–US-108, US-110, US-111, US-201–US-203, US-301–US-308, US-401–US-403, US-501–US-505,
# US-601–US-604 — Keep role order stable for signed previews and the access version polled by
# private pages.
def roles(user):
    assigned = user.groups.values_list("name", flat=True)
    return [role for role in PROFILES if role in assigned]


# US-102–US-108, US-110, US-111, US-201–US-203, US-301–US-308, US-401–US-403, US-501–US-505,
# US-601–US-604 — BR-010 combines grants from recognised groups only for active, approved
# accounts.
def permissions(user):
    if not user.is_active or user.status != User.Status.APPROVED:
        return set()
    return set(user.groups.filter(
        name__in=PROFILES, permissions__content_type__app_label="accounts"
    ).values_list("permissions__codename", flat=True))


# US-103, US-105 — Deletion and revocation share the same safeguard. Only another administrator
# able to sign in counts.
def last_admin(user):
    return "Administrator" in roles(user) and not User.objects.filter(
        groups__name="Administrator", is_active=True, status=User.Status.APPROVED
    ).exclude(pk=user.pk).exists()


# US-104, US-106, US-201, US-202, US-401 — Restoring membership reconnects the retained profile,
# including its eligibility, limits and dates.
@transaction.atomic
def grant(user, role):
    # Q-004: registration approval never grants an implicit role.
    if role not in PROFILES or user.status != User.Status.APPROVED or not user.is_active:
        raise PermissionDenied
    profile, _ = PROFILES[role].objects.get_or_create(user=user)
    if role == "Volunteer":
        VolunteerAvailabilityList.objects.get_or_create(volunteer=profile)
    user.groups.add(Group.objects.get(name=role))


# US-105, US-111, US-602 — Remove access while retaining the profile. Losing Coordinator access
# also invalidates PDFs even if another role keeps the session alive.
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
