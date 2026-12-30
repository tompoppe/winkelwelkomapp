# S28 · Maximum per maand · direct access

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Volunteer or assisting Coordinator

**Route or context** — `/personal/limits/ or /assist/{id}/limits/`

## Layout

Section links and a month form precede the maximum, save and optional removal controls. Maandlimieten follows the editor.

## Behaviour

This direct route has a separate month selector, single-month save and ordered list of saved limits. Changing month reloads the form. Confirm removal of a saved value. Assisted access names the person. The normal profile uses the combined editor.

**Story references** — [UX-202](UX-202-maintain-monthly-commitment.md) · [UX-110](UX-110-act-on-behalf-of-a-volunteer.md)

**Implementation** — [work.html](../../../../src/templates/work.html) · [views.py](../../../../src/volunteers/views.py) · [period.html](../../../../src/templates/period.html) · [forms.py](../../../../src/volunteers/forms.py)

## Desktop

![Maximum per maand · direct access — desktop](../Wireframes/S28-limits-desktop.svg)

## Mobile

![Maximum per maand · direct access — mobile](../Wireframes/S28-limits-mobile.svg)
