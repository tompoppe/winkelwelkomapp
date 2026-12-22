"""Technical provisioning, architecture §7.1. No credentials in fixtures."""
import secrets

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from accounts.models import User
from accounts.roles import grant


class Command(BaseCommand):
    help = "Create an approved application Administrator and print a generated password once."

    def add_arguments(self, parser):
        parser.add_argument("--email", required=True)
        parser.add_argument("--name", required=True)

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
