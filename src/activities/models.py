from django.db import models


class ActivityTaskDefinition(models.Model):
    """Reusable eligibility targets for US-104, US-106/107 and US-110."""

    name = models.TextField(unique=True)
    retired = models.BooleanField(default=False, db_default=False)
    definition = models.TextField()
    number_of_volunteers = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ["name"]
        constraints = [
            models.CheckConstraint(condition=models.Q(number_of_volunteers__gt=0),
                                   name="positive_default_staffing")
        ]

    def __str__(self):
        return self.name


class ActivityDefinition(models.Model):
    retired = models.BooleanField(default=False, db_default=False)  # US-301 / Q-010
    name = models.TextField(unique=True)
    description = models.TextField()
    tasks = models.ManyToManyField(ActivityTaskDefinition)


class Activity(models.Model):
    # BR-002: retain the original identity and snapshot even after config removal.
    definition = models.ForeignKey(ActivityDefinition, on_delete=models.DO_NOTHING,
                                  db_constraint=False)
    name = models.TextField()
    description = models.TextField()
    start = models.DateTimeField()
    end = models.DateTimeField()

    @property
    def total_unfilled(self):
        # US-307: each task contributes its own shortage, including unstaffed tasks.
        return sum(task.unfilled for task in self.tasks.all())

    class Meta:
        ordering = ["start", "pk"]
        constraints = [
            models.CheckConstraint(condition=models.Q(end__gt=models.F("start")),
                                   name="positive_duration"),
            models.UniqueConstraint(fields=["definition", "start", "end"],
                                    name="unique_activity"),
        ]


class MannedActivityTask(models.Model):
    activity = models.ForeignKey(Activity, related_name="tasks", on_delete=models.CASCADE)
    definition = models.ForeignKey(ActivityTaskDefinition, on_delete=models.DO_NOTHING,
                                  db_constraint=False)
    name = models.TextField()
    description = models.TextField()
    number_of_volunteers = models.PositiveIntegerField()

    class Meta:
        constraints = [
            models.CheckConstraint(condition=models.Q(number_of_volunteers__gt=0),
                                   name="positive_staffing"),
            models.UniqueConstraint(fields=["activity", "definition"],
                                    name="one_task_per_definition"),
        ]

    # US-306/307: persistent links are unique, but imported duplicate references
    # must still raise a warning without inflating the number of people.
    @property
    def filled(self):
        return len({a.volunteer_id for a in self.assignments.all()})

    @property
    def occupants(self):
        # UX-502: show one set of actions per logical assignment.
        people = {}
        for link in self.assignments.all():
            person = people.setdefault(link.volunteer_id, {"volunteer": link.volunteer, "ids": []})
            person["ids"].append(link.pk)
        return list(people.values())

    @property
    def repeated(self):
        return len(self.assignments.all()) > self.filled

    @property
    def unfilled(self):
        return max(0, self.number_of_volunteers - self.filled)
