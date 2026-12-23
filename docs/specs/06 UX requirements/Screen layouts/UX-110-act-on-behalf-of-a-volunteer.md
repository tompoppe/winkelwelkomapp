# UX-110 — Beschikbaarheid

**User role** — a Coordinator  
**Related story** — [US-110](https://docs.google.com/document/d/1bxP3SXnCcmym4h2PKWaiB57U0XvF1kHJ/edit?usp=drivesdk&ouid=116132984894844860500&rtpof=true&sd=true) · BR-009, BR-010, BR-013

**UX references** — [Epic 1 index](https://drive.google.com/open?id=1EK3uqAU-GP5Vn0u9EJh6AmeP8bGlfyZ-) · [Design system](https://drive.google.com/open?id=1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9) · [Application layout JPG](https://drive.google.com/open?id=1tsSpAbuVcnd9hZ-gRSp0TLP3ly0isGka)  
**Related screens** — [UX-107 — Vrijwilligersprofiel](https://drive.google.com/open?id=1MFa3dPGZOxImYSwLLw0mj2QkB8wEFXYf) · [UX-109 — Welkom, Noor](https://drive.google.com/open?id=1-8-G5ZfShMSNXtAPzmZkPSeMl0aDqEoy)

## User goal

Perform Volunteer functions using my own account so that Volunteers who never sign in can still participate in planning.

## Entry and exit

In Vrijwilligers, offer assistance only for current Volunteers with non-anonymised accounts. If the selected person loses the Volunteer role or is anonymised, clear the assistance selection and block further saves. Never list anonymised accounts. Keep “Je werkt voor [naam vrijwilliger].” visible throughout availability, task eligibility, monthly limits, planning and assignments. Show the Coordinator’s name in the account menu only. Stoppen clears the selection and returns to Vrijwilligers.

## Layout and wireframes

Show Vrijwilligers context, then the heading, fields in table order, feedback and actions. Use the signed-in sidebar only after authentication. On narrow screens move navigation into Menu, stack labels above values and expand actions to full width.

The assistance message names only the selected Volunteer. The Coordinator’s name appears in the account menu.

| View | Wireframe | Required message |
| --- | --- | --- |
| Desktop | [Desktop](https://drive.google.com/file/d/1ukUgw6OLT2-uTelX_zbs32tH7tfk62Td/view?usp=drivesdk) | Je werkt voor Milan Jacobs. |
| Mobile | [Mobile](https://drive.google.com/file/d/1f-Dl1RKjdV6OyWA2Kqd_dPYecN8hTcvF/view?usp=drivesdk) | Je werkt voor Milan Jacobs. |

## Interactions

| Control | Action | Response |
| --- | --- | --- |
| Vrijwilliger | Choose | Show the selected name and load only that Volunteer’s data |
| Datum | Enter | Update this field and validate before submission |
| Beschikbaarheid | Choose | Update this field and validate before submission |
| Opslaan voor Milan | Activate | Save the date for the selected Volunteer and confirm their name |
| Stoppen | Activate | Clear the selection and return to Vrijwilligers without saving |

## Screen states

Select a Volunteer before editing. For availability, require a valid date. Ask for confirmation before discarding unsaved edits when switching Volunteers. On failure, keep edits associated only with the selected Volunteer. Never offer role changes in this flow.

After a successful save, show the Coordinator what changed and for whom. For example, “Beschikbaarheid opgeslagen voor Milan Jacobs op 12 mei 2026.” Use the actual Volunteer’s name and date. The confirmation appears on screen only. In the first release, assisted actions send no automatic notifications to the Volunteer and create no separate history. Display current values only.

Announce loading and prevent repeat submission while pending. For a network failure show Probeer opnieuw and verify current data before retrying. On denied access clear restricted content and offer a safe return.

## Accessibility

Use semantic headings and persistent labels. Follow visual order by keyboard with visible focus and 44 px targets. Associate errors with fields and focus the first invalid field. Announce blocking feedback as an alert and success as a status. Support reflow at 320 CSS px.

## Acceptance checks from US-110

### AC-01 — Act on behalf of a Volunteer

- **Given** a Coordinator without the Volunteer role assists a Volunteer who never signs in  
- **When** the Coordinator records an available date for that Volunteer  
- **Then** the date belongs to the selected Volunteer and the Coordinator remains signed in as themselves.

### AC-02 — Limits of delegated access

- **Given** the Coordinator has no Administrator role  
- **When** they try to change the Volunteer’s roles while assisting them  
- **Then** the roles remain unchanged and the Volunteer’s email remains private.

### AC-03 — Identify the Volunteer throughout the session

- **Given** a Coordinator selects a Volunteer by name, whether or not the Volunteer personally uses the application
- **When** the Coordinator moves between availability, task eligibility, monthly limits, planning and assignments
- **Then** the selected Volunteer’s name stays visible on every screen. The account menu shows the signed-in Coordinator’s name. The assistance message shows only the Volunteer’s name.

### AC-04 — Confirm a save without notifying the Volunteer

- **Given** the Coordinator is editing the selected Volunteer’s availability, task eligibility or monthly limit
- **When** the Coordinator saves a valid change
- **Then** the application updates only the selected Volunteer’s record and confirms the change to the Coordinator on screen, naming the Volunteer. No assisted action sends an automatic notification to the Volunteer.

### AC-05 — Keep current values only

- **Given** a Coordinator assists a Volunteer
- **When** the Coordinator views information or saves changes
- **Then** the application keeps the current values without a separate history of assisted views, edits or previous values. Existing assignments remain subject to the usual planning rules.

### AC-06 — Switch Volunteers or stop assisting

- **Given** a Coordinator is assisting a Volunteer
- **When** the Coordinator switches to another Volunteer or selects Stoppen
- **Then** switching updates the visible name and loads the newly selected Volunteer’s data. Stopping clears the selection and returns to Vrijwilligers. Neither action transfers edits between Volunteers or changes the signed-in account.

### AC-07 — Restrict assistance to current Volunteers

- **Given** a Volunteer loses the Volunteer role or their account is anonymised
- **When** a Coordinator selects someone to assist or tries to save changes from an earlier selection
- **Then** the person is unavailable for assistance and the application rejects the save without changing data. Role removal alone leaves the profile readable under US-107. Anonymisation hides the account from all user lists and blocks profile access.
