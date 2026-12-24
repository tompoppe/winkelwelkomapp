from django import forms
from django.core.signing import Signer

from activities.models import ActivityTaskDefinition


class AvailabilityForm(forms.Form):
    date = forms.DateField(label="Datum", widget=forms.DateInput(attrs={"placeholder": "dd/mm/jjjj"}))
    available = forms.ChoiceField(label="Beschikbaarheid", choices=[
        ("yes", "Beschikbaar"), ("no", "Niet beschikbaar")
    ])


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

    def __init__(self, *args, volunteer, **kwargs):
        super().__init__(*args, **kwargs)
        # Bind the rendered set to this profile, independent of display names.
        ids = self.fields["tasks"].queryset.order_by("pk").values_list("pk", flat=True)
        self.initial["configuration"] = Signer().signature(f"{volunteer.pk}:{list(ids)}")

    def clean(self):
        data = super().clean()
        if data.get("configuration") and data["configuration"] != self.initial["configuration"]:
            raise forms.ValidationError(self.stale)
        return data


MONTH_ERROR = "Kies een geldige maand en jaar."
DAYS_ERROR = "Vul een geheel getal van 0 of meer in."


class PeriodForm(forms.Form):
    month = forms.DateField(
        label="Maand en jaar", input_formats=["%Y-%m"],
        widget=forms.DateInput(format="%Y-%m", attrs={"type": "month", "placeholder": "jjjj-mm"}),
        error_messages={"required": MONTH_ERROR, "invalid": MONTH_ERROR},
    )


class LimitForm(forms.Form):
    days = forms.IntegerField(
        label="Maximum per maand", min_value=0,
        help_text="Vul het maximale aantal werkdagen in. 0 betekent geen werkdagen.",
        error_messages=dict.fromkeys(("required", "invalid", "min_value"), DAYS_ERROR),
    )

    def clean_days(self):
        # IntegerField also accepts decimal spellings such as 1.0.
        if not self.data["days"].strip().isdecimal():
            raise forms.ValidationError(DAYS_ERROR)
        return self.cleaned_data["days"]


FORMS = {"availability": AvailabilityForm, "tasks": TasksForm, "limits": LimitForm}
SAVED = {
    "availability": "Beschikbaarheid opgeslagen voor {name} op {date}.",
    "tasks": "Taken opgeslagen voor {name}.",
    "remove": "Maandlimiet verwijderd voor {name} voor {month}.",
    "limits": "Maandlimiet opgeslagen voor {name} voor {month}.",
}
