# UX-102 — Registratie beoordelen

**User role** — an Administrator  
**Related story** — [US-102](https://docs.google.com/document/d/19qp7_c-BrTxHYXgRGlCPBw3W-JeeowSg/edit?usp=drivesdk&ouid=116132984894844860500&rtpof=true&sd=true) · BR-009, BR-010, BR-013

**UX references** — [Epic 1 index](https://drive.google.com/open?id=1EK3uqAU-GP5Vn0u9EJh6AmeP8bGlfyZ-) · [Design system](https://drive.google.com/open?id=1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9) · [Application layout JPG](https://drive.google.com/open?id=1tsSpAbuVcnd9hZ-gRSp0TLP3ly0isGka)  
**Related screens** — [UX-101 — Account aanmaken](https://drive.google.com/open?id=10tUKji-mprqmxHc4-I2RjhVn56RwfoNF) · [UX-104 — Rol toevoegen](https://drive.google.com/open?id=1PDf3664iq_FxV0l975jiuTAE3ARjZg4k)

## User goal

Review a pending registration and approve or reject it.

## Entry and exit

In Registraties, select a registration marked “In afwachting van goedkeuring” (Pending approval) by the applicant’s unique name. Show the name and status before the Administrator chooses an action. Either decision returns to the list. Cancelling leaves the registration unchanged.

## Layout and wireframes

The review screen offers separate approval and rejection actions while a registration is pending.

Show Registraties context, then the heading, fields in table order, feedback and actions. Use the signed-in sidebar only after authentication. On narrow screens move navigation into Menu, stack labels above values and expand actions to full width.

| View | Wireframe | State |
| --- | --- | --- |
| Desktop | [Desktop](https://drive.google.com/file/d/1t7DEJrxLQBFJZPmmYAGZzg27O_uX98oX/view?usp=drivesdk) | Goedkeuring is definitief. Je moet daarna nog een rol toekennen voordat Noor kan inloggen. |
| Mobile | [Mobile](https://drive.google.com/file/d/1rPem_bl7fhn23RIVNzILOwzJRBr01WQV/view?usp=drivesdk) | Same selection and feedback |

## Interactions

| Control | Action | Response |
| --- | --- | --- |
| Aanvrager | Read | Show the current record value |
| Status | Read | Show In afwachting van goedkeuring for pending accounts and Goedgekeurd for approved accounts |
| Registratie goedkeuren | Activate | Set the account status to Approved and return to the list |
| Registratie afwijzen | Activate | Reject only this registration and return to the queue |
| Annuleren | Activate | Leave without submitting |

## Screen states

Offer both actions only for pending registrations. No specific grounds are required. Do not request, store or communicate a rejection reason. Recheck Administrator access and the current status on submission. If the registration is no longer pending, leave it unchanged and refresh the list.

After a decision, show the Administrator “Registratie goedgekeurd” or “Registratie afgewezen” and remove only that registration from the pending list. Show “Geen openstaande registraties” when the list is empty. Approved registrations have no further decision actions. A rejected applicant can reapply through UX-101. The original name and login email remain unavailable until the old account is removed.

Announce loading and prevent repeat submission while pending. For a network failure show Probeer opnieuw and verify current data before retrying. On denied access clear restricted content and offer a safe return.

## Accessibility

Use semantic headings and persistent labels. Follow visual order by keyboard with visible focus and 44 px targets. Associate errors with fields and focus the first invalid field. Announce blocking feedback as an alert and success as a status. Support reflow at 320 CSS px.

## Acceptance checks from US-102

### AC-01 — Reject a pending registration

- **Given** an Administrator selects an account marked “Pending approval”
- **When** the Administrator rejects the registration
- **Then** the application removes the registration from the pending list and neither records nor communicates a rejection reason. The applicant gains no access through this registration. Other registrations remain unchanged.

### AC-02 — Unauthorised decision

- **Given** a Coordinator does not hold the Administrator role
- **When** the Coordinator tries to approve or reject a registration on behalf of a volunteer
- **Then** the application refuses the action and leaves the registration unchanged.

### AC-03 — Approve a pending registration

- **Given** an Administrator selects an account marked “Pending approval”
- **When** the Administrator approves the registration
- **Then** the account status changes to “Approved” and the registration leaves the pending list.

### AC-04 — Approval is final

- **Given** an account is already “Approved”
- **When** an Administrator revisits the registration or submits a decision from an outdated screen
- **Then** the account remains “Approved”. The Administrator cannot reopen or reject the registration in this release.

### AC-05 — Reapply after rejection

- **Given** the applicant’s previous registration was rejected
- **When** the applicant submits a new registration that meets the validation rules in US-101
- **Then** the new registration enters “Pending approval”.

### AC-06 — Reuse a name or email after rejection

- **Given** a rejected applicant’s account still exists
- **When** the applicant tries to register again using the same name or login email
- **Then** the application rejects the duplicate value. Once the old account has been removed, the applicant can reuse either or both values, subject to the usual uniqueness and validation checks.
