from django.contrib.auth.base_user import AbstractBaseUser, BaseUserManager
from django.contrib.auth.models import PermissionsMixin
from django.core.exceptions import ValidationError
from django.db import models
from django.utils.crypto import salted_hmac


# US-101, US-103, US-107, US-111, US-112 — Use the same comparison key for registration,
# reservations, directory searches, login and recovery while retaining the display spelling.
def identity(value):
    """Q-006: Unicode-aware comparison, independent of SQLite's ASCII collation."""
    return value.strip().casefold()


# US-101, US-103 — Registration computes the same digest to check a proposed identity against
# previous anonymisations.
def reservation(value):
    # US-103 AC-08: retain no plaintext copy of a removed identity.
    return salted_hmac("accounts.reservation", identity(value), algorithm="sha256").hexdigest()


# US-101, US-103 — Independent uniqueness lets either former identifier block reuse after
# anonymisation.
class Reservation(models.Model):
    name = models.CharField(max_length=64, unique=True)
    email = models.CharField(max_length=64, unique=True)


# US-101, US-111 — Keep registration and Django authentication on the same custom account model.
class UserManager(BaseUserManager):
    # US-111 — Django passes the login email as the natural key, including any case variations.
    def get_by_natural_key(self, username):
        return self.get(email_key=identity(username))

    # US-101 — New registrations inherit pending status. The administrator bootstrap supplies its
    # own status.
    def create_user(self, email, password=None, **fields):
        user = self.model(email=email, **fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    # Support Django's superuser command independently of application administrator membership.
    def create_superuser(self, email, password, **fields):
        fields.setdefault("is_superuser", True)
        if not fields["is_superuser"]:
            raise ValueError("A superuser must have is_superuser=True.")
        return self.create_user(email, password, **fields)


# US-101, US-102, US-103, US-104, US-105, US-108, US-111, US-112 — One identity can hold multiple
# profiles. Approval and current group membership jointly determine access.
class User(AbstractBaseUser, PermissionsMixin):
    # US-101, US-102, US-104, US-111, US-112 — Q-004 separates registration review from role
    # assignment and eligibility for recovery.
    class Status(models.TextChoices):
        PENDING = "pending", "In afwachting van goedkeuring"
        APPROVED = "approved", "Goedgekeurd"
        REJECTED = "rejected", "Afgewezen"

    name = models.TextField(unique=True)
    name_key = models.TextField(unique=True, editable=False)
    email_key = models.TextField(unique=True, editable=False)
    status = models.CharField(max_length=8, choices=Status, default=Status.PENDING)
    session_version = models.PositiveIntegerField(default=0)
    email = models.EmailField(unique=True)
    is_active = models.BooleanField(default=True)
    objects = UserManager()
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["name"]

    # US-101, US-102, US-103, US-105, US-111, US-112 — Full saves rebuild identity keys. Include
    # the corresponding key in update_fields when changing a name or email.
    def save(self, *args, **kwargs):
        self.name = self.name.strip()
        self.email = self.email.strip()
        self.name_key = identity(self.name)
        self.email_key = identity(self.email)
        self.email = self._meta.get_field("email").clean(self.email, self)
        if not self.name.strip():
            raise ValidationError({"name": "Vul een naam in."})
        if not self.password:
            self.set_unusable_password()
        super().save(*args, **kwargs)

    # US-104, US-105, US-110, US-111 — BR-010 groups these grants by application role during
    # provisioning.
    class Meta:
        permissions = [
            ("manage_accounts", "Manage registrations, roles and accounts"),
            ("personal", "Use personal volunteer functions"),
            ("directory", "View user profiles"),
            ("assist", "Assist a volunteer"),
            ("schedule", "View planning and assignments"),
        ]

    # US-105, US-111, US-112 — Both a password change and loss of the final role invalidate
    # existing sessions.
    def _get_session_auth_hash(self, secret=None):
        # US-111 AC-08: an old cookie stays invalid even after role restoration.
        return salted_hmac(
            "accounts.User.session", f"{self.password}:{self.session_version}",
            secret=secret, algorithm="sha256",
        ).hexdigest()

    # US-103 — Keep names and email addresses out of the default object label.
    def __str__(self):
        return f"User #{self.pk}"


# US-104, US-105, US-107, US-110 — Preserve the coordinator profile across revocation. Current
# membership determines access.
class Coordinator(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)


# US-104, US-105, US-107 — Keep a stable administrator profile even when the role is removed.
class Administrator(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)


# US-112 — Each request has its own expiry clock. A successful reset consumes every outstanding
# link for the account.
class ResetLink(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    digest = models.CharField(max_length=64, unique=True)
    issued = models.DateTimeField(auto_now_add=True)
