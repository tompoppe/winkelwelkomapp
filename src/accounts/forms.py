from django import forms
from django.contrib.auth.password_validation import validate_password

from . import copy
from .models import User, Reservation, identity, reservation


# US-101, US-111, US-112 — All public identity forms accept the same email format before looking
# up an account.
class EmailForm(forms.Form):
    email = forms.EmailField(label=copy.EMAIL, max_length=254,
                             widget=forms.EmailInput(attrs={"autocomplete": "username"}))


# US-101, US-111, US-112 — Whitespace forms part of the credential even though identity fields
# are trimmed.
def password(label, autocomplete="new-password"):
    return forms.CharField(label=label, strip=False,
                           widget=forms.PasswordInput(attrs={"autocomplete": autocomplete}))


# US-111 — Use current-password autocomplete so browsers offer an existing credential on sign-in.
class LoginForm(EmailForm):
    password = password(copy.PASSWORD, "current-password")


# US-101, US-103 — Check live keys and anonymised reservations separately for each field so the
# user can correct a conflict without learning its source.
class RegistrationForm(EmailForm):
    field_order = ["name", "email", "password"]
    name = forms.CharField(label=copy.NAME, widget=forms.TextInput(attrs={"autocomplete": "name"}))
    password = password(copy.PASSWORD)

    # US-101, US-103 — BR-013 reserves both active names and identities retired by anonymisation.
    def clean_name(self):
        value = self.cleaned_data["name"]
        if (User.objects.filter(name_key=identity(value)).exists()
                or Reservation.objects.filter(name=reservation(value)).exists()):
            raise forms.ValidationError(copy.TAKEN)
        return value

    # US-101, US-103 — Apply the same case-insensitive uniqueness policy to live and reserved
    # email addresses.
    def clean_email(self):
        value = self.cleaned_data["email"]
        if (User.objects.filter(email_key=identity(value)).exists()
                or Reservation.objects.filter(email=reservation(value)).exists()):
            raise forms.ValidationError(copy.CONFLICT)
        return value

    # US-101 — Pass the proposed email to Django's similarity checks before the account exists.
    def clean_password(self):
        value = self.cleaned_data["password"]
        validate_password(value, User(email=self.cleaned_data.get("email", "")))
        return value


# US-112 — Validate against the account identified by the link, which may differ from the
# signed-in user.
class ResetForm(forms.Form):
    new = password(copy.NEW)
    repeat = password(copy.REPEAT)

    # US-112 — Bind password validation to the account resolved from the reset token.
    def __init__(self, user, *args, **kwargs):
        self.user = user
        super().__init__(*args, **kwargs)

    # US-112 — Use the link owner's existing attributes for the password policy.
    def clean_new(self):
        validate_password(self.cleaned_data["new"], self.user)
        return self.cleaned_data["new"]

    # US-112 — Report a mismatch only if both fields passed their individual checks.
    def clean(self):
        data = super().clean()
        if data.get("new") and data.get("repeat") and data["new"] != data["repeat"]:
            self.add_error("repeat", copy.MISMATCH)
