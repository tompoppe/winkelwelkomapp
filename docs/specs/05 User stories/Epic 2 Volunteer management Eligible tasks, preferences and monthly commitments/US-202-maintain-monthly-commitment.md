# US-202 — Maintain monthly commitment

## User story

As a Volunteer, I want to set the maximum number of working days I am willing to undertake in a selected calendar month so that Coordinators can respect my monthly commitment when planning.

A Coordinator can perform the same operation on behalf of any current Volunteer using their own account (US-110).

## Description

1. Open my Volunteer profile (or select a Volunteer to assist under US-110).
2. Select a calendar month and year.
3. Review the recorded maximum, or the indication that no limit is set.
4. Enter or change the maximum number of working days, or remove the limit.
5. Save and review the updated commitment for the selected month and year.

The maximum is a limit, not a target or minimum. An absent MaxPerMonth entry imposes no limit; an explicit zero means no working days.

## Preconditions

- The signed-in user holds the Volunteer role and has a linked profile, or holds the Coordinator role and is assisting a current Volunteer with a non-anonymised account.

## Acceptance criteria

### AC-01 — Set a monthly maximum

- **Given** my January 2027 commitment is not set
- **When** I select January 2027, enter 4 working days and save
- **Then** my MaxPerMonth entry for January 2027 is 4 and the profile shows 4 working days for that month.

### AC-02 — Modify an existing monthly maximum

- **Given** my January 2027 maximum is 4 and my February 2027 maximum is 2
- **When** I change January 2027 to 3 and save
- **Then** January 2027 has a maximum of 3; February 2027 and other month/year entries remain unchanged.

### AC-03 — Distinguish zero from no maximum

- **Given** I select a month and year
- **When** I save an explicit maximum of zero
- **Then** the limit is recorded as zero and the profile displays “0 werkdagen”. It is not treated as an absent limit.

### AC-04 — Remove a monthly maximum

- **Given** a maximum exists for the selected month and year, including an explicit zero
- **When** I remove the limit and save
- **Then** that MaxPerMonth entry is absent, the profile displays “Geen maandlimiet”, and there is no monthly maximum for that month/year.

### AC-05 — Maintain a monthly commitment on behalf of a Volunteer

- **Given** a Coordinator is assisting a current Volunteer under US-110
- **When** the Coordinator saves a valid monthly maximum change or removes a limit
- **Then** only the selected Volunteer's entry for the selected month/year changes; the Coordinator remains signed in as themselves, and the confirmation identifies the selected Volunteer.

### AC-06 — Validate input

- **Given** the user enters a negative number, a fractional number, a non-numeric value or an invalid month/year
- **When** they attempt to save
- **Then** the application rejects the input, explains the validation error and leaves existing entries unchanged. Removing a limit is an explicit action, not an invalid number.

### AC-07 — Preserve assignments and revalidate the monthly limit

- **Given** a Volunteer already has assignments on three distinct start dates in the selected month/year
- **When** their monthly maximum is reduced to two working days
- **Then** the new limit is saved, existing assignments remain unchanged, and planning validation under BR-008 identifies a non-blocking warning that the maximum is exceeded by one day. Increasing or removing the maximum causes validation against the updated limit.

### AC-08 — Enforce editing permissions

- **Given** a user has no permission to edit the selected Volunteer's monthly commitment, or their assistance permission has become invalid under US-110
- **When** they attempt to save or remove the limit, including through a direct request
- **Then** the application denies the action and leaves stored entries unchanged. The Administrator role alone grants no permission to edit a Volunteer's monthly commitment.

### AC-09 — Keep current values

- **Given** a valid maximum change has been saved
- **When** the selected month/year is viewed again, including in US-106 or US-107
- **Then** the latest value is displayed; no separate history of previous values is retained in the first release.

## Related specifications

- **Related stories** — [US-104 — Assign a role](https://drive.google.com/open?id=1ZqhGGGsIg_Lzpae3NFtnpcQE_l3-oXtc) · [US-106 — View my Volunteer profile](https://drive.google.com/open?id=1guDSgf9PlksI9eJseDkQ210K2x8bu5BD) · [US-107 — Find users and view their profiles](https://drive.google.com/open?id=11qzX4IMJDcRWvC5IEFmMybV2rRs_SLW7) · [US-110 — Act on behalf of a Volunteer](https://drive.google.com/open?id=1bxP3SXnCcmym4h2PKWaiB57U0XvF1kHJ) · US-203 — View monthly assignment comparison
- **Business rules** — [BR-008, BR-009, BR-010, BR-013](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)
- **Screens or wireframes** — To be specified in Epic 2; reuse the Volunteer profile and assistance context from [UX-106](https://drive.google.com/open?id=1SzGGNpFgO9rpmA3rm_WFFp9KbnEb6JrP) and [UX-110](https://drive.google.com/open?id=1d91etLcItsDaJZZaI7QuoVNFumANF5No).
- **Sources** — [product vision](https://drive.google.com/open?id=1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc), [users and roles](https://drive.google.com/open?id=1AYhDolkcfZwQAoqwLT5CZAPZUtoK4GIM), [domain glossary](https://drive.google.com/open?id=1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG), [domain model](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA)

## Outside the scope of this story

- Registering available calendar dates (Epic 4).
- Creating, removing or automatically redistributing assignments (Epic 5).
