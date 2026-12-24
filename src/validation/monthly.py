from dataclasses import dataclass


@dataclass(frozen=True)
class MonthlyComparison:
    assigned: int
    maximum: int

    @property
    def exceeded(self):
        return self.assigned > self.maximum

    @property
    def difference(self):
        return abs(self.maximum - self.assigned)
