from datetime import datetime

from django import forms
from django.core.signing import BadSignature, Signer
from django.db import connection
from django.utils import timezone

from activities.models import ActivityTaskDefinition


# US-110, US-202, US-403 — Bind each month's original value to the edited volunteer, including
# during assistance.
def limit_signer(volunteer):
    return Signer(salt=f"limits-{volunteer.pk}")


# US-110, US-202, US-401, US-402, US-403 — Dates arrive as a complete selection across months.
# Limits arrive as edits to individual months. Validate both before applying either.
class AvailabilityForm(forms.Form):
    dates = forms.CharField(required=False, widget=forms.HiddenInput)
    baseline = forms.CharField(widget=forms.HiddenInput)
    month = forms.DateField(input_formats=["%Y-%m"], widget=forms.HiddenInput)
    changes = forms.JSONField(required=False, widget=forms.HiddenInput)

    # US-401, US-402, US-403 — Rebuild the current selection on each request. The posted
    # signature separately identifies what the editor originally displayed.
    def __init__(self, *args, volunteer, **kwargs):
        super().__init__(*args, **kwargs)
        self.volunteer = volunteer
        self.signer = Signer(salt=f"availability-{volunteer.pk}")
        self.saved = set(volunteer.availability.dates.values_list("date", flat=True))
        self.selection = ", ".join(day.strftime("%d/%m/%Y") for day in sorted(self.saved))
        self.initial.update(dates=self.selection, baseline=self.signer.sign(self.selection))

    # US-202, US-403 — Verify the month as well as the volunteer before accepting a limit or
    # removal.
    def clean_changes(self):
        # Only touched months participate. A retry may already have reached
        # the requested value, but must never overwrite a third value.
        changes = self.cleaned_data["changes"]
        if changes is None:
            return {}
        invalid = "Controleer de maandlimieten en laad de kalender opnieuw."
        if not isinstance(changes, dict):
            raise forms.ValidationError(invalid)
        result = {}
        for key, change in changes.items():
            period = PeriodForm({"month": key})
            if not period.is_valid() or not isinstance(change, dict):
                raise forms.ValidationError(invalid)
            month = period.cleaned_data["month"]
            if key != month.isoformat()[:7] or "days" not in change:
                raise forms.ValidationError(invalid)
            token = change.get("baseline")
            if not isinstance(token, str):
                raise forms.ValidationError(invalid)
            try:
                original_month, previous = limit_signer(self.volunteer).unsign_object(token)
            except BadSignature:
                raise forms.ValidationError(invalid)
            if original_month != month.isoformat():
                raise forms.ValidationError(invalid)
            days = change["days"]
            if days is not None:
                limit = LimitForm({"days": str(days)})
                if not limit.is_valid():
                    raise forms.ValidationError(f"{key} — {DAYS_ERROR}")
                days = limit.cleaned_data["days"]
            result[month] = (previous, days)
        current = dict(self.volunteer.availability.limits.filter(
            month__in=result
        ).values_list("month", "days"))
        for month, (previous, days) in result.items():
            if current.get(month) not in (previous, days):
                raise forms.ValidationError("Maandlimiet gewijzigd. Laad de kalender opnieuw.")
        return {month: days for month, (previous, days) in result.items() if days != previous}

    # US-401, US-402, US-403 — Compare calendar selections independently of click order and
    # repeated dates.
    @staticmethod
    def parse_dates(value):
        if not value:
            return set()
        return {datetime.strptime(item.strip(), "%d/%m/%Y").date() for item in value.split(",")}

    # US-401, US-402, US-403 — Check the symmetric difference so unchanged historical
    # availability can remain in the submitted selection.
    def clean(self):
        data = super().clean()
        if self.errors:
            return data
        # An explicit empty selection withdraws the last date. A missing
        # field is an incomplete submission and must never clear the list.
        if "dates" not in self.data or (
            hasattr(self.data, "getlist") and len(self.data.getlist("dates")) != 1
        ):
            raise forms.ValidationError("De selectie ontbreekt of is onvolledig.")
        try:
            before = self.parse_dates(self.signer.unsign(data["baseline"]))
            after = self.parse_dates(data["dates"])
        except (BadSignature, ValueError):
            raise forms.ValidationError("Controleer de datums en laad de kalender opnieuw.")
        today = timezone.localdate()
        past = sorted(day for day in before ^ after if day < today)
        if past:
            raise forms.ValidationError(
                "Je kunt %(day)s niet meer wijzigen. Kies vandaag of een toekomstige datum.",
                params={"day": past[0].strftime("%d/%m/%Y")}, code="past",
            )
        # Re-read in the write transaction on every retry. A lost response
        # may mean the complete batch was already committed.
        if self.saved != before and self.saved != after:
            raise forms.ValidationError("Beschikbaarheid gewijzigd. Laad de kalender opnieuw.")
        data.update(added=after - before, removed=before - after)
        return data


# US-110, US-201 — Only active definitions are editable. A submitted configuration signature
# detects changes to the offered choices.
class TasksForm(forms.Form):
    configuration = forms.CharField(widget=forms.HiddenInput, required=False)
    stale = "De beschikbare taken zijn gewijzigd of de keuze is ongeldig."

    tasks = forms.ModelMultipleChoiceField(
        label="Inzetbaar voor", required=False, queryset=ActivityTaskDefinition.objects.filter(
            retired=False,
        ).order_by("name"),
        error_messages=dict.fromkeys(("invalid_choice", "invalid_pk_value", "invalid_list"), stale),
        widget=forms.CheckboxSelectMultiple,
    )

    # US-110, US-201 — Bind the offered task IDs to this volunteer so a stale catalogue can be
    # detected on submission.
    def __init__(self, *args, volunteer, **kwargs):
        super().__init__(*args, **kwargs)
        # Bind the rendered set to this profile, independent of display names.
        ids = self.fields["tasks"].queryset.order_by("pk").values_list("pk", flat=True)
        self.initial["configuration"] = Signer().signature(f"{volunteer.pk}:{list(ids)}")

    # US-110, US-201 — Reject a supplied signature if the volunteer or active task set has
    # changed.
    def clean(self):
        data = super().clean()
        if data.get("configuration") and data["configuration"] != self.initial["configuration"]:
            raise forms.ValidationError(self.stale)
        return data


MONTH_ERROR = "Kies een geldige maand en jaar."
DAYS_ERROR = "Vul een geheel getal van 0 of meer in."


# US-107, US-202, US-203, US-603, US-604 — Normalise month navigation to the first day used by
# stored limits and planning queries.
class PeriodForm(forms.Form):
    month = forms.DateField(
        label="Maand en jaar", input_formats=["%Y-%m"],
        widget=forms.DateInput(format="%Y-%m", attrs={"type": "month", "placeholder": "jjjj-mm"}),
        error_messages={"required": MONTH_ERROR, "invalid": MONTH_ERROR},
    )


# US-202, US-403 — Zero is an explicit maximum. Removing a limit is a separate operation.
class LimitForm(forms.Form):
    days = forms.IntegerField(
        label="Maximum per maand", min_value=0,
        help_text="Vul het maximale aantal werkdagen in. 0 betekent geen werkdagen.",
        error_messages=dict.fromkeys(("required", "invalid", "min_value"), DAYS_ERROR),
    )

    # US-202, US-403 — Use the configured database's upper bound while allowing zero as an
    # explicit commitment.
    def clean_days(self):
        # IntegerField also accepts decimal spellings such as 1.0.
        _, maximum = connection.ops.integer_field_range("PositiveIntegerField")
        if not self.data["days"].strip().isdecimal() or self.cleaned_data["days"] > maximum:
            raise forms.ValidationError(DAYS_ERROR)
        return self.cleaned_data["days"]


FORMS = {"availability": AvailabilityForm, "tasks": TasksForm, "limits": LimitForm}
SAVED = {
    "tasks": "Taken opgeslagen voor {name}.",
    "remove": "Maandlimiet verwijderd voor {name} voor {month}.",
    "limits": "Maandlimiet opgeslagen voor {name} voor {month}.",
}
