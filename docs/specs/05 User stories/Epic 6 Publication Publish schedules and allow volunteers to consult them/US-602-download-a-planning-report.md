# US-602 — Download a planning report

## User story

As a Coordinator, I want to download the generated schedule so that I have a read-only copy of the planning at the time of publication.

## Description

1. Generate a report for the chosen period as described in US-601.
2. Optionally select **Voorbeeld bekijken** to inspect the generated PDF.
3. Select **Downloaden** to save that PDF. Retain the downloaded copy if it will be needed later.
4. While I stay on this screen and remain signed in as a Coordinator, I can refresh or download the same PDF again. Leaving the report ends access to the temporary copy.
5. To obtain an updated schedule or replace a missing file, start a new review under US-601.

### Example — Extract from a Dutch report

**Winkel Welkom — Planning**  
**Periode:** 01/01/2027 – 31/01/2027  
**Aangemaakt op:** 27/12/2026 om 09:45

#### Vrijdag 8 januari 2027

**Winkelopening · 09:00 – 12:00**

| Taak | Vrijwilligers | Open plaatsen |
| --- | --- | ---: |
| Onthaal | Jan Peeters, Marie Janssens | 0 |
| Groenten | Luc Willems | 1 |
| Kassa | Anne Maes, Paul Jacobs | 0 |
| Magazijn | — | 2 |

**Goederentransport · 14:00 – 16:00**

| Taak | Vrijwilligers | Open plaatsen |
| --- | --- | ---: |
| Chauffeur | Peter Claes | 0 |
| Laden en lossen | Marc Wouters | 1 |

*Dit rapport is een momentopname. Raadpleeg de applicatie voor de meest recente planning.*

## Preconditions

- I am signed in with the Coordinator role.
- A report has been generated for the selected period.

## Acceptance criteria

### AC-01 — Download the snapshot

- **Given** I generated a report  
- **When** I download and open it  
- **Then** the file reflects the planning at generation time. It provides no way to edit operational planning.

### AC-02 — Preserve previous copies

- **Given** I downloaded a report and a Coordinator later replaces a Volunteer and deletes another activity  
- **When** I generate and download a new report for the same period  
- **Then** the new report reflects the replacement and excludes the deleted activity. The earlier copy remains unchanged.

### AC-03 — Use scheduled data

- **Given** a source activity or task definition has been renamed or removed  
- **When** I download a new report containing the scheduled activity  
- **Then** the report uses the copied operational data and retained identities without requiring the original configuration to exist.

### AC-04 — Protect personal information

- **Given** the schedule includes other users  
- **When** I inspect the downloaded report  
- **Then** the PDF excludes all email addresses, Volunteer availability, monthly commitments and internal identifiers.

### AC-05 — Restrict download access

- **Given** a user has no Coordinator role  
- **When** they attempt to preview or download a generated report through the application  
- **Then** access is denied. Volunteers can still consult the current schedule under US-603.

### AC-06 — Produce a printable Dutch PDF

- **Given** I generate a report in the first release  
- **When** I preview or download it  
- **Then** PDF is the only format. The report uses Dutch labels, Winkel Welkom branding, A4 portrait pages and page numbers. Each activity stays together on one page whenever it fits.
- **And** the report shows the selected period, generation date and Belgian-local time, and the snapshot notice in the example above. The filename follows `Planning_YYYY-MM-DD_YYYY-MM-DD.pdf` using the start and end dates, for example `Planning_2027-01-01_2027-01-31.pdf`.

### AC-07 — Organise the schedule by date, activity and task

- **Given** the period includes several activities  
- **When** I read the PDF  
- **Then** activities appear in chronological order by start date and time, grouped under their Belgian-local start date. Each activity shows its name, start and end times and the end date if it ends on a different day.
- **And** each task lists its name, assigned Volunteer names and number of open positions.

### AC-08 — Show shortages and keep warnings in the application

- **Given** the schedule contains a fully staffed task, a partially staffed task and an entirely unstaffed activity, with unresolved validation warnings  
- **When** I inspect the PDF  
- **Then** every task appears. Open positions equal required staffing minus distinct assigned Volunteers per task. A filled task shows zero, and an unstaffed task shows its full requirement with a dash in the Volunteer column.
- **And** the PDF excludes validation warnings. Coordinators can still review them under US-503, US-504 and US-505.

### AC-09 — Download exactly what was previewed

- **Given** I select **Voorbeeld bekijken** and another Coordinator changes the planning afterwards  
- **When** I select **Downloaden** for the previewed report  
- **Then** I receive the identical PDF, including the original generation timestamp and assignments. Downloading does not regenerate the report.

### AC-10 — Allow immediate download

- **Given** a report is ready  
- **When** I select **Downloaden** without previewing it  
- **Then** the download starts without a separate publication confirmation or approval. The application does not automatically distribute the report.

### AC-11 — Keep no report archive

- **Given** I have finished previewing or downloading a report  
- **When** I later need a copy  
- **Then** the application provides no persistent PDF storage, publication history or retrieval of earlier reports for any Coordinator. I am responsible for retaining downloaded copies. Generating another report uses the current planning under US-601.

### AC-12 — Keep the same PDF through a refresh

- **Given** I remain authorised in the same report tab and signed-in session  
- **When** I open or close the preview, refresh that page or download repeatedly  
- **Then** I can still download the identical PDF with the original timestamp, even if planning has changed. There is no separate report expiry timer.

### AC-13 — End access on departure or replacement

- **Given** a report is ready  
- **When** I return to planning, navigate to another application screen, close the report tab or generate a replacement  
- **Then** the previous PDF is no longer available through the application. Leaving requires no confirmation, even before the first download. Copies I already saved remain unchanged.

### AC-14 — End access when authorisation ends

- **Given** a report is available to me  
- **When** I sign out, my session expires or I lose the Coordinator role  
- **Then** the application clears the preview and denies further access to that PDF, including direct requests. Signing in again does not restore the old file.

### AC-15 — Retry a failed download

- **Given** my download fails and the generated file is still available to me  
- **When** I select **Opnieuw proberen**  
- **Then** the application retries the original download without regenerating the PDF or changing its timestamp.

### AC-16 — Recover from an unavailable PDF

- **Given** I am still an authorised Coordinator but the temporary PDF is unavailable  
- **When** I try to open or download it  
- **Then** I see that the file is unavailable and that planning may have changed. I can select **Nieuw rapport aanmaken** or **Terug naar planning**. The system never silently creates a replacement.

### AC-17 — Review current planning before regenerating

- **Given** the previous PDF is unavailable  
- **When** I select **Nieuw rapport aanmaken**  
- **Then** I return to US-601 with the previous dates preselected when available. I can adjust the dates and review fresh validation results before selecting **Rapport aanmaken**.

## Related specifications

- **Business rules** — [BR-001, BR-004, BR-010, BR-011, BR-013, BR-014](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)
- **Screens or wireframes** — [UX-602 — Planningsrapport downloaden](https://docs.google.com/document/d/158FlehlQrKCS1qADu5bGk7vzjXw4KM58/edit) · [UX-601 — Planningsrapport](https://docs.google.com/document/d/1OkGd5xyw_33BiUe-5mAUUSmllgXzVvL-/edit)
- **Related stories** — [US-308](https://drive.google.com/open?id=1S0-I7rdGio9WeCyeQp7LHn3fEL_TYp5c) · [US-502](https://drive.google.com/open?id=1T4om_vN438FuC55mRaGgct5lCmqoMG19) · [US-503](https://drive.google.com/open?id=1AXeh1JTftvHCe38DcVPiEdDil1c03VZ_) · [US-504](https://drive.google.com/open?id=1yVyYR9N0-lHncJlMru0cc8pwXfKjzaxc) · [US-505](https://drive.google.com/open?id=1yGzkd8q97IA_0K5qieoqwk2_tykdTRb9) · [US-601](US-601-generate-a-planning-report.md) · [US-603](US-603-consult-the-full-current-planning.md)
- **Sources** — [Product vision §5](https://drive.google.com/open?id=1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc) · [Users and roles §4](https://drive.google.com/open?id=1wgVq3KZna7GKRd6B4_tfWxRuOIQYW4Ct) · [Domain model, ontology and taxonomy](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA) · [Domain glossary](https://drive.google.com/open?id=1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG)

## Open items

None.
