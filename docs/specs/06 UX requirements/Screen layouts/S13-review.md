# S13 · Registratie beoordelen

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Administrator

**Route or context** — `/registrations/{id}/`

## Layout

The applicant and status appear before approval, rejection and cancellation in that order.

## Behaviour

Each decision submits immediately and returns to the queue. Approval leaves role assignment separate. Rejection retains the account. A registration already handled returns with a changed-data notice.

**Story references** — [UX-102](UX-102-reject-a-registration.md) · [UX-104](UX-104-assign-a-role.md)

**Implementation** — [review.html](../../../../src/templates/review.html) · [management_views.py](../../../../src/accounts/management_views.py)

## Desktop

![Registratie beoordelen — desktop](../Wireframes/S13-review-desktop.svg)

## Mobile

![Registratie beoordelen — mobile](../Wireframes/S13-review-mobile.svg)
