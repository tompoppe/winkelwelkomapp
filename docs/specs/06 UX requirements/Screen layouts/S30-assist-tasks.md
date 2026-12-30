# S30 · Assistance · Taken

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Coordinator assisting a Volunteer

**Route or context** — `/assist/{id}/tasks/`

## Layout

The banner and target name precede the task tab, checkboxes and named save action. The footer includes both schedule links.

## Behaviour

Use the selected Volunteer’s saved task eligibility. The save button names the target. Switching tabs or leaving with unsaved edits invokes the discard guard. The Coordinator remains signed in.

**Story references** — [UX-110](UX-110-act-on-behalf-of-a-volunteer.md) · [UX-201](UX-201-maintain-task-eligibility.md) · [UX-403](UX-403-maintain-availability-for-a-volunteer.md)

**Implementation** — [work.html](../../../../src/templates/work.html) · [views.py](../../../../src/volunteers/views.py) · [profile_tabs.html](../../../../src/templates/profile_tabs.html) · [profile_limit.html](../../../../src/templates/profile_limit.html) · [forms.py](../../../../src/volunteers/forms.py)

## Desktop

![Assistance · Taken — desktop](../Wireframes/S30-assist-tasks-desktop.svg)

## Mobile

![Assistance · Taken — mobile](../Wireframes/S30-assist-tasks-mobile.svg)
