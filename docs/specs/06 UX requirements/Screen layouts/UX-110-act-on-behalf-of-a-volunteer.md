# UX-110 — Beschikbaarheid

**User role** — a Coordinator  
**Related story** — [US-110](https://docs.google.com/document/d/1bxP3SXnCcmym4h2PKWaiB57U0XvF1kHJ/edit?usp=drivesdk&ouid=116132984894844860500&rtpof=true&sd=true) · BR-007, BR-009, BR-010, BR-013

**UX references** — [Epic 1 index](https://drive.google.com/open?id=1EK3uqAU-GP5Vn0u9EJh6AmeP8bGlfyZ-) · [Design system](https://drive.google.com/open?id=1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9) · [Application layout JPG](https://drive.google.com/open?id=1tsSpAbuVcnd9hZ-gRSp0TLP3ly0isGka)  
**Related screens** — [UX-107 — Vrijwilligersprofiel](https://drive.google.com/open?id=1MFa3dPGZOxImYSwLLw0mj2QkB8wEFXYf) · [UX-109 — Welkom, Noor](https://drive.google.com/open?id=1-8-G5ZfShMSNXtAPzmZkPSeMl0aDqEoy)

## Implemented profile layout

[Current design and interactions](../../../ux/profile/README.md) · [Desktop](../../../ux/profile/assisted-desktop.jpg) · [Mobile](../../../ux/profile/assisted-mobile.jpg)

The two tabs are **Beschikbaarheid** and **Taken**. Both offer **Naar overzicht**. The calendar arrows select the month for available dates, the editable maximum and the comparison with the saved maximum. One **Opslaan** or **Annuleren** covers all draft dates and limits across months. Assistance retains **Planning** outside the tabs. These screens supersede earlier profile wireframes.

## User goal

Perform Volunteer functions using my own account so that Volunteers who never sign in can still participate in planning.

## Entry and exit

In Vrijwilligers, offer assistance only for current Volunteers with non-anonymised accounts. If the selected person loses the Volunteer role or is anonymised, clear the assistance selection and block further saves. Never list anonymised accounts. Keep “Je werkt voor [naam vrijwilliger].” visible throughout availability, task eligibility, monthly limits, planning and assignments. Show the Coordinator’s name in the account menu only. Stoppen clears the selection and returns to Vrijwilligers.

## Layout and wireframes

Show Vrijwilligers context, then the heading, fields in table order, feedback and actions. Use the signed-in sidebar only after authentication. On narrow screens move navigation into Menu, stack labels above values and expand actions to full width.

The assistance message names only the selected Volunteer. The Coordinator’s name appears in the account menu.

For availability editing, reuse the existing Epic 2 calendar widget (US-401–US-403), not the separate date and availability fields shown in the earlier wireframes. The wireframes below remain references for the assistance context and responsive layout, not the current availability editor.

| View | Wireframe | Required message |
| --- | --- | --- |
| Desktop | [Desktop](https://drive.google.com/file/d/1ukUgw6OLT2-uTelX_zbs32tH7tfk62Td/view?usp=drivesdk) | Je werkt voor Milan Jacobs. |
| Mobile | [Mobile](https://drive.google.com/file/d/1f-Dl1RKjdV6OyWA2Kqd_dPYecN8hTcvF/view?usp=drivesdk) | Je werkt voor Milan Jacobs. |

## Interactions

| Control | Action | Response |
| --- | --- | --- |
| Vrijwilliger | Choose | Show the selected name and load only that Volunteer’s data |
| Beschikbaarheid (calendar widget) | Navigate months; select or deselect eligible dates | Reuse the Epic 2 calendar widget; show the selected Volunteer’s registered dates as visibly selected; prevent changes to past dates |
| Opslaan voor Milan | Activate | Save selection changes for the selected Volunteer and confirm their name and affected dates |
| Toewijzingen | Activate during assistance | Open **Planning van [naam vrijwilliger]** for the selected Volunteer in the shared Planning screen. |
| Planning | Activate during assistance | Open **Volledige planning** with the assisted Volunteer’s assignments highlighted. |
| Stoppen | Activate | Clear the selection and return to Vrijwilligers without saving |

Under [UX-604](https://docs.google.com/document/d/1RkTTdu4qFX7tSFL9IHfYNLe_GYiT7nfY/edit) Q604-1, both shortcuts carry the selected month and year into Planning. If no period is selected, use the current month in Europe/Brussels. Both tabs remain read-only during assistance. Keep the assistance banner, **Stoppen** and the signed-in Coordinator’s account menu visible. Highlight the selected Volunteer without **(ik)**.

## Screen states

Select a Volunteer before editing. For availability, show already registered dates as selected when the calendar is opened or its month is changed. Selecting an unselected date marks it available; deselecting a selected date withdraws availability upon saving. Allow selection changes only for today or later in Europe/Brussels (BR-007), regardless of whether activities are scheduled. Past dates are not editable. No duplicate-entry message is needed; stored dates remain unique. Ask for confirmation before discarding unsaved edits when switching Volunteers. On failure, keep edits associated only with the selected Volunteer. Never offer role changes in this flow.

After a successful save, show the Coordinator what changed and for whom. For example, “Beschikbaarheid opgeslagen voor Milan Jacobs op 12 mei 2026.” Use the actual Volunteer’s name and affected date(s), including when multiple dates are changed. The confirmation appears on screen only. In the first release, assisted actions send no automatic notifications to the Volunteer and create no separate history. Display current values only.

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
