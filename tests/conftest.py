from datetime import timedelta

import pytest
from django.utils import timezone

from accounts.models import User
from accounts.roles import grant
from activities.models import ActivityDefinition, Activity, MannedActivityTask


@pytest.fixture
def person():
    return User.objects.create_user("test@example.org", "test-access-42!", name="Jos",
                                    status=User.Status.APPROVED)


@pytest.fixture
def admin():
    user = User.objects.create_user("admin@example.org", name="Anna", status=User.Status.APPROVED)
    grant(user, "Administrator")
    return user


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
