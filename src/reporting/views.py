"""US-601 – Coordinator review of the unfiltered report period."""
from calendar import monthrange
from datetime import date, datetime
from secrets import token_urlsafe
from urllib.parse import urlencode

from django import forms
from django.core import signing
from django.db import DatabaseError, transaction
from django.http import HttpResponse, JsonResponse
from django.utils import timezone
from django.shortcuts import render
from django.urls import reverse

from activities.services import schedule
from activities.views import coordinator
from planning.checks import check_activities, show_results
from . import temporary
from .pdf import render_pdf
from .review import capture, compare, previous_review, review_salt


# US-601, US-602 — The shared calendar and ready page accept ISO dates independently of local
# display conventions.
def endpoint(label):
    return forms.DateField(
        label=label, input_formats=["%Y-%m-%d"],
        widget=forms.DateInput(format="%Y-%m-%d", attrs={"type": "date"}),
        error_messages={"required": f"Selecteer een {label.lower()}.",
                        "invalid": f"Selecteer een geldige {label.lower()}."},
    )


# US-601, US-602 — Both endpoints are inclusive, so equal dates select a single day.
class ReportPeriod(forms.Form):
    start = endpoint("Begindatum")
    end = endpoint("Einddatum")

    # US-601, US-602 — Allow a single-day period and attach reversed-range errors to the end date.
    def clean(self):
        dates = super().clean()
        if dates.get("start") and dates.get("end") and dates["end"] < dates["start"]:
            self.add_error("end", "De einddatum mag niet vóór de begindatum liggen.")
        return dates


# US-504, US-505, US-601 — Read the schedule, validate and capture the baseline in one
# transaction. Following a warning opens detail without generating a new comparison.
@transaction.atomic
def review_period(request, start, end, previous):
    activities = list(schedule().filter(start__date__range=(start, end)))
    if not activities:
        return {"empty": True}
    check = check_activities(activities)
    params = urlencode({"review": request.review_url, "start": start, "end": end})
    context = {"check": check, "review_url": request.path + "?" + params}
    # The overview's activity focus and filters never narrow the report.
    detail = {key: request.GET[key] for key in ("category", "warning_task", "who") if key in request.GET}
    show_results(detail if request.method == "GET" else {}, context, activities, check.activity_ids)
    if "detail" not in context:
        current = capture(start, end, activities, check, context["categories"])
        context["baseline"] = signing.dumps(current, salt=review_salt(request), compress=True)
        if previous:
            context.update(compare(previous, current))
        elif request.method == "POST":
            context["fresh_review"] = True
    return context


# US-601, US-602 — GET reviews the period. POST repeats the review against a signed baseline and
# renders only when comparison releases a checked schedule.
@coordinator(write=True)
def report(request):
    final = request.method == "POST"
    query = request.POST if final else request.GET
    checking = final or "check" in query
    form = ReportPeriod(query if checking else None, initial={
        key: query.get(key, "") for key in ("start", "end")
    })
    context = {
        "form": form, "report": True, "section": "planning",
        "flow": request.POST.get("flow") or token_urlsafe(),
        "back": request.review_url + "#return" if request.review_url else reverse("planning"),
    }
    if checking and form.is_valid():
        previous = previous_review(request, **form.cleaned_data) if final else None
        try:
            context.update(review_period(request, previous=previous, **form.cleaned_data))
        except (DatabaseError, OverflowError):
            context["failed"] = True
            if previous:
                context.update(baseline=request.POST["baseline"],
                               previous_time=datetime.fromisoformat(previous["completed"]))
            return render(request, "reporting/report.html", context, status=503)
    if "checked_schedule" in context:
        snapshot = context["checked_schedule"]
        generated = timezone.localtime()
        try:
            data = render_pdf(snapshot, generated)
        except Exception:
            # A rendering failure must never reuse a previous file. Retry the full check.
            context.pop("checked_schedule")
            context["generation_failed"] = True
            return render(request, "reporting/report.html", context, status=503)
        file = temporary.store(request, snapshot, generated, data)
        return ready_page(request, file.period, file, context)
    if context.get("detail"):
        return render(request, "planning/warnings.html", context)
    return render(request, "reporting/report.html", context)


# US-602 — Preserve dates for a fresh review even when the file is unavailable. The ready URL
# contains navigation state only.
def ready_page(request, period, file=None, context=None):
    params = {"review": request.review_url}
    if period:
        params.update(start=period[0], end=period[1])
    else:
        today = timezone.localdate()
        params.update(start=today.replace(day=1), end=today.replace(day=monthrange(today.year, today.month)[1]))
    query = "?" + urlencode(params)
    return render(request, "reporting/ready.html", {
        **(context or {}), "report": True, "file": file,
        "ready_url": reverse("report-ready") + query,
        "restart": reverse("planning-report") + query + "&check=1",
        "back": request.review_url + "#return" if request.review_url else reverse("planning"),
    })


# US-602 — A direct GET supplies the page shell. A reload must separately present the tab's
# resume credential.
@coordinator()
def ready(request):
    form = ReportPeriod(request.GET)
    period = [form.cleaned_data[k].isoformat() for k in ("start", "end")] if form.is_valid() else None
    return ready_page(request, period)


# US-602 — Send the current token pair and display values together so the browser can replace
# stale credentials on resume.
def metadata(file):
    start, end = (date.fromisoformat(d) for d in file.period)
    return {"token": file.access, "resume": file.resume, "filename": file.filename,
            "stamp": f"{start:%d/%m/%Y} – {end:%d/%m/%Y} · {file.generated:%d/%m/%Y om %H:%M}"}


# US-602 — Check ownership and expiry for every action. A missing file returns 410 so the browser
# can stop retrying that credential.
@coordinator(write=True)
def file_action(request, action):
    if request.method != "POST" or action not in {"resume", "status", "preview", "download", "suspend", "leave"}:
        return HttpResponse(status=404)
    file = temporary.lookup(request, action)
    if not file:
        return HttpResponse(status=410)
    if action in ("preview", "download"):
        response = HttpResponse(file.data, content_type="application/pdf")
        mode = "attachment" if action == "download" else "inline"
        response["Content-Disposition"] = f'{mode}; filename="{file.filename}"'
        return response
    if action in ("resume", "status"):
        return JsonResponse(metadata(file))
    return HttpResponse(status=204)
