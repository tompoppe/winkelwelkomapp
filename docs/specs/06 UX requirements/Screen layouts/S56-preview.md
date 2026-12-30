# S56 · Planningsrapport · preview

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Coordinator outside assistance

**Route or context** — `/planning/report/ready/`

## Layout

The ready card remains above the embedded PDF viewer. The preview action changes to Voorbeeld sluiten.

## Behaviour

Voorbeeld bekijken loads the PDF in the browser viewer below the actions. Voorbeeld sluiten collapses it. Downloaden works independently of the browser’s PDF display support.

**Story references** — [UX-602](UX-602-download-a-planning-report.md)

**Implementation** — [ready.html](../../../../src/templates/reporting/ready.html) · [views.py](../../../../src/reporting/views.py) · [report.js](../../../../src/static/report.js) · [pdf.py](../../../../src/reporting/pdf.py)

## Desktop

![Planningsrapport · preview — desktop](../Wireframes/S56-preview-desktop.svg)

## Mobile

![Planningsrapport · preview — mobile](../Wireframes/S56-preview-mobile.svg)
