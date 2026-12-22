from django import forms
from django.contrib.auth.password_validation import validate_password

from . import copy
from .models import User, Reservation, identity, reservation


class EmailForm(forms.Form):
    email = forms.EmailField(label=copy.EMAIL, max_length=254,
                             widget=forms.EmailInput(attrs={"autocomplete": "username"}))


def password(label, autocomplete="new-password"):
    return forms.CharField(label=label, strip=False,
                           widget=forms.PasswordInput(attrs={"autocomplete": autocomplete}))


class LoginForm(EmailForm):
    password = password(copy.PASSWORD, "current-password")


class RegistrationForm(EmailForm):
    field_order = ["name", "email", "password"]
    name = forms.CharField(label=copy.NAME, widget=forms.TextInput(attrs={"autocomplete": "name"}))
    password = password(copy.PASSWORD)

    def clean_name(self):
        value = self.cleaned_data["name"]
        if (User.objects.filter(name_key=identity(value)).exists()
                or Reservation.objects.filter(name=reservation(value)).exists()):
            raise forms.ValidationError(copy.TAKEN)
        return value

    def clean_email(self):
        value = self.cleaned_data["email"]
        if (User.objects.filter(email_key=identity(value)).exists()
                or Reservation.objects.filter(email=reservation(value)).exists()):
            raise forms.ValidationError(copy.CONFLICT)
        return value

    def clean_password(self):
        value = self.cleaned_data["password"]
        validate_password(value, User(email=self.cleaned_data.get("email", "")))
        return value


class ResetForm(forms.Form):
    new = password(copy.NEW)
    repeat = password(copy.REPEAT)

    def __init__(self, user, *args, **kwargs):
        self.user = user
        super().__init__(*args, **kwargs)

    def clean_new(self):
        validate_password(self.cleaned_data["new"], self.user)
        return self.cleaned_data["new"]

    def clean(self):
        data = super().clean()
        if data.get("new") and data.get("repeat") and data["new"] != data["repeat"]:
            self.add_error("repeat", copy.MISMATCH)
