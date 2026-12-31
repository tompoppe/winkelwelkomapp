"""Technical provisioning, architecture §7.1. No credentials in fixtures."""
import secrets

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from accounts.models import User
from accounts.roles import grant


# US-102, US-104, US-111 — Provision the first reviewer without needing an existing approver. Use
# the same profile creation path as later grants.
class Command(BaseCommand):
    help = "Create an approved application Administrator and print a generated password once."

    # US-102, US-104, US-111 — Accept the first administrator's identity only. The command
    # generates the password.
    def add_arguments(self, parser):
        parser.add_argument("--email", required=True)
        parser.add_argument("--name", required=True)

    # US-102, US-104, US-111 — Create and grant access in one transaction so competing bootstrap
    # attempts cannot both succeed.
    def handle(self, *args, **options):
        with transaction.atomic():
            if User.objects.filter(groups__name="Administrator").exists():
                raise CommandError("An Administrator already exists.")
            password = secrets.token_urlsafe(24)
            user = User.objects.create_user(
                options["email"], password, name=options["name"], status=User.Status.APPROVED
            )
            grant(user, "Administrator")
        self.stdout.write(password)
