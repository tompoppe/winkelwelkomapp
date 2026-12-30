"""One in-memory PDF per ready view, scoped to the current Django session."""
from dataclasses import dataclass, field
from datetime import datetime
from secrets import token_urlsafe
from threading import RLock

from django.contrib.auth.signals import user_logged_out
from django.dispatch import receiver
from django.utils import timezone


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

    @property
    def filename(self):
        return "Planning_" + "_".join(self.period) + ".pdf"


# The local deployment uses a single threaded-server process. Tokens never
# appear in URLs. A reload rotates both tokens and invalidates the old page.
_reports = {}
_lock = RLock()


def discard(predicate):
    with _lock:
        for key, report in list(_reports.items()):
            if predicate(report):
                del _reports[key]


@receiver(user_logged_out)
def clear_session(sender, request, **kwargs):
    if request:
        discard(lambda report: report.session == request.session.session_key)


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
