# S48 · Planning controleren

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Coordinator outside assistance

**Route or context** — `/planning/?check=1 or /personal/planning/?check=1`

## Layout

The return link precedes the heading and check action. The scope, timestamp and totals introduce category disclosures and a unique total.

## Behaviour

Open Controleresultaten or run a check. Show scope, time, activity and vacancy totals and six categories. Nonempty categories expand to affected people and assignment links. A fresh check uses saved data. Return to the previous list and filters. Use the full tab on combined Volunteer and Coordinator accounts.

**Story references** — [UX-504](UX-504-check-availability-and-monthly-commitments.md) · [UX-503](UX-503-check-task-coverage-and-identify-shortages.md) · [UX-505](UX-505-review-assignment-conflicts.md)

**Implementation** — [results.html](../../../../src/templates/planning/results.html) · [views.py](../../../../src/volunteers/views.py) · [overview.py](../../../../src/planning/overview.py) · [categories.html](../../../../src/templates/planning/categories.html)

## Desktop

![Planning controleren — desktop](../Wireframes/S48-results-desktop.svg)

## Mobile

![Planning controleren — mobile](../Wireframes/S48-results-mobile.svg)
