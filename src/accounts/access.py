from contextlib import nullcontext
from functools import wraps

from django.contrib.auth import logout
from django.db import transaction
from django.shortcuts import redirect, render
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_http_methods

from . import copy
from .roles import permissions, roles


# US-103, US-104, US-105, US-108 — Keep the role order used in confirmations and account details
# when translating group names.
def labels(keys):
    return [copy.ROLES[key] for key in keys]


# US-102–US-108, US-110, US-111, US-201–US-203, US-301–US-308, US-401–US-403, US-501–US-505,
# US-601–US-604 — Resolve current grants for each private route. The target and operation remain
# the view's responsibility.
def protected(permission=None, *, write=False):
    """US-111 AC-06–08: resolve the actor and grants anew inside each write."""
    # US-102–US-108, US-110, US-111, US-201–US-203, US-301–US-308, US-401–US-403, US-501–US-505,
    # US-601–US-604 — Apply the route's allowed HTTP methods and disable caching of private
    # responses.
    def decorate(view):
        # US-102–US-108, US-110, US-111, US-201–US-203, US-301–US-308, US-401–US-403,
        # US-501–US-505, US-601–US-604 — BR-010 requires checking grants inside the same
        # transaction as the protected write.
        @never_cache
        @require_http_methods(["GET", "POST"] if write else ["GET"])
        @wraps(view)
        def checked(request, *args, **kwargs):
            with transaction.atomic() if request.method == "POST" else nullcontext():
                if not request.user.is_authenticated:
                    return redirect("login")
                request.grants = permissions(request.user)
                if not request.grants:
                    logout(request)
                    return redirect("login")
                request.version = f"{request.user.pk}-" + ",".join(roles(request.user))
                if permission and permission not in request.grants:
                    return render(request, "denied.html", status=403)
                return view(request, *args, **kwargs)
        return checked
    return decorate
