"""US-102–105. The protected decorator serialises POST decisions on SQLite."""
from uuid import uuid4

from django.contrib import messages
from django.contrib.auth import logout
from django.core import signing
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render

from reporting.temporary import discard
from . import copy
from .access import labels, protected
from .models import Reservation, User, reservation
from .roles import PROFILES, grant, last_admin, revoke, roles


# US-102, US-103, US-104, US-105 — Include pending and rejected registrations in management but
# hide inactive anonymised records.
def accounts():
    return User.objects.filter(is_active=True).order_by("name_key")


# US-103, US-104, US-105 — Account management starts from the full list, including the acting
# administrator.
@protected("manage_accounts")
def users(request):
    return render(request, "users.html", {"people": accounts()})


# US-102 — Resolve the selection against the pending queue again on POST so a second reviewer
# cannot reverse a completed decision.
@protected("manage_accounts", write=True)
def registrations(request, pk=None):
    pending = accounts().filter(status=User.Status.PENDING)
    if pk is None:
        return render(request, "users.html", {"people": pending, "queue": True})
    target = pending.filter(pk=pk).first()
    if not target:
        messages.info(request, copy.STALE)
        return redirect("registrations")
    decision = request.POST.get("decision")
    if decision in ("approve", "reject"):
        approved = decision == "approve"
        target.status = User.Status.APPROVED if approved else User.Status.REJECTED
        target.save(update_fields=["status"])
        messages.success(request, copy.APPROVED if approved else copy.REJECTED)
        return redirect("registrations")
    return render(request, "review.html", {"target": target})


# US-103, US-601, US-602 — Discard reports owned by the account or containing its former name
# before replacing identifiers.
def anonymise(target):
    # US-103: reserve both values, keep all assignment and profile identities.
    Reservation.objects.create(name=reservation(target.name), email=reservation(target.email))
    person = getattr(target, "volunteer", None)
    discard(lambda report: report.owner == target.pk or (person and person.pk in report.people))
    target.groups.clear()
    target.user_permissions.clear()
    target.resetlink_set.all().delete()
    target.is_active = target.is_superuser = False
    target.last_login = None
    target.set_unusable_password()
    suffix = uuid4().hex
    target.name = f"Anoniem {suffix}"
    target.email = f"{suffix}@example.invalid"
    target.save()


# US-103, US-601, US-602 — A new assignment can change deletion to anonymisation. Require fresh
# confirmation before invalidating reports and replacing identifiers.
@protected("manage_accounts", write=True)
def remove(request, pk):
    target = get_object_or_404(accounts(), pk=pk)
    if last_admin(target):
        action = "blocked"
    elif User.objects.filter(pk=pk, volunteer__assignments__isnull=False).exists():
        action = "anonymise"
    else:
        action = "delete"
    if request.method == "POST" and action != "blocked":
        if request.POST.get("confirm") == action:
            own = pk == request.user.pk
            if action == "delete":
                target.delete()
                notice = copy.DELETED
            else:
                anonymise(target)
                notice = copy.ANONYMISED
            if own:
                logout(request)
            messages.success(request, notice)
            return redirect("login" if own else "users")
        messages.warning(request, copy.STALE)
    return render(request, "remove.html", {
        "target": target, "action": action, "roles": labels(roles(target)),
    })


# US-104, US-105 — Preview one membership change at a time. An administrator removing their own
# role may lose access to this page immediately.
@protected("manage_accounts", write=True)
def manage(request, pk, operation=None, role=None):
    target = get_object_or_404(accounts(), pk=pk)
    current = roles(target)
    missing = [key for key in PROFILES if key not in current]
    approved = target.status == User.Status.APPROVED
    if operation and (operation not in ("add", "remove") or role not in PROFILES):
        raise Http404
    adding = operation == "add"
    if operation and (not approved or role not in (missing if adding else current)):
        messages.warning(request, copy.STALE)
        return redirect("manage", pk)
    blocked = role == "Administrator" and not adding and last_admin(target)
    # US-105: bind confirmation to the reviewed remaining roles and safeguard.
    state = [pk, operation, role, current, blocked]
    if request.method == "POST" and operation and not blocked:
        try:
            reviewed = signing.loads(request.POST.get("preview", ""))
        except signing.BadSignature:
            reviewed = None
        if reviewed == state:
            if adding:
                grant(target, role)
            else:
                revoke(target, role)
            destination = redirect("manage", pk)
            if pk == request.user.pk and not adding and role == "Administrator":
                destination = redirect("overview")
                if not roles(target):
                    logout(request)
                    destination = redirect("login")
            messages.success(request, copy.ADDED if adding else copy.REMOVED)
            return destination
        messages.warning(request, copy.STALE)
    return render(request, "manage.html", {
        "target": target, "roles": labels(current), "approved": approved,
        "choices": [(key, copy.ROLES[key], key in current) for key in PROFILES],
        "operation": operation, "role": role, "label": copy.ROLES.get(role),
        "remaining": labels([key for key in current if key != role]),
        "blocked": blocked, "preview": signing.dumps(state),
        "first": role == "Volunteer" and not hasattr(target, "volunteer"),
    })
