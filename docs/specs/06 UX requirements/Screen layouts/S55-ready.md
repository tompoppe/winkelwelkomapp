# S55 · Planningsrapport · ready

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Coordinator outside assistance

**Route or context** — `/planning/report/ready/`

## Layout

The ready card contains the interval, generation timestamp, preview and download actions. A persistence notice follows.

## Behaviour

After Rapport laden… show the file timestamp, preview and download. Both actions use the same PDF. Preview expands inline and download remains available. Transient errors offer retry. Leaving ends this view’s access.

**Story references** — [UX-602](UX-602-download-a-planning-report.md) · [UX-601](UX-601-generate-a-planning-report.md)

**Implementation** — [ready.html](../../../../src/templates/reporting/ready.html) · [views.py](../../../../src/reporting/views.py) · [report.js](../../../../src/static/report.js) · [pdf.py](../../../../src/reporting/pdf.py)

## Desktop

![Planningsrapport · ready — desktop](../Wireframes/S55-ready-desktop.svg)

## Mobile

![Planningsrapport · ready — mobile](../Wireframes/S55-ready-mobile.svg)
