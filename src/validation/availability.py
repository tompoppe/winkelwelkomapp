"""BR-007 availability-only view of the shared planning validation."""
from dataclasses import dataclass
from datetime import date

from .planning import Category, PlanningSnapshot


@dataclass(frozen=True)
class AvailabilityWarning:
    volunteer_id: int
    start_date: date
    assignment_ids: tuple[int, ...]


def availability_warnings():
    warnings = PlanningSnapshot.load().validate().warnings
    results = [
        AvailabilityWarning(
            warning.volunteer_id, warning.assignments[0].task.day,
            tuple(sorted(pk for item in warning.assignments for pk in item.reference_ids)),
        )
        for warning in warnings if warning.category == Category.UNAVAILABLE
    ]
    return sorted(results, key=lambda warning: (warning.start_date, warning.volunteer_id))
