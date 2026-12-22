from django import forms

from activities.models import ActivityTaskDefinition


class AvailabilityForm(forms.Form):
    date = forms.DateField(label="Datum", widget=forms.DateInput(attrs={"placeholder": "dd/mm/jjjj"}))
    available = forms.ChoiceField(label="Beschikbaarheid", choices=[
        ("yes", "Beschikbaar"), ("no", "Niet beschikbaar")
    ])


class TasksForm(forms.Form):
    tasks = forms.ModelMultipleChoiceField(
        label="Inzetbaar voor", required=False, queryset=ActivityTaskDefinition.objects.all(),
        widget=forms.CheckboxSelectMultiple,
    )


class LimitForm(forms.Form):
    month = forms.DateField(label="Maand en jaar", input_formats=["%Y-%m"],
                            widget=forms.DateInput(format="%Y-%m", attrs={"type": "month"}))
    days = forms.IntegerField(label="Maximum per maand", min_value=0, required=False,
                              help_text="Laat leeg voor geen maandlimiet. 0 betekent geen werkdagen.")


FORMS = {"availability": AvailabilityForm, "tasks": TasksForm, "limits": LimitForm}
SAVED = {
    "availability": "Beschikbaarheid opgeslagen voor {name} op {date}.",
    "tasks": "Taken opgeslagen voor {name}.",
    "limits": "Maandlimiet opgeslagen voor {name} voor {month}.",
}
