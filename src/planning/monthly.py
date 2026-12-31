from django.db.models.functions import TruncDate
from django.utils import timezone


# US-106, US-107, US-110, US-203, US-604 — Clear ordering before DISTINCT so additional ordering
# columns cannot split a working day into multiple rows.
def assigned_days(volunteer, month):
    """BR-008 counts operational activity starts once per Belgian calendar day."""
    return volunteer.assignments.annotate(
        start_date=TruncDate("task__activity__start", tzinfo=timezone.get_default_timezone()),
    ).filter(
        start_date__year=month.year, start_date__month=month.month,
    ).order_by().values("start_date").distinct().count()
