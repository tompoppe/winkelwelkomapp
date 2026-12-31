from datetime import timedelta

import pytest
from django.utils import timezone

from accounts.models import User
from accounts.roles import grant
from activities.models import ActivityDefinition, Activity, MannedActivityTask


# US-101–US-112, US-201–US-203, US-301–US-308, US-401–US-403, US-501–US-505, US-601–US-604 —
# Start approved without grants so each scenario chooses the actor’s roles.
@pytest.fixture
def person():
    return User.objects.create_user("test@example.org", "test-access-42!", name="Jos",
                                    status=User.Status.APPROVED)


# US-101–US-112, US-201–US-203, US-301–US-308, US-401–US-403, US-501–US-505, US-601–US-604 —
# Use the production grant path to exercise last-administrator checks.
@pytest.fixture
def admin():
    user = User.objects.create_user("admin@example.org", name="Anna", status=User.Status.APPROVED)
    grant(user, "Administrator")
    return user


# US-103–US-107, US-109, US-110, US-201–US-203, US-305–US-307, US-401–US-403, US-501–US-505,
# US-601–US-604 — Copy the cashier task to isolate one staffing requirement.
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
