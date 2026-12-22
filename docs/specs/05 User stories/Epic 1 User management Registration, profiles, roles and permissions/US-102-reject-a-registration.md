# US-102 — Approve or reject a registration

## User story

As an Administrator, I want to approve or reject pending registrations so that I can decide which applicants may proceed.

## Description

1. A volunteer creates an account through [US-101](https://drive.google.com/open?id=1vCVEhhyssp3OJBdoDUa8ed_VDK_iEwT0). The account starts in “Pending approval”.
2. The Administrator selects the pending registration by the applicant’s unique name.
3. The Administrator chooses **Approve** or **Reject**. Approval changes the account status to “Approved”. Rejection closes the registration. No specific grounds are required. The Administrator does not record or communicate a rejection reason.

The applicant may reapply. Rejection alone does not release the name or login email. The applicant may reuse them only after the old account has been removed ([US-103](https://drive.google.com/open?id=160P_1Fn5ZK3r83aQ0aPR0EVx0ap615E3)).

“Approved” is final for this release. The team may revisit this rule in a later release. The existing login restriction for accounts without a role still applies (BR-010).

## Preconditions

- Only an Administrator can make the decision.
- The account must still be in “Pending approval” when the Administrator submits the decision.

## Acceptance criteria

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

## Related specifications

- **Business rules** — [BR-009, BR-010, BR-013](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)
- **Screens or wireframes** — [UX-102 screen layout](https://drive.google.com/open?id=1t8SvsC2ojJFzti97Z2vJzOZGDgPIagUc) · [Desktop JPG](https://drive.google.com/open?id=1t7DEJrxLQBFJZPmmYAGZzg27O_uX98oX) · [Mobile JPG](https://drive.google.com/open?id=1rPem_bl7fhn23RIVNzILOwzJRBr01WQV)
- **Sources** — [product vision](https://drive.google.com/open?id=1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc), [users and roles](https://drive.google.com/open?id=1AYhDolkcfZwQAoqwLT5CZAPZUtoK4GIM), [domain glossary](https://drive.google.com/open?id=1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG), [domain model](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA)
- **Related stories** — [US-101 — Create my account](https://drive.google.com/open?id=1vCVEhhyssp3OJBdoDUa8ed_VDK_iEwT0) · [US-104 — Assign a role](https://drive.google.com/open?id=1ZqhGGGsIg_Lzpae3NFtnpcQE_l3-oXtc)
