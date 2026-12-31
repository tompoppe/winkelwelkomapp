from django.db import models


# US-201, US-305, US-306, US-501, US-502 — The same definition supplies the default staffing for
# new tasks and the eligibility key for assignments.
class ActivityTaskDefinition(models.Model):
    """Reusable eligibility targets for US-104, US-106/107 and US-110."""

    name = models.TextField(unique=True)
    retired = models.BooleanField(default=False, db_default=False)
    definition = models.TextField()
    number_of_volunteers = models.PositiveIntegerField(default=1)

    # US-305, US-306 — BR-003 requires a positive staffing default even for configuration entered
    # outside the application.
    class Meta:
        ordering = ["name"]
        constraints = [
            models.CheckConstraint(condition=models.Q(number_of_volunteers__gt=0),
                                   name="positive_default_staffing")
        ]

    # US-106, US-107, US-110, US-201 — Use the configured name as the eligibility checkbox label.
    def __str__(self):
        return self.name


# US-301, US-305 — The task set is a template for future occurrences. Changes do not propagate to
# existing copies.
class ActivityDefinition(models.Model):
    retired = models.BooleanField(default=False, db_default=False)  # US-301 / Q-010
    name = models.TextField(unique=True)
    description = models.TextField()
    tasks = models.ManyToManyField(ActivityTaskDefinition)


# US-301, US-303, US-304, US-308 — Each selected start creates an independently movable and
# deletable occurrence.
class Activity(models.Model):
    # BR-002: retain the original identity and snapshot even after config removal.
    definition = models.ForeignKey(ActivityDefinition, on_delete=models.DO_NOTHING,
                                  db_constraint=False)
    name = models.TextField()
    description = models.TextField()
    start = models.DateTimeField()
    end = models.DateTimeField()

    # US-307, US-503, US-601, US-603 — Sum each task's shortfall separately so surplus staffing
    # cannot offset another vacancy.
    @property
    def total_unfilled(self):
        # US-307: each task contributes its own shortage, including unstaffed tasks.
        return sum(task.unfilled for task in self.tasks.all())

    # US-301, US-303, US-304 — BR-002 permits repeated use of a type but forbids identical
    # intervals and nonpositive durations.
    class Meta:
        ordering = ["start", "pk"]
        constraints = [
            models.CheckConstraint(condition=models.Q(end__gt=models.F("start")),
                                   name="positive_duration"),
            models.UniqueConstraint(fields=["definition", "start", "end"],
                                    name="unique_activity"),
        ]


# US-305, US-306, US-501, US-502 — Staffing belongs to this occurrence. The retained definition
# ID connects it to volunteer eligibility.
class MannedActivityTask(models.Model):
    activity = models.ForeignKey(Activity, related_name="tasks", on_delete=models.CASCADE)
    definition = models.ForeignKey(ActivityTaskDefinition, on_delete=models.DO_NOTHING,
                                  db_constraint=False)
    name = models.TextField()
    description = models.TextField()
    number_of_volunteers = models.PositiveIntegerField()

    # US-305, US-306 — Each scheduled occurrence owns one positive staffing requirement per task
    # definition.
    class Meta:
        constraints = [
            models.CheckConstraint(condition=models.Q(number_of_volunteers__gt=0),
                                   name="positive_staffing"),
            models.UniqueConstraint(fields=["activity", "definition"],
                                    name="one_task_per_definition"),
        ]

    # US-302, US-306, US-307, US-501, US-502, US-503, US-505, US-601, US-603, US-604 — Count each
    # volunteer once per task even if imported data repeats a placement.
    @property
    def filled(self):
        return len({a.volunteer_id for a in self.assignments.all()})

    # US-302, US-307, US-501, US-502, US-503, US-504, US-505, US-601, US-603, US-604 — Keep every
    # row ID for confirmation while displaying each occupant once.
    @property
    def occupants(self):
        # UX-502: show one set of actions per logical assignment.
        people = {}
        for link in self.assignments.all():
            person = people.setdefault(link.volunteer_id, {"volunteer": link.volunteer, "ids": []})
            person["ids"].append(link.pk)
        return list(people.values())

    # US-307, US-505 — A discrepancy between row count and headcount signals duplicate
    # references.
    @property
    def repeated(self):
        return len(self.assignments.all()) > self.filled

    # US-302, US-306, US-307, US-501, US-502, US-503, US-601, US-603, US-604 — Clamp legacy
    # overstaffing to zero vacancies before summing across tasks.
    @property
    def unfilled(self):
        return max(0, self.number_of_volunteers - self.filled)
