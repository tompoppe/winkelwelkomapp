import hashlib
import secrets
from datetime import timedelta

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.core.mail import send_mail
from django.db import IntegrityError, transaction
from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.template.loader import render_to_string
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.cache import never_cache
from django.views.decorators.debug import sensitive_post_parameters
from django.views.decorators.http import require_POST, require_http_methods

from volunteers.models import Volunteer

from . import copy
from .access import labels, protected
from .forms import EmailForm, LoginForm, RegistrationForm, ResetForm
from .models import User, ResetLink, identity
from .roles import permissions, roles


# US-111 — Authenticate before revealing whether the account has any usable grants.
@never_cache
@sensitive_post_parameters()
@require_http_methods(["GET", "POST"])
def sign_in(request):
    """US-111: never expose role state before checking the password."""
    if request.user.is_authenticated:
        return redirect("overview")
    form = LoginForm(request.POST if request.method == "POST" else None)
    if form.is_valid():
        user = authenticate(request, **form.cleaned_data)
        if user is None:
            form.add_error(None, copy.INVALID)
        elif not permissions(user):
            form.add_error(None, copy.BLOCKED)
        else:
            login(request, user)
            return redirect("overview")
    return render(request, "public.html", {"form": form, "screen": "login"})


# US-111, US-602 — Django's logout signal also releases the session's temporary reports.
@require_POST
def sign_out(request):
    logout(request)
    return redirect("login")


# US-101 — Register a pending account without replacing an existing signed-in session.
@never_cache
@sensitive_post_parameters()
@require_http_methods(["GET", "POST"])
def register(request):
    form = RegistrationForm(request.POST if request.method == "POST" else None)
    if request.method == "POST":
        with transaction.atomic():
            if form.is_valid():
                try:
                    with transaction.atomic():
                        User.objects.create_user(**form.cleaned_data)
                except IntegrityError:
                    form.add_error(None, copy.CONFLICT)
                else:
                    messages.success(request, copy.REGISTERED)
                    return redirect("overview" if request.user.is_authenticated else "login")
    return render(request, "public.html", {"form": form, "screen": "register"})


# US-112 — Store a lookup digest so only the emailed link carries the original token.
def digest(token):
    return hashlib.sha256(token.encode()).hexdigest()


# US-112 — Q-003 and Q-004 restrict delivery to active approved accounts and keep the public
# response independent of delivery success.
@never_cache
@require_http_methods(["GET", "POST"])
def recovery(request):
    """US-112 / Q-003–004: same public response, even after delivery failure."""
    form = EmailForm(request.POST if request.method == "POST" else None)
    if form.is_valid():
        user = User.objects.filter(
            email_key=identity(form.cleaned_data["email"]), is_active=True,
            status=User.Status.APPROVED,
        ).first()
        if user:
            token = secrets.token_urlsafe(32)
            link = ResetLink.objects.create(user=user, digest=digest(token))
            # A fragment keeps the bearer token out of HTTP request logs.
            url = request.build_absolute_uri(reverse("reset")) + "#" + token
            body = render_to_string("reset_email.txt", {"url": url})
            try:
                delivered = send_mail(copy.RESET, body, None, [user.email], fail_silently=True)
            except (OSError, ValueError):
                delivered = False
            if not delivered:
                link.delete()
        return render(request, "public.html", {"screen": "sent", "notice": copy.SENT})
    return render(request, "public.html", {"screen": "request", "form": form})


# US-112 — The first POST exchanges the URL fragment for the form. Only the save POST can change
# the password and consume the links.
@never_cache
@sensitive_post_parameters()
@require_http_methods(["GET", "POST"])
@transaction.atomic
def reset(request):
    if request.method == "GET":
        return render(request, "public.html", {"screen": "exchange"})
    token = request.POST.get("token", "")
    # US-112 AC-07: check again on save, strictly before the 24-hour boundary.
    link = ResetLink.objects.select_related("user").filter(
        digest=digest(token), issued__gt=timezone.now() - timedelta(hours=24),
        user__is_active=True, user__status=User.Status.APPROVED,
    ).first()
    if not link:
        return render(request, "public.html", {"screen": "expired"})
    form = ResetForm(link.user, request.POST if "save" in request.POST else None)
    if form.is_valid():
        link.user.set_password(form.cleaned_data["new"])
        link.user.save(update_fields=["password"])
        link.user.resetlink_set.all().delete()
        if request.user.pk == link.user_id:
            logout(request)
        return render(request, "public.html", {"screen": "changed", "notice": copy.CHANGED})
    return render(request, "public.html", {"screen": "reset", "token": token, "form": form})


# US-111 — Use the grants resolved by protected to render the shared landing page.
@protected()
def overview(request):
    return render(request, "overview.html")


# US-108 — BR-013 limits account details to the actor even while assisting someone else.
@protected()
def account(request):
    return render(request, "account.html", {"roles": labels(roles(request.user))})


# US-105, US-110, US-111, US-201, US-202, US-403, US-603, US-604 — An assisted page can lose its
# target even when the actor's own role version is unchanged.
@protected()
def access_state(request):
    if "assist" in request.GET:
        target = request.GET["assist"]
        if ("assist" not in request.grants or not target.isascii() or not target.isdecimal()
                or len(target) > 19 or not Volunteer.current().filter(pk=target).exists()):
            return HttpResponse(status=403)
    return HttpResponse(request.version)
