from django.contrib.auth.base_user import AbstractBaseUser, BaseUserManager
from django.contrib.auth.models import PermissionsMixin
from django.core.exceptions import ValidationError
from django.db import models
from django.utils.crypto import salted_hmac


def identity(value):
    """Q-006: Unicode-aware comparison, independent of SQLite's ASCII collation."""
    return value.strip().casefold()


def reservation(value):
    # US-103 AC-08: retain no plaintext copy of a removed identity.
    return salted_hmac("accounts.reservation", identity(value), algorithm="sha256").hexdigest()


class Reservation(models.Model):
    name = models.CharField(max_length=64, unique=True)
    email = models.CharField(max_length=64, unique=True)


class UserManager(BaseUserManager):
    def get_by_natural_key(self, username):
        return self.get(email_key=identity(username))

    def create_user(self, email, password=None, **fields):
        user = self.model(email=email, **fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password, **fields):
        fields.setdefault("is_superuser", True)
        if not fields["is_superuser"]:
            raise ValueError("A superuser must have is_superuser=True.")
        return self.create_user(email, password, **fields)


class User(AbstractBaseUser, PermissionsMixin):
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

    class Meta:
        permissions = [
            ("manage_accounts", "Manage registrations, roles and accounts"),
            ("personal", "Use personal volunteer functions"),
            ("directory", "View volunteer profiles"),
            ("assist", "Assist a volunteer"),
            ("schedule", "View planning and assignments"),
        ]

    def _get_session_auth_hash(self, secret=None):
        # US-111 AC-08: an old cookie stays invalid even after role restoration.
        return salted_hmac(
            "accounts.User.session", f"{self.password}:{self.session_version}",
            secret=secret, algorithm="sha256",
        ).hexdigest()

    def __str__(self):
        return f"User #{self.pk}"


class Coordinator(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)


class Administrator(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)


class ResetLink(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    digest = models.CharField(max_length=64, unique=True)
    issued = models.DateTimeField(auto_now_add=True)
