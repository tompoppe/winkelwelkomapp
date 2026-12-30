# S50 · Assignment warnings · Planning

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Coordinator outside assistance

**Route or context** — `Checked schedule with warning_task and who`

## Layout

The origin link precedes the assignment card. A warning count introduces issue explanations and related links. Change actions precede Terug naar planning.

## Behaviour

Open the occupant count or a related assignment. Show the person, task, interval, coverage and every applicable issue. Follow related links across scope boundaries. Return without changing anything or open a replacement or removal review. A resolved item shows an empty message.

**Story references** — [UX-505](UX-505-review-assignment-conflicts.md) · [UX-504](UX-504-check-availability-and-monthly-commitments.md) · [UX-502](UX-502-remove-or-replace-a-volunteer.md)

**Implementation** — [warnings.html](../../../../src/templates/planning/warnings.html) · [views.py](../../../../src/volunteers/views.py) · [overview.py](../../../../src/planning/overview.py)

## Desktop

![Assignment warnings · Planning — desktop](../Wireframes/S50-warning-desktop.svg)

## Mobile

![Assignment warnings · Planning — mobile](../Wireframes/S50-warning-mobile.svg)
