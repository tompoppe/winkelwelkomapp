from django.core.exceptions import ValidationError
from django.db import models, transaction

from activities.models import MannedActivityTask
from volunteers.models import Eligibility, Volunteer


class Assignment(models.Model):
    """US-103 protects linked profiles even after US-105 role removal."""

    task = models.ForeignKey(MannedActivityTask, related_name="assignments", on_delete=models.CASCADE)
    volunteer = models.ForeignKey(Volunteer, related_name="assignments", on_delete=models.PROTECT)

    class Meta:
        unique_together = ("task", "volunteer")

    @transaction.atomic
    def save(self, *args, **kwargs):
        # US-104 AC-06 / BR-005: only new or changed links need current eligibility.
        if self._state.adding or not Assignment.objects.filter(
            pk=self.pk, task=self.task, volunteer=self.volunteer
        ).exists():
            if not Eligibility.objects.filter(
                volunteer=self.volunteer, task_id=self.task.definition_id
            ).exists():
                raise ValidationError("Niet inzetbaar voor deze taak.", code="ineligible")
            # US-306: a cached task may predate a reduction in required staffing.
            current = MannedActivityTask.objects.get(pk=self.task_id)
            others = current.assignments.exclude(pk=self.pk).values("volunteer_id").distinct()
            if others.count() >= current.number_of_volunteers:
                raise ValidationError("Deze taak is volledig bezet.", code="full")
        super().save(*args, **kwargs)
