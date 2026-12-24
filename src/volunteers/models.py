from django.db import models

from accounts.models import User
from activities.models import ActivityTaskDefinition


class Volunteer(models.Model):
    # US-104/105: identity is shared. Role removal never deletes this profile.
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    tasks = models.ManyToManyField(ActivityTaskDefinition, through="Eligibility")

    @classmethod
    def current(cls):
        # Only personal work and assistance require a current Volunteer role.
        return cls.objects.select_related("user").filter(
            user__is_active=True, user__status=User.Status.APPROVED,
            user__groups__name="Volunteer",
        )


class Eligibility(models.Model):
    volunteer = models.ForeignKey(Volunteer, on_delete=models.CASCADE)
    task = models.ForeignKey(ActivityTaskDefinition, on_delete=models.DO_NOTHING,
                             db_constraint=False)

    class Meta:
        unique_together = ("volunteer", "task")


class VolunteerAvailabilityList(models.Model):
    volunteer = models.OneToOneField(Volunteer, related_name="availability", on_delete=models.CASCADE)


class AvailableDate(models.Model):
    availability = models.ForeignKey(VolunteerAvailabilityList, related_name="dates",
                                     on_delete=models.CASCADE)
    date = models.DateField()

    class Meta:
        unique_together = ("availability", "date")
        ordering = ["date"]


class MonthLimit(models.Model):
    # US-106/107: absence and zero have different meanings.
    availability = models.ForeignKey(VolunteerAvailabilityList, related_name="limits",
                                     on_delete=models.CASCADE)
    month = models.DateField()
    days = models.PositiveIntegerField()

    class Meta:
        unique_together = ("availability", "month")
        constraints = [
            models.CheckConstraint(condition=models.Q(month__day=1), name="month_start")
        ]
