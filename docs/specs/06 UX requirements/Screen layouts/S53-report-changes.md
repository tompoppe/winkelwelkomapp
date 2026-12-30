# S53 · Planningsrapport · changes

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Coordinator outside assistance

**Route or context** — `/planning/report/ after final check`

## Layout

The change notice separates the editor from the comparison. Previous and new values precede Wat is er gewijzigd?, current warnings and the generation action.

## Behaviour

Compare timestamped previous and new values, highlighted differences and individual changes. Use the updated review as the next baseline. Another final check is required. Mask anonymised names in earlier data.

**Story references** — [UX-601](UX-601-generate-a-planning-report.md) · [UX-103](UX-103-delete-a-user-account.md)

**Implementation** — [report.html](../../../../src/templates/reporting/report.html) · [views.py](../../../../src/reporting/views.py) · [comparison.html](../../../../src/templates/reporting/comparison.html)

## Desktop

![Planningsrapport · changes — desktop](../Wireframes/S53-report-changes-desktop.svg)

## Mobile

![Planningsrapport · changes — mobile](../Wireframes/S53-report-changes-mobile.svg)
