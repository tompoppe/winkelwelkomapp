# US-110 — Act on behalf of a Volunteer

## User story

As a Coordinator, I want to perform Volunteer functions using my own account so that Volunteers who never sign in can still participate in planning.

## Description

1. Select the Volunteer by name in Vrijwilligers. A Coordinator may assist only a current Volunteer with a non-anonymised account, whether or not the Volunteer signs in regularly.
2. Check the Volunteer’s name on each screen. The Coordinator remains signed in under their own name in the account menu.
3. Edit the Volunteer’s availability, task eligibility or monthly limits, or view their planning and assignments.
4. Save changes for the selected Volunteer. Choose Stoppen to return to the directory.

In the first release, the application keeps current values only. It maintains no separate history of assisted actions and sends no automatic notifications to the Volunteer.

## Preconditions

- The Coordinator and target Volunteer each have their own account. The selected person must still hold the Volunteer role and have a non-anonymised account when assistance starts and when changes are saved.

## Acceptance criteria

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

## Related specifications

- **Business rules** — [BR-009, BR-010, BR-013](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)
- **Screens or wireframes** — [UX-110 screen layout](https://drive.google.com/open?id=1d91etLcItsDaJZZaI7QuoVNFumANF5No) · [Desktop JPG](https://drive.google.com/open?id=1ukUgw6OLT2-uTelX_zbs32tH7tfk62Td) · [Mobile JPG](https://drive.google.com/open?id=1f-Dl1RKjdV6OyWA2Kqd_dPYecN8hTcvF)
- **Sources** — [product vision](https://drive.google.com/open?id=1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc), [users and roles](https://drive.google.com/open?id=1AYhDolkcfZwQAoqwLT5CZAPZUtoK4GIM), [domain glossary](https://drive.google.com/open?id=1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG), [domain model](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA)
