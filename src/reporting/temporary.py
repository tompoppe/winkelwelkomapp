"""One in-memory PDF per ready view, scoped to the current Django session."""
from dataclasses import dataclass, field
from datetime import datetime
from secrets import token_urlsafe
from threading import RLock

from django.contrib.auth.signals import user_logged_out
from django.dispatch import receiver
from django.utils import timezone


# US-601, US-602 — Keep one immutable PDF payload with separate credentials for the active page
# and its next reload.
@dataclass
class Report:
    session: str = field(repr=False)
    flow: str = field(repr=False)
    owner: int
    expires: datetime
    period: list[str]
    generated: datetime
    people: set[int]
    data: bytes = field(repr=False)
    access: str = field(default_factory=token_urlsafe, repr=False)
    resume: str = field(default_factory=token_urlsafe, repr=False)

    # US-602 — Use the checked period rather than the browser's current selection for the
    # download name.
    @property
    def filename(self):
        return "Planning_" + "_".join(self.period) + ".pdf"


# The local deployment uses a single threaded-server process. Tokens never
# appear in URLs. A reload rotates both tokens and invalidates the old page.
_reports = {}
_lock = RLock()


# US-103, US-105, US-111, US-602 — All invalidation paths share the lookup lock. It is reentrant
# because storage also prunes expired reports.
def discard(predicate):
    with _lock:
        for key, report in list(_reports.items()):
            if predicate(report):
                del _reports[key]


# US-111, US-602 — Logout ends all report flows in this session, including suspended tabs.
@receiver(user_logged_out)
def clear_session(sender, request, **kwargs):
    if request:
        discard(lambda report: report.session == request.session.session_key)


# US-103, US-601, US-602 — Index the printed volunteers for anonymisation. Replace only the
# submitting flow within the session so sibling tabs keep their files.
def store(request, snapshot, generated, data):
    people = {int(pk) for activity in snapshot["schedule"].values()
              for task in activity["tasks"].values() for pk in task["people"]}
    flow = request.POST.get("flow") or token_urlsafe()
    report = Report(request.session.session_key, flow, request.user.pk, request.session.get_expiry_date(),
                    snapshot["period"], generated, people, data)
    now = timezone.now()
    with _lock:
        discard(lambda old: old.expires <= now or (old.session == report.session and old.flow == flow))
        _reports[report.resume] = report
    return report


# US-602 — Suspension disables active access but preserves reload. Resuming rotates both tokens
# so a late beacon from the previous page cannot suspend the new one.
def lookup(request, action):
    token = request.POST.get("token")
    if not token:
        return None
    with _lock:
        if action == "resume":
            report = _reports.get(token)
        else:
            report = next((item for item in _reports.values() if item.access == token), None)
        if not report or report.owner != request.user.pk or report.session != request.session.session_key:
            return None
        if report.expires <= timezone.now():
            del _reports[report.resume]
            return None
        if action == "leave":
            del _reports[report.resume]
        elif action == "suspend":
            report.access = ""
        elif action == "resume":
            del _reports[report.resume]
            report.access, report.resume = token_urlsafe(), token_urlsafe()
            _reports[report.resume] = report
        return report
