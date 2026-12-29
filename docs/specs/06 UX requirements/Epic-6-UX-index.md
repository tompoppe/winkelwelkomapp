# Epic 6 · Winkel Welkom — UX index

**Scope** — Publication, US-601 to US-604. Report generation, PDF download and current schedules.

**Status** — All six Epic 6 UX questions are resolved. Each layout links to its source story, related UX and illustrative wireframes. The acceptance checklists remain available for implementation testing.

**Conventions** — Specifications in English. Interface and PDF in Dutch (Belgium). Dates use dd/MM/yyyy, times use HH:mm and the local calendar follows Europe/Brussels. Follow the existing navy header, logo, role-based navigation, mobile Menu and accessible controls.

## Screen layouts and wireframes

| Layout | Story | Dutch heading | Illustrated state | Desktop | Mobile |
| --- | --- | --- | --- | --- | --- |
| [UX-601](https://docs.google.com/document/d/1OkGd5xyw_33BiUe-5mAUUSmllgXzVvL-/edit) | [US-601](https://docs.google.com/document/d/1OKhLUpqDuZh8YizxTOG_tATS7oGEheFC/edit) | Planningsrapport | Full report period · unique warning counts | [Desktop](https://drive.google.com/file/d/11v0cSYsUu-8D5L5xJ6VupQm5pCCh28nl/view) | [Mobile](https://drive.google.com/file/d/16FTgXsX4OvonxHjMidX-oJu3_6I7KVxg/view) |
| [UX-602](https://docs.google.com/document/d/158FlehlQrKCS1qADu5bGk7vzjXw4KM58/edit) | [US-602](https://docs.google.com/document/d/1HAYyDlaQUQz16Li9Aom7Ay59_p8_KadJ/edit) | Planningsrapport downloaden | Generated file with optional preview open | [Desktop](https://drive.google.com/file/d/1Rc7o4jwfOFked38YHClWDSRfPglb76mw/view) | [Mobile](https://drive.google.com/file/d/1B9tJzp9BWzreNIP8MESh8RUp7UQsj6px/view) |
| [UX-603](https://docs.google.com/document/d/133BkQRd1Gh6k-9D5h3oa13frNopTRAL-/edit) | [US-603](https://docs.google.com/document/d/1md_0BmzdhIJzg6W5E5M7FzUBjoeLwY4u/edit) | Volledige planning | Volunteer-only view · personal highlight | [Desktop](https://drive.google.com/file/d/13WbUgaSRQPEYsvfpXN6WLjM5QxYdKo_N/view) | [Mobile](https://drive.google.com/file/d/1QPEYuocmRLqgF1eGU2KrTvLekq17LbiV/view) |
| [UX-604](https://docs.google.com/document/d/1RkTTdu4qFX7tSFL9IHfYNLe_GYiT7nfY/edit) | [US-604](https://docs.google.com/document/d/1506mfaTTTLcRZYhpH0SgYzVSDUl6hx8r/edit) | Mijn planning | Combined roles · read-only personal tab | [Desktop](https://drive.google.com/file/d/1buwgfufblK5RfwP43RFVczI6iRu8ystI/view) | [Mobile](https://drive.google.com/file/d/1W2qr_J5cQHRBVJoF2piF2-mfsTyT_yGM/view) |

**UX-601 changes after review** — [Desktop](https://drive.google.com/file/d/12hp6y6Df2LLxV-NIwHSzSIG1w_H-zq8z/view) · [Mobile](https://drive.google.com/file/d/1lOw5V3RYnGhxMOPNS1sCtK-jjjXL2VyL/view)

**UX-602 temporary PDF unavailable** — [Desktop](https://drive.google.com/file/d/1jzIA2XDYAji-EnSoUU6w4fzl7RvsatqF/view) · [Mobile](https://drive.google.com/file/d/1_GUmKyIutBmETfgB18YS7wuJwAnlWXbu/view)

**UX-604 assisted consultation** — [Desktop](https://drive.google.com/file/d/1HqvPE_pBxvwsdsBCx2rce9sAMvLSlAhw/view) · [Mobile](https://drive.google.com/file/d/1WWBBHz1M47WZTv-Nqg3v-WARODurTet4/view)

**UX-604 multiple tasks · collapsed** — [Desktop](https://drive.google.com/file/d/16dWvtNy5H54Ygb6qrN58SXlbjU1763CW/view) · [Mobile](https://drive.google.com/file/d/1VlN9pfG_9cbSaVCO0_mhIRBbOuDISzM5/view)

**UX-604 multiple tasks · expanded** — [Desktop](https://drive.google.com/file/d/1tar-rN9K_8ilEI7Owo3VM9c3u1PbvBGc/view) · [Mobile](https://drive.google.com/file/d/1YY_P3t3UieZHAwuwjjJe5o3jvjSSQbBa/view)

## Two uses of Planning

- **Consult current work** — A Volunteer opens **Mijn planning** (UX-604) and switches to **Volledige planning** (UX-603) without losing the selected month. Both views work before any report exists. Reopening them reflects subsequent changes.
- **Generate a snapshot** — A Coordinator opens **Planningsrapport** from UX-503, checks the final period (UX-601) and downloads the PDF with or without preview (UX-602). Generation leaves operational planning editable. A later change never alters a previously generated file.

## Access and information

| Context | Personal assignments | Full current schedule | Operational actions |
| --- | --- | --- | --- |
| Volunteer only | Own, default tab | Read-only, names and staffing | None |
| Coordinator only | Selected Volunteer during assistance | Yes | In own operational context |
| Volunteer and Coordinator | Own by default, selected person during assistance | Yes | Retain Coordinator rights in own context |
| Administrator only | No | No | No planning rights |

Assisted consultation follows UX-110. Keep the actor’s account menu, target banner and **Stoppen**. Use **Planning van [naam]** and the target’s highlights without **(ik)**. Never expose another person’s email address. Anonymised names follow UX-103.

| Information | Current Volunteer view | Coordinator review | Downloaded PDF |
| --- | --- | --- | --- |
| Scheduled activities, tasks and assigned names | Full tab, with personal cues | Current data | Snapshot at generation |
| Staffing | Ratios and open positions | Required, filled, missing | Open positions per task |
| Monthly comparison | Own personal summary or assisted target | Relevant people | Excluded |
| Validation results | Excluded | Counts and assignment detail | Excluded |
| Later changes | Visible on reopening | Recheck current data | Generate again for a new copy |

## Existing UX and dependencies

- [UX-109](https://docs.google.com/document/d/1-8-G5ZfShMSNXtAPzmZkPSeMl0aDqEoy/edit) and [UX-110](https://docs.google.com/document/d/1d91etLcItsDaJZZaI7QuoVNFumANF5No/edit) define navigation, permissions and assistance. [UX-403](https://docs.google.com/document/d/11bbab8hFSx-_2SWFHu8aTPiR_QtdbWmz/edit) illustrates the existing assisted section links.
- [UX-203](https://docs.google.com/document/d/17s4TVSXKV6LqLks5a77Pv-oPEESuTPT2/edit) supplies the monthly calculation. US-604 specifies **Maandmaximum** and **Geen maandmaximum** in the personal summary. The earlier profile retains **Maandlimiet**.
- [UX-303](https://docs.google.com/document/d/18oMiZU-Ln516JoAdeGhRnUS9IKSu3R4q/edit) and [UX-401](https://docs.google.com/document/d/1UL6ibV9Q5_EuEWrUxs1QVObceyW_nnPc/edit) supply the calendar interaction. Report dates allow past and future dates. They do not inherit availability editing restrictions.
- [UX-307](https://docs.google.com/document/d/1HpBUrgiUmyMS2dRR8KDo35aj-Xix8HwF/edit) and [UX-503](https://docs.google.com/document/d/1AiYw7SCU2DMNc8porg3EkaqVdhHYJgD-/edit) supply the shared activity list and staffing calculations. [UX-504](https://docs.google.com/document/d/1RhhpQnT_JAYYIpDLIhlgfMGt7DnISpXO/edit) and [UX-505](https://docs.google.com/document/d/1tlN6n96e8bG0j1lZr2wG1pYcehbq05Sz/edit) supply the fresh pre-generation check and Coordinator-only explanations. US-601 and US-602 clarify the report boundaries, format and retention left open in BR-011.

## Confirmed shared planning behaviour

[UX-503](https://docs.google.com/document/d/1AiYw7SCU2DMNc8porg3EkaqVdhHYJgD-/edit) Q503-1 through Q503-4 apply across the shared overview. Folded activities keep their name, date, full interval, filled/required positions and open count on one desktop line with wrapping on mobile. Only operational Coordinators see warning counts.

**Mijn planning** remains read-only. Combined users open it first, then select **Volledige planning** to manage work. A Coordinator alone starts directly on the full schedule. Both tabs retain month and year. From a single occurrence or custom range, personal planning restores the last selected month or the current Belgian month. Returning restores the prior Coordinator review and filters unless another month was explicitly selected in personal planning.

Use inclusive local start dates. Combined filters affect displayed staffing totals. They never restrict the final report period or hide relevant external conflicts from validation.

### Confirmed monthly navigation

[UX-603](https://docs.google.com/document/d/133BkQRd1Gh6k-9D5h3oa13frNopTRAL-/edit) Q603-1 keeps the Volunteer-only type and vacancy filters across tab switches, month changes and **Vandaag**. Leaving **Planning** or signing out resets them to **Alle activiteiten** and vacancies off. **Mijn planning** always includes all personal assignments for its month.

Q603-2 applies to UX-307, UX-503, UX-603 and UX-604. For the current month, position at the first visible start today, otherwise the next this month, otherwise the most recent earlier start. In other months, use the first visible start. Use personal assignments in the personal tab. Keep the selected month for empty results. Returning from edits still restores the previous position.

### Confirmed warning counts before generation

[UX-504](https://docs.google.com/document/d/1RhhpQnT_JAYYIpDLIhlgfMGt7DnISpXO/edit) Q504-1 and Q504-2 apply to [UX-601](https://docs.google.com/document/d/1OkGd5xyw_33BiUe-5mAUUSmllgXzVvL-/edit). Count each distinct violation once across the entire final report period. Ignore overview filters and show all affected assignments when a category is opened. Restore the previous filters on return. Keep validation details and counts out of the PDF.

### Confirmed changes after review

[UX-601](https://docs.google.com/document/d/1OkGd5xyw_33BiUe-5mAUUSmllgXzVvL-/edit) Q601-1 applies on every **Rapport aanmaken**. Recheck the selected period against the latest review. If report content or validation details changed, show previous and current results and affected assignments without creating a file, even when counts match. The Coordinator can try again immediately or return to planning. An unchanged result generates the PDF from the checked data. UX-602 uses that same file for preview and download.

### Confirmed temporary PDF access

[UX-602](https://docs.google.com/document/d/158FlehlQrKCS1qADu5bGk7vzjXw4KM58/edit) Q602-1 keeps the identical PDF available through preview, repeated downloads and refresh in the same report tab. There is no separate report expiry timer. Leaving the view, closing the tab, generating a replacement, signing out, session expiry or losing Coordinator access ends access to the previous file. Leaving requires no confirmation.

Retry a failed download against the same file. If the file is unavailable, an authorised Coordinator can return to planning or select **Nieuw rapport aanmaken** for a fresh UX-601 review with the previous dates when available. Never regenerate automatically or retain a report archive.

### Confirmed personal planning behaviour

[UX-604](https://docs.google.com/document/d/1RkTTdu4qFX7tSFL9IHfYNLe_GYiT7nfY/edit) Q604-1 keeps **Toewijzingen** as a shortcut from the Volunteer’s own profile or assistance to the corresponding personal tab. Assisted **Planning** opens **Volledige planning**. Retain the selected month and year or use the current Belgian month if none is selected. Keep both tabs read-only during assistance.

Q604-2 keeps every assigned task visible. Each activity occurrence has one independent expansion control and one shared **Taken en vrijwilligers** section beneath its last task row. Multiple tasks on one local start date count as one working day.

## Open questions

None for Epic 6 UX.

## Acceptance review

Use the 67 numbered acceptance checks and five additional checks in the four layouts. For a cross-epic test, generate and preview a report. Replace a Volunteer in current planning. Confirm the new name appears on reopening both affected schedules, the download still matches the preview, and a newly generated PDF shows the replacement. Check the same case in assisted consultation without exposing the Coordinator’s own personal data.

## Source documents and folders

[Product vision](https://docs.google.com/document/d/1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc/edit) · [Users and roles](https://docs.google.com/document/d/1wgVq3KZna7GKRd6B4_tfWxRuOIQYW4Ct/edit) · [Domain model](https://docs.google.com/document/d/1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA/edit) · [Glossary](https://docs.google.com/document/d/1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG/edit) · [Business rules](https://docs.google.com/document/d/1X-5y4thoqCplbdFrgTnDrF3sFKNus84l/edit) · [Localization](https://docs.google.com/document/d/1zenUuCka9wZOd_7YTGQWhg32WoyxKbLY/edit) · [Design system](https://docs.google.com/document/d/1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9/edit)

[Epic 6 user stories](https://drive.google.com/drive/folders/1b3g5TY_yYJ1OsEtmyv8c0hy1R4Lfx-QO) · [Screen layouts](https://drive.google.com/drive/folders/1-ZAIPnYOvc9TYn71yuJmHZWIwLPpLA28) · [Wireframes](https://drive.google.com/drive/folders/1nTZr4_OAVReB4mE9Gqgfm3zzGphgiRmt) · [UX requirements](https://drive.google.com/drive/folders/1V0OIlPZxhn0f50X95UYAlcNfAPIdhnsE) · [Epic 3 UX index](https://docs.google.com/document/d/1cj0pmOMy3L5BCcJGrDSB3DdTagOTpeta/edit) · [Epic 4 UX index](https://docs.google.com/document/d/1OpufcdBuDAnreHvqmVM7ILO9bIYznNiK/edit)
