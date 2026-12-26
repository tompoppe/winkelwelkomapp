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


def clock(label):
    return forms.TimeField(label=label, input_formats=["%H:%M"],
                           widget=forms.TimeInput(format="%H:%M", attrs={"placeholder": "uu:mm"}),
                           error_messages={"required": MISSING, "invalid": "Vul een geldige tijd in (uu:mm)."})


def day(label):
    return forms.DateField(label=label, widget=forms.DateInput(format="%d/%m/%Y",
                           attrs={"placeholder": "dd/mm/jjjj"}), error_messages={"required": MISSING})


class ActivityForm(forms.Form):
    def clean(self):
        data = super().clean()
        # US-302/305: reject attempts to replace copied data or submit task lists.
        allowed = {*self.fields, "csrfmiddlewaretoken"}
        repeated = hasattr(self.data, "lists") and any(len(values) != 1 for _, values in self.data.lists())
        if set(self.data) - allowed or repeated:
            raise ValidationError(ERRORS["invalid"])
        return data


class CreateForm(ActivityForm):
    dates = forms.CharField(label="Startdatums", help_text="Kies datums of typ ze als dd/mm/jjjj, gescheiden door komma’s.")
    start_time = clock("Starttijd")
    end_time = clock("Eindtijd")
    overnight = forms.BooleanField(label="Eindigt de volgende dag", required=False)
    preview = forms.CharField(widget=forms.HiddenInput, required=False)

    def __init__(self, *args, source, **kwargs):
        self.source = source
        self.conflicts = []
        super().__init__(*args, **kwargs)

    def clean_dates(self):
        dates = set()
        for raw in self.cleaned_data["dates"].split(","):
            try:
                dates.add(datetime.strptime(raw.strip(), "%d/%m/%Y").date())
            except ValueError:
                raise ValidationError("Ongeldige datum: %(date)s", params={"date": raw})
        return sorted(dates)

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


class MoveForm(ActivityForm):
    start_date = day("Startdatum")
    start_time = clock("Starttijd")
    end_date = day("Einddatum")
    end_time = clock("Eindtijd")

    def __init__(self, *args, activity, **kwargs):
        self.activity = activity
        super().__init__(*args, **kwargs)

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


class StaffingForm(ActivityForm):
    required = forms.IntegerField(
        label="Vereiste bezetting", min_value=1, max_value=9223372036854775807,
        error_messages=dict.fromkeys(("invalid", "required", "min_value", "max_value"), ERRORS["positive"]),
    )

    def clean_required(self):
        if not self.data["required"].strip().isdecimal():
            raise ValidationError(ERRORS["positive"])
        return self.cleaned_data["required"]

    def below_actual(self, filled):
        people = "is al 1 vrijwilliger" if filled == 1 else f"zijn al {filled} vrijwilligers"
        self.add_error("required", f"Er {people} ingepland. Vul minstens {filled} in.")
