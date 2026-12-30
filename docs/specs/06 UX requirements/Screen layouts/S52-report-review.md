# S52 · Planningsrapport · review

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Coordinator outside assistance

**Route or context** — `/planning/report/?check=1 with dates`

## Layout

The period editor stays above the checked interval, timestamp, scope explanation, totals and warning groups. The generation and return actions follow.

## Behaviour

Review timestamp, counts and categories independently of overview filters. Links open read-only warning detail. Rapport aanmaken rechecks the schedule. Unchanged data produces the temporary PDF even with open places or warnings. A failed final check or generation offers retry.

**Story references** — [UX-601](UX-601-generate-a-planning-report.md) · [UX-504](UX-504-check-availability-and-monthly-commitments.md) · [UX-602](UX-602-download-a-planning-report.md)

**Implementation** — [report.html](../../../../src/templates/reporting/report.html) · [views.py](../../../../src/reporting/views.py)

## Desktop

![Planningsrapport · review — desktop](../Wireframes/S52-report-review-desktop.svg)

## Mobile

![Planningsrapport · review — mobile](../Wireframes/S52-report-review-mobile.svg)
