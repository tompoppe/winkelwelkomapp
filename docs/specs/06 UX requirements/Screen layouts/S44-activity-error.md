# S44 · Activity error

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Coordinator outside assistance

**Route or context** — `Activity operation failure`

## Layout

An alert under Planning precedes the retry and return links.

## Behaviour

A loading failure offers retry or return to Planning. A failed deletion explicitly says nothing changed.

**Story references** — [UX-301](UX-301-create-an-activity.md) · [UX-302](UX-302-maintain-an-activity.md) · [UX-308](UX-308-delete-an-activity.md)

**Implementation** — [error.html](../../../../src/templates/activities/error.html) · [views.py](../../../../src/activities/views.py)

## Desktop

![Activity error — desktop](../Wireframes/S44-activity-error-desktop.svg)

## Mobile

![Activity error — mobile](../Wireframes/S44-activity-error-mobile.svg)
