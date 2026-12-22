# UX-108 — Mijn account

**User role** — a user  
**Related story** — [US-108 — View my account details](https://docs.google.com/document/d/1Ell9Yp6iLSH69w6biZbY_HxKKV1OTooG/edit?usp=drivesdk&ouid=116132984894844860500&rtpof=true&sd=true) · BR-010, BR-013

**UX references** — [Epic 1 index](https://drive.google.com/open?id=1EK3uqAU-GP5Vn0u9EJh6AmeP8bGlfyZ-) · [Design system](https://drive.google.com/open?id=1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9) · [Application layout JPG](https://drive.google.com/open?id=1tsSpAbuVcnd9hZ-gRSp0TLP3ly0isGka)  
**Related screens** — [UX-106 — Mijn profiel](https://drive.google.com/open?id=1SzGGNpFgO9rpmA3rm_WFFp9KbnEb6JrP) · [UX-109 — Welkom, Noor](https://drive.google.com/open?id=1-8-G5ZfShMSNXtAPzmZkPSeMl0aDqEoy)

## User goal

View my account details so that I can verify my name, login email and assigned roles.

## Entry and exit

Open Mijn account from the signed-in header. Use the signed-in user’s account for all three read-only fields, even during delegated actions. Return to Overzicht.

## Layout and wireframes

Show Mijn account context, then the heading, fields in table order, feedback and actions. Use the signed-in sidebar only after authentication. On narrow screens move navigation into Menu, stack labels above values and expand actions to full width.

| View | Wireframe | State |
| --- | --- | --- |
| Desktop | [Desktop](https://drive.google.com/file/d/1IB5sei1rdIBOFxnes0veKzyNlImMRToO/view?usp=drivesdk) | Alleen jij kan dit e-mailadres zien. Je gebruikt het om in te loggen. |
| Mobile | [Mobile](https://drive.google.com/file/d/11igGHujaF4AVBAg1u-3VIoLQ1WMNOSY9/view?usp=drivesdk) | Same selection and feedback |

## Interactions

| Control | Action | Response |
| --- | --- | --- |
| Naam | Read | Show the current record value |
| E-mailadres | Read | Show the signed-in user’s login email. Omit edit and save controls in the first release. |
| Rollen | Read | Show the current record value |
| Naar overzicht | Activate | Return to Overzicht |

## Screen states

If the application cannot verify the user’s identity, clear personal details and require login. Under BR-013, only the account owner may see their login email. Exclude other people’s emails from responses, search, labels, accessible names, exports and errors.

Announce loading and prevent repeat submission while pending. For a network failure show Probeer opnieuw and verify current data before retrying. On denied access clear restricted content and offer a safe return.

## Accessibility

Use semantic headings and persistent labels. Follow visual order by keyboard with visible focus and 44 px targets. Associate errors with fields and focus the first invalid field. Announce blocking feedback as an alert and success as a status. Support reflow at 320 CSS px.

## Acceptance checks from US-108

### AC-01 — View my account details

- **Given** I am signed in
- **When** I open Mijn account from the header
- **Then** I see my name, login email and all my assigned roles as read-only fields. I use the same login email across all my roles.

### AC-02 — Restrict account details to the signed-in user

- **Given** I am signed in as a Coordinator, an Administrator or both
- **When** I open Mijn account while managing another person’s account or acting on their behalf
- **Then** I see my own account details. The application keeps the other person’s login email private under BR-013.

### AC-03 — Keep the login email read-only in the first release

- **Given** I am signed in with any combination of roles
- **When** I view my login email in Mijn account
- **Then** I can read the address but cannot change it. The screen offers no action to edit or replace the address.
