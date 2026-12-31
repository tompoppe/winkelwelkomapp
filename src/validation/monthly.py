from dataclasses import dataclass


# US-203, US-501, US-502, US-504, US-601 — Construct only for a known maximum. The difference is
# unsigned, and exceeded supplies its direction.
@dataclass(frozen=True)
class MonthlyComparison:
    assigned: int
    maximum: int

    # US-203, US-501, US-502, US-504, US-601 — BR-008 permits exactly the maximum number of
    # working days.
    @property
    def exceeded(self):
        return self.assigned > self.maximum

    # US-203, US-501, US-502, US-504, US-601 — Return the magnitude for display. Callers use
    # exceeded to distinguish excess from remaining capacity.
    @property
    def difference(self):
        return abs(self.maximum - self.assigned)
