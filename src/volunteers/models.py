from django.db import models

from accounts.models import User
from activities.models import ActivityTaskDefinition


# US-104, US-105, US-106, US-107, US-110 — Separate profile identity from active membership so
# reinstatement preserves the volunteer's data.
class Volunteer(models.Model):
    # US-104/105: identity is shared. Role removal never deletes this profile.
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    tasks = models.ManyToManyField(ActivityTaskDefinition, through="Eligibility")

    # US-106, US-110, US-201, US-202, US-203, US-401, US-402, US-403, US-501, US-502, US-603,
    # US-604 — Require current membership for personal work, assistance and new placements.
    # Historical assignments can still reference retained profiles.
    @classmethod
    def current(cls):
        return cls.objects.select_related("user").filter(
            user__is_active=True, user__status=User.Status.APPROVED,
            user__groups__name="Volunteer",
        )


# US-201, US-501, US-502 — Preserve the task ID when configuration disappears so it can still
# match a scheduled copy.
class Eligibility(models.Model):
    volunteer = models.ForeignKey(Volunteer, on_delete=models.CASCADE)
    task = models.ForeignKey(ActivityTaskDefinition, on_delete=models.DO_NOTHING,
                             db_constraint=False)

    # US-201, US-501, US-502 — Allow one eligibility link per volunteer and reusable task.
    class Meta:
        unique_together = ("volunteer", "task")


# US-104, US-202, US-401, US-402, US-403 — Keep dates and monthly limits under the same profile
# across changes of role.
class VolunteerAvailabilityList(models.Model):
    volunteer = models.OneToOneField(Volunteer, related_name="availability", on_delete=models.CASCADE)


# US-401, US-402, US-403, US-504 — A date belongs to a volunteer independently of assignments.
# Withdrawing it can produce a warning on existing work.
class AvailableDate(models.Model):
    availability = models.ForeignKey(VolunteerAvailabilityList, related_name="dates",
                                     on_delete=models.CASCADE)
    date = models.DateField()

    # US-401, US-402, US-403 — Each available day appears once and reads return dates in calendar
    # order.
    class Meta:
        unique_together = ("availability", "date")
        ordering = ["date"]


# US-202, US-203, US-504 — Store one maximum per calendar month, keyed by its first day.
class MonthLimit(models.Model):
    # US-106/107: absence and zero have different meanings.
    availability = models.ForeignKey(VolunteerAvailabilityList, related_name="limits",
                                     on_delete=models.CASCADE)
    month = models.DateField()
    days = models.PositiveIntegerField()

    # US-202, US-203, US-504 — BR-008 uses a canonical first-of-month key so two maxima cannot
    # apply to the same month.
    class Meta:
        unique_together = ("availability", "month")
        constraints = [
            models.CheckConstraint(condition=models.Q(month__day=1), name="month_start")
        ]
