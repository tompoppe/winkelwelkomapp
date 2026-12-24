# US-201 — Maintain task eligibility

## User story

As a Volunteer, I want to maintain the list of task types I am willing and capable of performing so that Coordinators can assign me to suitable tasks.

A Coordinator can perform the same operation on behalf of any current Volunteer using their own account (US-110).

## Description

1. Open my Volunteer profile (or select a Volunteer to assist under US-110).
2. Review only the currently available configured task types, with the current eligibility selections preselected.
3. Select or deselect task types to reflect willingness and capability.
4. Save the changes and review the updated eligibility list for currently available task types.

Eligibility is a set of task definition identities, not a ranked list of preferences. Retired, removed or unresolved task definitions are not displayed or editable in the eligibility screen or Volunteer profile. Their existing eligibility references remain stored in accordance with BR-001 and BR-005.

## Preconditions

- The signed-in user holds the Volunteer role and has a linked profile, or holds the Coordinator role and is assisting a current Volunteer with a non-anonymised account.
- Task types are maintained through stored ActivityTaskDefinitions (BR-001).

## Acceptance criteria

### AC-01 — Maintain my eligible task types

- **Given** I hold the Volunteer role and my profile has loaded
- **When** I select configured task types, deselect others and save
- **Then** my saved eligibility for currently available task types contains exactly the selected task identities, with no duplicates. Any existing references to unavailable task definitions remain unchanged. The updated selection of currently available eligible task types is visible in my profile (US-106) and to authorised profile viewers (US-107).

### AC-02 — Allow an empty current eligibility selection

- **Given** I have one or more eligible currently available task types
- **When** I deselect all displayed tasks and save
- **Then** no currently available task types remain selected; my profile displays “Nog geen taken ingesteld”. Any existing eligibility references to unavailable task definitions are preserved, and new or changed assignments must still satisfy BR-005.

### AC-03 — Maintain eligibility on behalf of a Volunteer

- **Given** a Coordinator is assisting a current Volunteer under US-110
- **When** the Coordinator saves a valid eligibility change
- **Then** only the selected Volunteer's eligibility changes; the Coordinator remains signed in as themselves, and the confirmation identifies the selected Volunteer.

### AC-04 — Enforce editing permissions

- **Given** a user does not hold the Volunteer role for their own profile or the Coordinator role for the selected Volunteer's profile
- **When** they attempt to update eligibility, including through a direct request
- **Then** the application denies the action and leaves the stored eligibility unchanged. Read-only profile access under US-107 does not grant editing rights.

### AC-05 — Preserve existing assignments

- **Given** a Volunteer has an existing assignment to a task type
- **When** the Volunteer or an assisting Coordinator removes that task type from the eligibility list
- **Then** the existing assignment remains valid and is not removed because of this edit; any new or changed assignment is checked against current eligibility under BR-005.

### AC-06 — Respect changes to task configuration

- **Given** a Volunteer has saved eligibility references, including references to task definitions that have been retired, removed or are otherwise unresolved
- **When** the Volunteer or an assisting Coordinator loads the eligibility screen, views the profile or saves changes to the currently available task selection
- **Then** only currently available task types are displayed. Existing references to unavailable task definitions remain stored and unchanged, even if all displayed tasks are deselected. The application does not expose these references as choices or allow new eligibility for unavailable definitions. A renamed task definition that is still available retains its original identity and is displayed under its current name. Existing assignments and identity-based assignment validation continue to follow BR-005.

### AC-07 — Reject unauthorised or invalid saves

- **Given** the user's editing permission has been withdrawn, the assisted Volunteer is no longer eligible for assistance under US-110, or the submitted new task selection is invalid
- **When** a save is attempted
- **Then** the application refuses the invalid update, preserves existing data and gives appropriate feedback.

## Related specifications

- **Related stories** — [US-104 — Assign a role](https://drive.google.com/open?id=1ZqhGGGsIg_Lzpae3NFtnpcQE_l3-oXtc) · [US-106 — View my Volunteer profile](https://drive.google.com/open?id=1guDSgf9PlksI9eJseDkQ210K2x8bu5BD) · [US-107 — Find users and view their profiles](https://drive.google.com/open?id=11qzX4IMJDcRWvC5IEFmMybV2rRs_SLW7) · [US-110 — Act on behalf of a Volunteer](https://drive.google.com/open?id=1bxP3SXnCcmym4h2PKWaiB57U0XvF1kHJ)
- **Business rules** — [BR-001, BR-005, BR-009, BR-010, BR-013](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)
- **Screens or wireframes** — [UX-201 — Inzetbaar voor](https://drive.google.com/open?id=1nrnBh8SaY4924JftG4IkDbtt6dch5Q4m); reuse the Volunteer profile and assistance context from [UX-106](https://drive.google.com/open?id=1SzGGNpFgO9rpmA3rm_WFFp9KbnEb6JrP) and [UX-110](https://drive.google.com/open?id=1d91etLcItsDaJZZaI7QuoVNFumANF5No).
- **Sources** — [product vision](https://drive.google.com/open?id=1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc), [users and roles](https://drive.google.com/open?id=1AYhDolkcfZwQAoqwLT5CZAPZUtoK4GIM), [domain glossary](https://drive.google.com/open?id=1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG), [domain model](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA)

## Outside the scope of this story

- Ranked task preferences.
- Administration of task definitions (direct database configuration in the first release).
- Creating or changing assignments (Epic 5).
