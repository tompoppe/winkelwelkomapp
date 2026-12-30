# S54 · Assignment warnings · report

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Coordinator outside assistance

**Route or context** — `Report review with warning_task and who`

## Layout

The report return link precedes the assignment, coverage and warning details. Terug naar planning follows the issues.

## Behaviour

Inspect a warning or related assignment within report review. The return link restores report results. Replacement and removal controls are omitted in this context. The report period remains the reference for out-of-period labels.

**Story references** — [UX-601](UX-601-generate-a-planning-report.md) · [UX-505](UX-505-review-assignment-conflicts.md)

**Implementation** — [warnings.html](../../../../src/templates/planning/warnings.html) · [views.py](../../../../src/reporting/views.py)

## Desktop

![Assignment warnings · report — desktop](../Wireframes/S54-report-warning-desktop.svg)

## Mobile

![Assignment warnings · report — mobile](../Wireframes/S54-report-warning-mobile.svg)
