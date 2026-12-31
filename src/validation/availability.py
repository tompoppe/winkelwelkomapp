"""BR-007 availability-only view of the shared planning validation."""
from dataclasses import dataclass
from datetime import date

from .planning import Category, PlanningSnapshot


# US-401, US-402, US-403, US-504 — Group all unavailable starts for a person and Belgian date
# under BR-007.
@dataclass(frozen=True)
class AvailabilityWarning:
    volunteer_id: int
    start_date: date
    assignment_ids: tuple[int, ...]


# US-401, US-402, US-403, US-504 — Expose unavailable starts by person and day, expanding logical
# assignments back to all contributing database IDs.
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
