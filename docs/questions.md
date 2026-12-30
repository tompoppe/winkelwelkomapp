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

## Q-011 · Creation and maintenance · Resolved

Sources — US/UX-301, 302, 305 and 306, Epic 3 UX index and Q-010. May we follow the proposed layouts and Dutch copy, select by type name, show tasks only after saving, and require review of updated details if configuration changed during entry? Should invalid configuration show the UX-301 error without automatic administrator notification? Keep type and copied text read-only and edit staffing one task at a time after creation? These decisions affect the form, validation and save boundaries.

Decision — The project owner approved the Q-011 recommendations in the Epic 3 implementation conversation.

1. Show the activity type name and description. Before saving, show a read-only preview of all mandatory tasks and their default staffing.
2. If configuration changes during entry, preserve the entered dates and times and require the Coordinator to review the updated details before saving.
3. For invalid configuration, show the UX-301 error and direct the Coordinator to the Administrator. Do not send an automatic notification.
4. After creation, the activity type, copied name and description are read-only. Staffing can be edited only after creation, one task at a time.

## Q-012 · Scheduling and assignments · Resolved

Sources — US/UX-303 and 304, BR-002, BR-008 and Q-011.

Decision — In the Epic 3 conversation the project owner requested a calendar for selecting multiple start dates during creation. Create one separate occurrence per selected date with the same activity type, Belgian local hours, mandatory tasks and staffing defaults. Each occurrence remains independently editable.

Decision — The project owner approved the revised Q-012 proposal in the Epic 3 conversation, including the remaining scheduling recommendations.

1. Allow one or more dates across months. Show the Q-011 preview before saving. Save all selected occurrences in one transaction. If any date is invalid or conflicts, save none, highlight the affected dates and preserve the selection for correction.
2. Use “Eindigt de volgende dag” for overnight creation. Reject ambiguous and nonexistent Belgian local times. Use the same UX-303 duplicate message for creation and rescheduling.
3. Keep assignments when rescheduling an individual occurrence. Recalculate working days using the new Belgian start date. The Coordinator handles communication without automatic notifications.

## Q-013 · Planning overview · Resolved

Sources — US/UX-307, UX-109 and Q-005. Extend existing Planning with coverage for current readers, preserve assignment names, list all occurrences chronologically without filters and keep “Geen activiteiten gepland” when empty? Restrict management to Coordinators outside assisted views? This determines the query, displayed data and access checks.

Decision — The project owner approved the Q-013 recommendations in the Epic 3 implementation conversation. Extend existing Planning for Coordinators and Volunteers. Show all scheduled activities in ascending start order without filters. For each task show assigned Volunteer names and counts for assigned, required and unfilled positions. Keep “Geen activiteiten gepland” when empty. Only Coordinators outside assisted Volunteer views may manage activities.

Update — In the UX-307 review the project owner requested the Epic 3 increment now. Revised UX-307, Q503-1–4 and Q603-1–2 supersede the all-dates, unfiltered list. Use monthly navigation, Coordinator activity and date-range scopes, type and vacancy filters, visible staffing totals and role-specific tabs. Keep assistance read-only. Defer assignment controls and warnings to Epic 5 and reports to Epic 6.

## Q-014 · Deletion review · Resolved

Sources — US/UX-308 and BR-014. Use the proposed confirmation with name, interval and consequences for tasks, assignments and reports? Should Annuleren dismiss the review, with no separate cancellation status or notifications? This determines the destructive action and communication flow.

Decision — The project owner approved Q-014 in the Epic 3 implementation conversation. Use the UX-308 review with the name, interval and consequences. Annuleren dismisses it without changes. Confirming deletes only the selected occurrence, its tasks and assignments atomically, including for multi-day creation. Recalculate affected monthly working days. Preserve previous reports, availability and shared configuration. No separate cancellation status or automatic notifications.

## Q-015 · UX-110 calendar reference · Resolved

Sources — UX-110 and US-401–403 attribute the calendar to Epic 2. Q-012 and commit `cdcceee` identify the existing calendar in `src/static/calendar.js` as part of Epic 3 (US-303). UX-401 links to that implementation.

Decision — In the Epic 1 UX review the project owner requested implementation of UX-110 now. Use the existing US-303 calendar for the shared availability editor in line with Q-005 and UX-401. Keep the copied specifications unchanged.

## Q-016 · Shared calendar and monthly limit · Resolved

Sources — Owner's /profile/ redesign request, UX-202, UX-401 and UX-402. The calendar retains a draft across months. The separate limit editor currently saves one month at a time and confirms removal. Should one Opslaan / Annuleren apply to both kinds of changes across all visited months, or should the two editors save separately? This determines draft handling, validation and the save transaction.

Decision — Project owner reply to Q-016 during the profile redesign. Use one Opslaan and one Annuleren for all edited dates and limits across months.

## Q-017 · Monthly comparison on the personal profile · Resolved

Sources — Owner's two-tab redesign, UX-106 and UX-203. The profile currently compares scheduled working days with the saved maximum. Should the comparison remain beside the editable maximum in Beschikbaarheid or be removed from the personal profile? This determines what appears when changing month. Other people's read-only profiles are separate.

Decision — Project owner reply to Q-017 during the profile redesign. Keep the scheduled working-day comparison beside the editable maximum in Beschikbaarheid.

## Q-018 · Coordinator assistance and the two tabs · Resolved

Sources — Owner's /profile/ redesign, UX-110 and UX-403. Personal editing and Coordinator assistance currently share editors. Should the two-tab redesign apply only to the owner's personal profile or also to Vrijwilliger helpen? This determines the assisted editor layout and navigation to assisted Planning.

Decision — Project owner reply to Q-018 during the profile redesign. Combine availability and monthly limits in assistance too. Retain access to assisted Planning.

## Q-019 · Removed roles in Vrijwilligers · Resolved

Sources — Owner's report about Tom Poppe Coordinator in Vrijwilligers, Q-007, Q-008, BR-010 and US-107 AC-03. The account has only the Coordinator role and still has its former Volunteer record. The directory uses the same labels for roles currently assigned and profiles kept after removal.

Should the directory and detail screens distinguish retained profiles with an inactive label, hide them from search results only, or also deny direct access to them? This determines how to present profile links and whether the read-only access rule changes. Retained data and historical assignments must remain intact.

Decision — Project owner reply to Q-019. Show only Coördinator for Tom Poppe Coordinator and block existing links to the former Volunteer profile. This supersedes Q-007 and Q-008 on retained profile access. List only currently assigned roles and check the corresponding role on every direct profile request. Accounts without current roles remain searchable by name. Preserve stored profiles and assignments.

## Q-020 · Calendar visibility in read-only Volunteer profiles · Resolved

Sources — Owner's UX-107 redesign request, Users and roles §§4.2–4.3, UX-203. The requested Mijn gegevens layout includes selected dates. Directory access currently covers eligibility and monthly maximum. Only Coordinators already have access to another Volunteer's availability through assistance. Which viewers should see selected dates? This determines whose responses can include availability. The existing permission for the scheduled-day comparison is separate.

Decision — Project owner reply to Q-020 during the directory profile redesign. Everyone who can open the current Volunteer profile can see the selected dates, including Administrator-only viewers. The profile remains read-only. Only Coordinators can enter assistance. Q-019 still applies to removed roles.

## Q-021 · Same-day warning for multiple tasks in one activity · Resolved

Sources — Owner's report about paired warnings, BR-006, US-505 AC-01 and UX-505 Q505-1. The current rules explicitly require both warnings for two tasks in one occurrence. Should Meerdere opdrachten per dag require two distinct activity occurrences starting on the same Belgian date? This affects assignment previews, saved warnings, totals and the mixed case of several tasks plus another activity.

Decision — Project owner reply to Q-021. For multiple tasks within one occurrence, show only Meerdere taken per activiteit of these two warnings. Meerdere opdrachten per dag requires at least two distinct activity occurrences starting on the same Belgian date for that Volunteer. Both warnings apply when both conditions hold. This supersedes the corresponding BR-006, US-505 AC-01 and UX-505 examples for previews, saved assignments and counts.

## Q-022 · Anonymisation during report review or download · Resolved

Sources — US-103 AC-05 and UX-103 require dummy names on subsequent views and preserve downloaded copies. US-601 AC-13–18 and UX-601 Q601-1 require before-and-after details. US-602 AC-09–16 and UX-602 Q602-1 require identical temporary PDF bytes after planning changes.

If a Volunteer is anonymised after review or generation, should the application mask the former name in the previous review and invalidate any still-open PDF containing it, or may the original name remain visible in that review and temporary PDF until the report view ends? This determines what can appear in the comparison and whether preview, refresh and download must switch to the unavailable-file flow. Previously downloaded files remain unchanged in either case.

Decision — Project owner approval of Q-022 during the Epic 6 review. Mask the original name in previous review comparisons, invalidate temporary PDFs containing it and require a fresh review. Previously downloaded files remain unchanged.

## Q-023 · Independent report tabs in one session · Resolved

Sources — US-602 AC-12–14 and UX-602 Q602-1 tie temporary access to the report tab and say that a new report replaces the previous file in that flow.

If a Coordinator generates a second report in another tab of the same session, do both tabs keep their own PDF or does the second generation invalidate the first tab's PDF? This determines the scope of replacement and the expected two-tab tests. Refreshing the same report must preserve its bytes, and sign-out, session expiry or Coordinator role loss must end access across all tabs.

Decision — Project owner approval of Q-023 during the Epic 6 review. Keep reports independent per tab. Replacement affects only the originating flow. Signing out, session expiry or Coordinator role loss ends access across all tabs.

## Q-024 · Boundary of increment 6B · Resolved

Sources — Epic 6 implementation request, US-601, UX-601 and UX-602. The local specifications describe the entire flow without assigning steps to increments. Does 6B cover period selection and fresh validation review, leaving change comparison and PDF generation and download to subsequent increments? This determines the last available action on the report screen.

Decision — Project owner reply to Q-024. Increment 6B ends with fresh validation review. Change comparison and PDF generation and download belong to 6C and 6D.

## Q-025 · Successful final check in 6C · Resolved

Sources — Q-024, US-601 AC-13–18 and UX-601 Q601-1. The final check hands unchanged data to PDF generation. Should 6C stop at comparison and capture of the checked schedule, with an explicit final-check action until 6D adds PDF generation, preview and download? This determines what a successful final check delivers in this increment.

Decision — Project owner reply to Q-025. Increment 6C compares the latest review and captures the checked schedule using a final-check button. All PDF work belongs to 6D.
