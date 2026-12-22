# US-109 — Apply permissions across roles (retired)

**Status — Retired as a standalone story.** [BR-010](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l) governs authorisation across roles. [US-111 — Log in to the shared landing page](https://drive.google.com/open?id=1Aep9tAZ2XVcOJIpQS46Cd9B3XagWOxw9) covers the shared landing page in AC-02. The three tests below remain active and retain their original identifiers for traceability.

## Authorisation tests

### AC-01 — Apply permissions across roles

- **Given** a person holds Volunteer and Coordinator roles  
- **When** they maintain personal availability and assign Volunteers  
- **Then** both actions are authorised under their respective roles, subject to planning rules.

### AC-02 — No role grants access

- **Given** the same person lacks the Administrator role  
- **When** they try to grant themselves Administrator access  
- **Then** the request is denied and the role set stays unchanged.

### AC-03 — Combined access on one landing page

- **Given** a user holds Volunteer and Coordinator roles only
- **When** the user logs in successfully
- **Then** the shared landing page offers both personal availability and Volunteer assignment functions. Account administration remains unavailable.

## Related specifications

- **Business rules** — [BR-009, BR-010, BR-013](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)
- **Screens or wireframes** — [UX-109 screen layout](https://drive.google.com/open?id=1-8-G5ZfShMSNXtAPzmZkPSeMl0aDqEoy) · [Desktop JPG](https://drive.google.com/open?id=1ZP5zgK6drAHmnbbByMnWCDDZbjR0dWZA) · [Mobile JPG](https://drive.google.com/open?id=18RHwEz5A_raRDLOguNZG5lsrd_eke8AK)
- **Sources** — [product vision](https://drive.google.com/open?id=1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc), [users and roles](https://drive.google.com/open?id=1AYhDolkcfZwQAoqwLT5CZAPZUtoK4GIM), [domain glossary](https://drive.google.com/open?id=1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG), [domain model](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA)
