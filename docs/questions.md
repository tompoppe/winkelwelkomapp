# Project questions

## Q-001 · Official logo and branding guidelines · Resolved

Source — Design system draft, sections 1 and 6. Which approved logo file and branding guidelines should the application use? The startup page uses the confirmed logo and the draft palette.

Decision — The project owner identified [Logo_WinkelWelkom.png.webp](specs/06%20UX%20requirements/Screen%20layouts/Logo_WinkelWelkom.png.webp) as the official application logo in their reply to Q-001.

Branding decision — In a follow-up to Q-001, the project owner confirmed that the [design system](specs/06%20UX%20requirements/01-design-system.md) is the only available branding reference. Where it leaves branding details open, the implementer may choose them using design judgment.

## Q-002 · Git remote · Resolved

Source — Local environment setup request. Which remote URL should be configured?

Decision — The project owner supplied [tompoppe/winkelwelkomapp](https://github.com/tompoppe/winkelwelkomapp) in their reply to Q-002. Following the request for a dedicated push key, this checkout fetches from `https://github.com/tompoppe/winkelwelkomapp.git` and pushes to `git@github.com:tompoppe/winkelwelkomapp.git` via SSH.

## Q-003 · Recovery when email is unavailable · Resolved

Sources — US-112 AC-02 and AC-05, UX-111, technical architecture sections 5.3 and 6.1, and the project owner's request to demonstrate sending mail via Gmail. US-112 requires an emailed link. Section 5.3 proposes offline recovery without email. The development setup supports a local preview and optional Gmail delivery.

When delivery fails, should the application queue a retry or require a new request? Is an offline recovery procedure still needed? This affects recovery behaviour, expiry and support instructions. The request response must preserve account privacy.

Decision — The project owner accepted the Q-003 recommendations in this conversation. Release one uses email-only password recovery. If delivery fails, the user must submit a new request. The application does not queue an automatic retry or offer offline recovery.

## Q-004 · Registration status and access · Resolved

Sources — US-101, US-102, US-104 AC-03, US-111 and US-112. US-102 retains rejected accounts and separates approval from role assignment. US-104 allows assigning a first role after registration without specifying an approval check.

Must an account be approved before receiving a role? Which pending or rejected accounts, if any, may request a reset? These decisions affect role assignment, sign-in and reset eligibility.

Decision — The project owner accepted the Q-004 recommendations in this conversation. An Administrator must approve a registration before assigning any role. Only approved accounts may receive a password-reset link, including accounts without a role. Pending and rejected accounts are ineligible. A password reset leaves registration status, roles and access rights unchanged. Sign-in still requires a role under BR-010.

## Q-005 · Epic 1 boundaries · Resolved

Sources — US-110, US-111, UX-109, UX-110 and architecture §3. Which later-epic functions should open from navigation? May the assistance layout also support personal edits, with read-only planning and assignments and scheduling, reporting and configuration screens deferred? This determines routes, forms and tests.

Decision — Project owner reply in the Epic 1 implementation conversation. Use UX-110 for delegated and personal availability, eligibility and limits. Include read-only planning and assignments. Defer scheduling, reports and configuration screens, including the US-109 assignment shortcut.

## Q-006 · Identity comparison · Resolved

Sources — US-101, US-103, US-111, US-112 and domain model, Identity and privacy. Should names and emails ignore surrounding spaces and case while preserving spelling? This affects registration, reservations, login and recovery.

Decision — Project owner reply in the Epic 1 implementation conversation. Trim surrounding spaces and compare names and emails case-insensitively throughout, preserving displayed spelling.

## Q-007 · Retained Volunteer profiles · Resolved

Sources — US-105, US-107 and US-110. Should the directory and assistance include former Volunteers or only current role holders? Existing assignments must retain their links either way.

Decision — Project owner reply in the Epic 1 implementation conversation. Only current Volunteer role holders appear in the directory and assistance. Keep historical assignment links.

Update — The project owner revised US-107 on 23 December 2026. Every signed-in user can search all other accounts by name, regardless of roles or profile. This supersedes the directory restriction above. Only current Volunteers remain eligible for assistance. Volunteer profile access, login restrictions and email privacy are unchanged.

Further update — Revised BR-010, US-103 AC-05, US-105 AC-08, US-107 AC-01–03 and US-110 AC-07 supersede the earlier profile access rule. Every signed-in user can find every other non-anonymised account and read each existing profile, including retained profiles. Anonymised accounts are excluded from user lists and profile access. Assistance remains limited to current Volunteers with non-anonymised accounts.

## Q-008 · Selecting multiple profiles · Resolved

Sources — US-107 AC-03 and AC-05, UX-107 Interactions and the domain model’s UserAccount profiles. Each account appears once by name only, yet each existing profile must be reachable. All profiles share the same displayed name.

When one account has multiple current or retained profiles, how should viewers distinguish and select them while keeping results names-only? The interaction, accessible link labels and keyboard navigation tests depend on this decision.

Decision — Project owner reply during US-107 validation. Show the account name once and list each existing profile as a separate link, separated by a comma and a space as on the detail screen. Include retained profiles. This qualifies the names-only rule in US-107 and UX-107. Accounts without profiles still show only the name.

## Q-009 · Retired task definitions · Resolved

Sources — US-201 AC-06/07, UX-201 and BR-001. The current model preserves references to deleted definitions but has no retirement marker. BR-001 leaves the storage mechanism open.

Should a definition that remains in the database have an explicit retirement flag, or should removal be the only way to withdraw a task in release one? This determines the configuration schema and which existing rows to exclude from eligibility choices and profiles. BR-005 still checks the stored identity.

Decision — Project owner reply to Q-009 during Epic 2 implementation. Add a retirement flag and continue supporting deleted definitions. Retired and missing definitions are hidden from eligibility and profile screens. Preserve their existing eligibility references.

## Q-010 · Retired activity definitions · Resolved

Sources — Project owner follow-up to Q-009, BR-001 and BR-002. Should ActivityDefinition also have a database-managed retirement flag that prevents new activities from using a retired definition while preserving existing activities and shared task definitions? This affects the schema and activity creation in Epic 3.

If an active activity definition still references a retired task definition, should creation be blocked until the association is corrected? BR-002 requires copying every associated task. This affects validation before activity creation.

Decision — The project owner confirmed both points in the reply to Q-010 during Epic 2.

1. Add a database-managed retirement flag to ActivityDefinition. Retired definitions cannot be used to create new activities. Preserve existing activities and leave shared task definitions unchanged. No configuration GUI is required for this release.
2. Block creation of a new activity if any associated task definition is retired. Require the configuration to be corrected before creation can proceed.
