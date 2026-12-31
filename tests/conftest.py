from datetime import timedelta

import pytest
from django.utils import timezone

from accounts.models import User
from accounts.roles import grant
from activities.models import ActivityDefinition, Activity, MannedActivityTask


# US-102, US-104, US-111 — Start approved but without grants so tests must explicitly choose the
# actor's roles.
@pytest.fixture
def person():
    return User.objects.create_user("test@example.org", "test-access-42!", name="Jos",
                                    status=User.Status.APPROVED)


# US-103, US-104, US-105 — Create an application administrator through the production grant path
# to exercise last-administrator checks.
@pytest.fixture
def admin():
    user = User.objects.create_user("admin@example.org", name="Anna", status=User.Status.APPROVED)
    grant(user, "Administrator")
    return user


# US-305, US-306, US-501, US-502 — Copy just the cashier task from the provisioned type to
# isolate a single staffing requirement.
@pytest.fixture
def task():
    source = ActivityDefinition.objects.get(name="Winkelopening")
    start = timezone.now()
    activity = Activity.objects.create(
        definition=source, name=source.name, description=source.description,
        start=start, end=start + timedelta(hours=2),
    )
    work = source.tasks.get(name="Kassa")
    return MannedActivityTask.objects.create(
        activity=activity, definition=work, name=work.name,
        description=work.definition, number_of_volunteers=work.number_of_volunteers,
    )
