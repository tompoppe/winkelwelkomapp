# S51 · Planningsrapport · period

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Coordinator outside assistance

**Route or context** — `/planning/report/`

## Layout

Terug naar planning precedes Planningsrapport. Rapportperiode contains two dates, the calendar and Controleer planning.

## Behaviour

Start with the selected month, date range or single occurrence’s Belgian start day. Edit both dates or use the calendar. Controleer planning reviews all starts in the inclusive range. An empty period asks for different dates. Invalid input and failed checks do not produce a PDF.

**Story references** — [UX-601](UX-601-generate-a-planning-report.md)

**Implementation** — [report.html](../../../../src/templates/reporting/report.html) · [views.py](../../../../src/reporting/views.py)

## Desktop

![Planningsrapport · period — desktop](../Wireframes/S51-report-desktop.svg)

## Mobile

![Planningsrapport · period — mobile](../Wireframes/S51-report-mobile.svg)
