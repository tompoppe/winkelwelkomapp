"""Dutch form copy and input handling for UX-301 through UX-306."""
from datetime import datetime, timedelta

from django import forms
from django.core.exceptions import ValidationError

from .services import interval

ERRORS = {
    "configuration": "Deze activiteit kan niet worden aangemaakt. Laat de configuratie nakijken. Neem contact op met de beheerder.",
    "changed": "De configuratie is gewijzigd. Controleer de nieuwe gegevens en sla opnieuw op.",
    "clock": "Dit tijdstip bestaat niet of komt tweemaal voor door de uurwisseling. Kies een ander tijdstip.",
    "order": "Kies een eindmoment na het startmoment.",
    "duplicate": "Deze activiteit is al gepland met dezelfde start- en eindtijd. Kies een ander tijdstip.",
    "positive": "Vul een geheel getal van minstens 1 in.",
    "invalid": "Controleer de ingevulde gegevens.",
}
MISSING = "Vul de start- en einddatum en beide tijdstippen in."
SAVED = {
    "create": "Activiteit toegevoegd.",
    "batch": "Activiteiten toegevoegd.",
    "move": "Datum en tijd gewijzigd.",
    "staff": "Bezetting opgeslagen.",
    "delete": "Activiteit verwijderd.",
    "gone": "Deze activiteit bestaat niet meer.",
}


# US-303, US-304 — Collect wall times separately from dates so each occurrence can be checked
# against Belgian clock changes.
def clock(label):
    return forms.TimeField(label=label, input_formats=["%H:%M"],
                           widget=forms.TimeInput(format="%H:%M", attrs={"placeholder": "uu:mm"}),
                           error_messages={"required": MISSING, "invalid": "Vul een geldige tijd in (uu:mm)."})


# US-304 — Show local dates on both ends of a move, including overnight activities.
def day(label):
    return forms.DateField(label=label, widget=forms.DateInput(format="%d/%m/%Y",
                           attrs={"placeholder": "dd/mm/jjjj"}), error_messages={"required": MISSING})


# US-301, US-302, US-303, US-304, US-305, US-306 — Each operation accepts only its own scalar
# fields. Copied configuration remains under server control.
class ActivityForm(forms.Form):
    # US-301, US-302, US-303, US-304, US-305, US-306 — Reject repeated or unexpected fields before
    # accepting an operation on a scheduled copy.
    def clean(self):
        data = super().clean()
        # US-302/305: reject attempts to replace copied data or submit task lists.
        allowed = {*self.fields, "csrfmiddlewaretoken"}
        repeated = hasattr(self.data, "lists") and any(len(values) != 1 for _, values in self.data.lists())
        if set(self.data) - allowed or repeated:
            raise ValidationError(ERRORS["invalid"])
        return data


# US-301, US-303, US-305 — Keep the selected definition and any conflicting calendar days
# alongside the posted preview.
class CreateForm(ActivityForm):
    dates = forms.CharField(label="Startdatums", help_text="Kies datums of typ ze als dd/mm/jjjj, gescheiden door komma’s.")
    start_time = clock("Starttijd")
    end_time = clock("Eindtijd")
    overnight = forms.BooleanField(label="Eindigt de volgende dag", required=False)
    preview = forms.CharField(widget=forms.HiddenInput, required=False)

    # US-301, US-303, US-305 — Keep the selected source separate from posted values and collect
    # conflicts for calendar highlighting.
    def __init__(self, *args, source, **kwargs):
        self.source = source
        self.conflicts = []
        super().__init__(*args, **kwargs)

    # US-303 — Repeated clicks or typed duplicates produce a single occurrence per start day in
    # chronological order.
    def clean_dates(self):
        dates = set()
        for raw in self.cleaned_data["dates"].split(","):
            try:
                dates.add(datetime.strptime(raw.strip(), "%d/%m/%Y").date())
            except ValueError:
                raise ValidationError("Ongeldige datum: %(date)s", params={"date": raw})
        return sorted(dates)

    # US-301, US-303 — Check the shared times on every date because a clock transition or
    # collision can affect just one occurrence.
    def clean(self):
        data = super().clean()
        if self.errors or self.source is None:
            return data
        # US-303 / Q-012: validate every selected day before inserting anything.
        intervals, errors = [], []
        for first in data["dates"]:
            try:
                last = first + timedelta(days=int(data["overnight"]))
                intervals.append(interval(self.source.pk, first, data["start_time"], last, data["end_time"]))
            except (ValidationError, OverflowError) as exc:
                label = first.strftime("%d/%m/%Y")
                self.conflicts.append(label)
                errors.append(f"{label} · {ERRORS[getattr(exc, 'code', 'invalid')]}")
        if errors:
            self.add_error("dates", errors)
        data["intervals"] = intervals
        return data


# US-302, US-304 — Exclude the edited occurrence from duplicate detection while keeping its
# original definition ID.
class MoveForm(ActivityForm):
    start_date = day("Startdatum")
    start_time = clock("Starttijd")
    end_date = day("Einddatum")
    end_time = clock("Eindtijd")

    # US-302, US-304 — Retain the saved occurrence for identity and duplicate checks during a
    # move.
    def __init__(self, *args, activity, **kwargs):
        self.activity = activity
        super().__init__(*args, **kwargs)

    # US-302, US-304 — Validate both local endpoints against the original type, even if its
    # definition was removed.
    def clean(self):
        data = super().clean()
        if not self.errors:
            try:
                data["interval"] = interval(
                    self.activity.definition_id, data["start_date"], data["start_time"],
                    data["end_date"], data["end_time"], current=self.activity.pk,
                )
            except ValidationError as exc:
                self.add_error("end_time", ERRORS[exc.code])
            except OverflowError:
                self.add_error("start_date", ERRORS["invalid"])
        return data


# US-302, US-306 — Validate the spelling and storage range here. Only the service knows the
# current number of occupants.
class StaffingForm(ActivityForm):
    required = forms.IntegerField(
        label="Vereiste bezetting", min_value=1, max_value=9223372036854775807,
        error_messages=dict.fromkeys(("invalid", "required", "min_value", "max_value"), ERRORS["positive"]),
    )

    # US-306 — Require decimal digits even when Django could coerce the submitted value to an
    # integer.
    def clean_required(self):
        if not self.data["required"].strip().isdecimal():
            raise ValidationError(ERRORS["positive"])
        return self.cleaned_data["required"]

    # US-306 — Return the live minimum to the field so the coordinator can correct a stale
    # proposal.
    def below_actual(self, filled):
        people = "is al 1 vrijwilliger" if filled == 1 else f"zijn al {filled} vrijwilligers"
        self.add_error("required", f"Er {people} ingepland. Vul minstens {filled} in.")
