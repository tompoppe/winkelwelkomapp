from contextlib import nullcontext
from functools import wraps

from django.contrib.auth import logout
from django.db import transaction
from django.shortcuts import redirect, render
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_http_methods

from . import copy
from .roles import permissions, roles


def labels(keys):
    return [copy.ROLES[key] for key in keys]


def protected(permission=None, *, write=False):
    """US-111 AC-06–08: resolve the actor and grants anew inside each write."""
    def decorate(view):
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
