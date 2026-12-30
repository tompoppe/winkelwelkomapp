# S57 · Planningsrapport · unavailable

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Coordinator outside assistance

**Route or context** — `/planning/report/ready/`

## Layout

The unavailable heading and explanation replace the file actions. Restart and return links follow.

## Behaviour

When the temporary file is unavailable, restart review with the prior dates or return to Planning. Tabs have independent files. Session loss, loss of Coordinator access or anonymisation can invalidate access.

**Story references** — [UX-602](UX-602-download-a-planning-report.md) · [UX-103](UX-103-delete-a-user-account.md)

**Implementation** — [ready.html](../../../../src/templates/reporting/ready.html) · [views.py](../../../../src/reporting/views.py) · [report.js](../../../../src/static/report.js) · [pdf.py](../../../../src/reporting/pdf.py)

## Desktop

![Planningsrapport · unavailable — desktop](../Wireframes/S57-missing-desktop.svg)

## Mobile

![Planningsrapport · unavailable — mobile](../Wireframes/S57-missing-mobile.svg)
