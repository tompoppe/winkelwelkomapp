# UX-602 — Planningsrapport downloaden

**User role** — Coordinator  
**Related story** — [US-602](https://docs.google.com/document/d/1HAYyDlaQUQz16Li9Aom7Ay59_p8_KadJ/edit) · [BR-001, BR-004, BR-010–BR-011, BR-013–BR-014](https://docs.google.com/document/d/1X-5y4thoqCplbdFrgTnDrF3sFKNus84l/edit)  
**Existing UX** — [UX-109](https://docs.google.com/document/d/1-8-G5ZfShMSNXtAPzmZkPSeMl0aDqEoy/edit) · [UX-103](https://docs.google.com/document/d/1Oz6kMFlxXe8BHO_Ua0qbuTeojvfWwJEF/edit) · [UX-308](https://docs.google.com/document/d/1tVc4VwMSPUaLfp0LPQcCAk3ynqRP1kxw/edit)  
**Related stories** — [US-502](https://docs.google.com/document/d/1T4om_vN438FuC55mRaGgct5lCmqoMG19/edit) · [US-503](https://docs.google.com/document/d/1AXeh1JTftvHCe38DcVPiEdDil1c03VZ_/edit) · [US-504](https://docs.google.com/document/d/1yVyYR9N0-lHncJlMru0cc8pwXfKjzaxc/edit) · [US-601](https://docs.google.com/document/d/1OKhLUpqDuZh8YizxTOG_tATS7oGEheFC/edit) · [US-603](https://docs.google.com/document/d/1md_0BmzdhIJzg6W5E5M7FzUBjoeLwY4u/edit)  
**Shared conventions** — [Design system](https://docs.google.com/document/d/1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9/edit) · [Localization](https://docs.google.com/document/d/1zenUuCka9wZOd_7YTGQWhg32WoyxKbLY/edit) · [Permissions](https://docs.google.com/document/d/1wgVq3KZna7GKRd6B4_tfWxRuOIQYW4Ct/edit)

## User goal

Preview or save exactly the generated schedule and understand how it differs from current planning.

## Layout and wireframes

| Illustrated state | Desktop | Mobile |
| --- | --- | --- |
| Generated file with optional preview open | [Desktop](https://drive.google.com/file/d/1Rc7o4jwfOFked38YHClWDSRfPglb76mw/view) | [Mobile](https://drive.google.com/file/d/1B9tJzp9BWzreNIP8MESh8RUp7UQsj6px/view) |
| Temporary PDF unavailable · authorised Coordinator | [Desktop](https://drive.google.com/file/d/1jzIA2XDYAji-EnSoUU6w4fzl7RvsatqF/view) | [Mobile](https://drive.google.com/file/d/1_GUmKyIutBmETfgB18YS7wuJwAnlWXbu/view) |

The wireframes illustrate the ready and recovery states. Sample planning data and placement are illustrative. The controls, messages and behaviours below apply.

## Entry and exit

Open the **Planningsrapport** result area only after [UX-601](https://docs.google.com/document/d/1OkGd5xyw_33BiUe-5mAUUSmllgXzVvL-/edit) Q601-1 succeeds and creates a PDF. A refreshed review, empty period or failed check stays in UX-601. Preview and download use the same PDF created from the data captured by the successful final check, even if planning changes during rendering. Exclude the change notice, comparisons and validation details from the file.

Display the selected period and Belgian-local generation timestamp, followed by **Voorbeeld bekijken** and **Downloaden**. Keep **Terug naar planning** available. Display this notice below the download action while the file remains available, including during preview.

> **Bewaar de pdf zelf.**  
> Het rapport blijft beschikbaar zolang je dit scherm niet verlaat en je aangemeld blijft. De applicatie bewaart geen eerdere rapporten.

## Interactions and screen states

| State or action | Response |
| --- | --- |
| Generating | Announce progress. Do not offer a stale file for the new request. |
| Ready | Allow immediate download. Preview is optional. No extra publication confirmation, approval or sending step. |
| Voorbeeld bekijken | Display the generated PDF. Keep the same snapshot available for download even if operational planning changes meanwhile. |
| Downloaden | Deliver the same PDF bytes, assignments and timestamp. Use `Planning_YYYY-MM-DD_YYYY-MM-DD.pdf`, for example `Planning_2027-01-01_2027-01-31.pdf`. |
| Preview fails while the PDF remains available | Explain the failure and allow another preview attempt. Keep **Downloaden** available independently. |
| Download fails while the PDF remains available | Show “Het downloaden is mislukt. Probeer het opnieuw.” Offer **Opnieuw proberen** for the same file. |
| PDF unavailable to an authorised Coordinator | Show the recovery state below. Never automatically regenerate a report. |
| Access denied | Recheck Coordinator permission for both preview and download, including direct requests. UX-603 remains available to authorised Volunteers. |

## Confirmed decision Q602-1 — Temporary PDF access

The generated PDF belongs to the current report view in the signed-in Coordinator’s tab. There is no separate report expiry timer. Recheck access for each request, including a refresh or retry.

| Event | Behaviour |
| --- | --- |
| Open or close the preview, refresh the same page or download again | Keep the same PDF and generation timestamp. A refresh never runs generation again. |
| Another Coordinator changes the planning | Keep the same snapshot. A new review is needed to obtain an updated schedule. |
| **Terug naar planning**, navigation to another application screen or closing the report tab | End access without a confirmation dialog, even before the first download. Returning later cannot restore the file. |
| A new report is generated | Replace the temporary PDF. Only the new file is available in this flow. |
| Sign-out, session timeout or loss of Coordinator rights | End access, clear the restricted preview and apply the existing sign-in or access-denied flow. Do not offer report actions without authorisation. |

Copies already downloaded remain unchanged. The application provides no archive, history, retrieval or resend function.

### Recovery when the file is unavailable

If an authorised Coordinator requests a missing PDF, including on refresh or retry, replace the preview and file actions with the following message. Announce it and make both actions reachable by keyboard. Stack the actions on narrow screens.

> **Het rapport is niet meer beschikbaar.**  
> Maak een nieuw rapport aan op basis van de huidige planning. Deze kan intussen gewijzigd zijn.

- **Nieuw rapport aanmaken** — Return to [UX-601](https://docs.google.com/document/d/1OkGd5xyw_33BiUe-5mAUUSmllgXzVvL-/edit) with the previous period preselected when available. Start a fresh review of current planning. Only **Rapport aanmaken** can generate a new PDF after validation.
- **Terug naar planning** — Restore the originating planning overview without generating a file.

## Printable output

Produce only a branded Dutch A4 portrait PDF with page numbers. Keep an activity together on a page whenever it fits. Use the same printable document on mobile and desktop.

| Region | Required content |
| --- | --- |
| Header | Winkel Welkom branding, **Winkel Welkom — Planning**, **Periode**, **Aangemaakt op**, date and local time |
| Date group | Belgian-local start date, in chronological order |
| Activity | Copied name, start and end times, with the actual end date when different. Sort by start date and time. |
| Task table | **Taak**, **Vrijwilligers**, **Open plaatsen**. Use scheduled task data and assigned names. Use UX-103 dummy names for anonymised people. |
| Snapshot notice | Dit rapport is een momentopname. Raadpleeg de applicatie voor de meest recente planning. |

Use the scheduled requirement less distinct assigned people per task. Show **0** for filled tasks. For an empty task print **—** and the full requirement. Include completely unstaffed activities. Preserve copied names and retained identities after configuration changes. Remove deleted activities only from subsequent reports.

Exclude email addresses, availability, monthly commitments, internal identifiers and validation warnings from the file and preview. Include no operational editing controls. Keep the Coordinator’s warning review in the application.

## Responsive layout and accessibility

On narrow screens keep the download action reachable independently of the preview. Use labelled controls, keyboard access and status feedback. Allow inspection of the full page at readable zoom. Use real text, clear table headers and numeric open counts that remain legible in grayscale.

## Shared safeguards

Follow UX-109 for the signed-in header, role-based navigation and mobile **Menu**. Recheck permissions on every request. Clear restricted data on access loss. Use Dutch (Belgium), local dates in dd/MM/yyyy and times in HH:mm (Europe/Brussels). Support keyboard operation, visible focus, labelled controls, status announcements and reflow at 320 CSS px and 200% zoom. Aim for 44 px controls. Prevent repeated submissions while busy.

## Acceptance checks from US-602

- [ ] **AC-01 — Download the snapshot** — Save the generated file and verify its original planning and read-only content.
- [ ] **AC-02 — Preserve previous copies** — Replace and delete after saving. Generate again and compare both copies.
- [ ] **AC-03 — Use scheduled data** — Rename or remove a source definition. Verify copied activity and task data.
- [ ] **AC-04 — Protect personal information** — Inspect every page for excluded personal information and internal identifiers.
- [ ] **AC-05 — Restrict download access** — Deny preview and download without the Coordinator role.
- [ ] **AC-06 — Produce a printable Dutch PDF** — Check PDF-only output, filename, A4 portrait, page breaks, branding, page numbers, notice and timestamp.
- [ ] **AC-07 — Organise the schedule by date, activity and task** — Check chronological groups, overnight end date, task names, people and vacancies.
- [ ] **AC-08 — Show shortages and keep warnings in the application** — Compare full, partial and unstaffed tasks. Check that internal warnings are absent.
- [ ] **AC-09 — Download exactly what was previewed** — Change planning after preview. Compare preview and download byte for byte and verify the timestamp.
- [ ] **AC-10 — Allow immediate download** — Download without preview, additional confirmation or distribution.
- [ ] **AC-11 — Keep no report archive** — Leave the flow. Verify no archive and that a new generation uses current data.
- [ ] **AC-12 — Keep the same PDF through a refresh** — Open and close the preview, download, change planning elsewhere, refresh the same tab and download again. Compare file bytes and timestamps.
- [ ] **AC-13 — End access on departure or replacement** — Leave before downloading without a prompt. Test return to planning, other navigation, tab closure and replacement separately. Verify that returning cannot recover the old file.
- [ ] **AC-14 — End access when authorisation ends** — Test sign-out, timeout and role loss. Check the preview disappears, old requests fail and restricted recovery actions are unavailable.
- [ ] **AC-15 — Retry a failed download** — Simulate a failed transfer. Check the Dutch error and retry after a planning change. Confirm the original file is delivered.
- [ ] **AC-16 — Recover from an unavailable PDF** — Simulate a missing PDF on preview, refresh and download. Check the recovery message and both actions. Verify that returning to planning creates no file.
- [ ] **AC-17 — Review current planning before regenerating** — Recover with and without retained dates. Check the period, fresh validation and review. Change planning again and verify UX-601 Q601-1 applies.

## Open questions

None.
