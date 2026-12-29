# Epic 5 · Winkel Welkom — UX index

**Scope** — Planning, US-501 to US-505. Manual assignment, task coverage and validation.

**Status** — All nine Epic 5 UX questions are resolved. Each layout links to its source story, related UX and illustrative wireframes. The acceptance checklists remain available for implementation testing.

**Conventions** — Specifications in English. Interface and PDF in Dutch (Belgium). Dates use dd/MM/yyyy, times use HH:mm and the local calendar follows Europe/Brussels. Follow the existing navy header, logo, role-based navigation, mobile Menu and accessible controls.

## Screen layouts and wireframes

| Layout | Story | Dutch heading | Illustrated state | Desktop | Mobile |
| --- | --- | --- | --- | --- | --- |
| [UX-501](https://docs.google.com/document/d/1gVckr3RVaqIp4VzXzQQRciGGCt5eFa2S/edit) | [US-501](https://docs.google.com/document/d/1ffu-b-3BE_J4-tNq-YgK86p9lIdSUDj1/edit) | Vrijwilliger toewijzen | Compare candidates before choosing | [Desktop](https://drive.google.com/file/d/1Sz-Ak4qI1LFfS_PKrWi6i5rgf3_n4xd4/view) | [Mobile](https://drive.google.com/file/d/1SRYowIrPG51qkZ-f4gfpGTrExGzfF-mQ/view) |
| [UX-502](https://docs.google.com/document/d/1-vnNyy1E13JRNcMkHjWUHMLym-S9AuDE/edit) | [US-502](https://docs.google.com/document/d/1T4om_vN438FuC55mRaGgct5lCmqoMG19/edit) | Vrijwilliger verwijderen of vervangen | Review a replacement | [Desktop](https://drive.google.com/file/d/1yfQeCeue5ChGbYY6VrqIH5QqLwtA6jwd/view) | [Mobile](https://drive.google.com/file/d/1PII6aLQtHxfQRV7KySdMsr7ixy4tO1xs/view) |
| [UX-503](https://docs.google.com/document/d/1AiYw7SCU2DMNc8porg3EkaqVdhHYJgD-/edit) | [US-503](https://docs.google.com/document/d/1AXeh1JTftvHCe38DcVPiEdDil1c03VZ_/edit) | Planning | Combined roles · filtered to Onderhoud | [Desktop](https://drive.google.com/file/d/1NzS1d8amaE_Ex4FY6WxrO2tgKmF7OoK7/view) | [Mobile](https://drive.google.com/file/d/1Jrce-Pu4tHXYcsmHqlDyrVFUaD0NJFvW/view) |
| [UX-504](https://docs.google.com/document/d/1RhhpQnT_JAYYIpDLIhlgfMGt7DnISpXO/edit) | [US-504](https://docs.google.com/document/d/1yVyYR9N0-lHncJlMru0cc8pwXfKjzaxc/edit) | Planning controleren | Full month · one overlap, two affected assignments | [Desktop](https://drive.google.com/file/d/1HAYN4ZDohlyl4Z3FFo4eOnYhCgZTEtzq/view) | [Mobile](https://drive.google.com/file/d/1UIFghlHH4RlyoSudNJ8qPjg67LUbrvzp/view) |
| [UX-505](https://docs.google.com/document/d/1tlN6n96e8bG0j1lZr2wG1pYcehbq05Sz/edit) | [US-505](https://docs.google.com/document/d/1yGzkd8q97IA_0K5qieoqwk2_tykdTRb9/edit) | Waarschuwingen bij toewijzing | Filtered-out assignment · four warnings | [Desktop](https://drive.google.com/file/d/1vzNQkxS3wm0DRL3-fjTzsE5hExl6zyL_/view) | [Mobile](https://drive.google.com/file/d/1wCwqisw5yncx1kftZjQVjTnWw1LO1jHH/view) |

**UX-502 removal confirmation** — [Desktop](https://drive.google.com/file/d/1ylC0bQt37UFZxpfdosILhDBwew0TH_ni/view) · [Mobile](https://drive.google.com/file/d/1K7maHZYC-JjzqNX5aeN9ES8nfRxFlLI0/view)

## How the screens work together

1. **Planning** extends UX-307. Choose a month, one occurrence or a range. Read the staffing totals and expand a task (UX-503).
2. To fill a position, compare eligible people (UX-501). To adjust an occupied position, choose **Vervangen** or **Verwijderen** (UX-502). A replacement uses the same candidate list and commits in one operation.
3. Review the automatic results or use **Controleer planning** (UX-504). Open any nonzero category or activity warning count. Inspect all warnings on the selected assignment (UX-505). There is no acknowledgement step.
4. To create a snapshot, open **Planningsrapport** (UX-601). The final report period is checked again. Shortages and warnings do not prevent generation.

## Reuse across epics

| Existing specification | What stays consistent |
| --- | --- |
| [UX-103](https://docs.google.com/document/d/1Oz6kMFlxXe8BHO_Ua0qbuTeojvfWwJEF/edit) · [UX-105](https://docs.google.com/document/d/1qFobQzV5trrv3UxM7NOvubCy5SiOvN9h/edit) · [UX-109](https://docs.google.com/document/d/1-8-G5ZfShMSNXtAPzmZkPSeMl0aDqEoy/edit) · [UX-110](https://docs.google.com/document/d/1d91etLcItsDaJZZaI7QuoVNFumANF5No/edit) | Retain assignments after anonymisation or role loss, use dummy names where applicable, preserve cumulative permissions and keep assistance separate from operational changes. |
| [UX-201](https://docs.google.com/document/d/1nrnBh8SaY4924JftG4IkDbtt6dch5Q4m/edit) | Match the original task definition identity. Hidden retired references still participate in eligibility. Existing assignments remain valid after a profile change. |
| [UX-202](https://docs.google.com/document/d/1OIePWW8Vq4adPHhWnA9Lc9be-XD3h5pv/edit) · [UX-203](https://docs.google.com/document/d/17s4TVSXKV6LqLks5a77Pv-oPEESuTPT2/edit) | Use the selected month and year, distinct Belgian-local start dates and current limit. Zero differs from an absent maximum. |
| [UX-304](https://docs.google.com/document/d/1Yr7KpYwvRYh9DdTUwgHZAKjp2lmBoPK5/edit) · [UX-306](https://docs.google.com/document/d/1ELm2zQSk6mrd8WLlFLHvZRy2pJP7EJJj/edit) · [UX-307](https://docs.google.com/document/d/1HpBUrgiUmyMS2dRR8KDo35aj-Xix8HwF/edit) · [UX-308](https://docs.google.com/document/d/1tVc4VwMSPUaLfp0LPQcCAk3ynqRP1kxw/edit) | Keep occurrence identity, disclosure controls and scheduled requirements. Recalculate both sides of a date change and exclude deleted work. |
| [UX-401](https://docs.google.com/document/d/1UL6ibV9Q5_EuEWrUxs1QVObceyW_nnPc/edit) · [UX-402](https://docs.google.com/document/d/1Sf7TFg_3a96AU-MucLjIT_ElMI3j0QX_/edit) · [UX-403](https://docs.google.com/document/d/11bbab8hFSx-_2SWFHu8aTPiR_QtdbWmz/edit) | Read saved availability on the local start date. Withdrawing availability preserves assigned work and can trigger a warning. |
| [UX-601](https://docs.google.com/document/d/1OkGd5xyw_33BiUe-5mAUUSmllgXzVvL-/edit) · [UX-603](https://docs.google.com/document/d/133BkQRd1Gh6k-9D5h3oa13frNopTRAL-/edit) · [UX-604](https://docs.google.com/document/d/1RkTTdu4qFX7tSFL9IHfYNLe_GYiT7nfY/edit) | Share the current schedule. The report is a snapshot. Restrict changes and validation details to authorised Coordinator operations. |

## Worked review

The UX-503 to UX-505 wireframes follow Jan Peeters on 15 January. Three activities have warning counts of **4, 4 and 3**. They share three violations, and two share one overlap. The full review therefore has **4 unique warnings**. Filtering to Onderhoud shows one activity, two vacancies and three warnings. From the full summary, the Coordinator can inspect both hidden assignments in the overlap and return to the filtered list.

The report example in UX-601 and UX-602 uses a separate schedule with three activities, three open places and one availability warning. The PDF shows vacancies and excludes validation results.

## Confirmed decisions

**Q501-1** — [UX-501](https://docs.google.com/document/d/1gVckr3RVaqIp4VzXzQQRciGGCt5eFa2S/edit) and [UX-502](https://docs.google.com/document/d/1-vnNyy1E13JRNcMkHjWUHMLym-S9AuDE/edit) show existing occupants separately and exclude them from assignment and replacement choices for that specific scheduled task. Prevent duplicate writes even under concurrent submission. Other eligible assignments remain selectable with applicable warnings. Existing duplicates still trigger validation and count once for staffing.

**Q502-1** — [UX-502](https://docs.google.com/document/d/1-vnNyy1E13JRNcMkHjWUHMLym-S9AuDE/edit) shows each Volunteer once per scheduled task and flags existing duplicates. Removal clears all references to that person on the task. Replacement clears those references and assigns the replacement once in a single operation. Refresh staffing, monthly counts and warnings after success.

### [UX-503](https://docs.google.com/document/d/1AiYw7SCU2DMNc8porg3EkaqVdhHYJgD-/edit) — Shared planning decisions

| Decision | Confirmed behaviour |
| --- | --- |
| Q503-1 | Start expanded. Fold to one desktop line with the full interval, filled/required and open counts. Allow mobile wrapping. Only operational Coordinators see warning counts. |
| Q503-2 | Default to the current Belgian month. Position at today or the next activity in the month when available. Use arrows, month/year and **Vandaag**. Retain the month and scroll position after edits. |
| Q503-3 | Use inclusive local start dates and combine type, vacancy and warning filters with AND. **Filters wissen** preserves the period. Restrict staffing totals to results, validate across boundaries and report on the entire final period. |
| Q503-4 | Combined users start on **Mijn planning** and manage work in **Volledige planning**. Share monthly selection. From a non-month scope restore the last month or current month. On return restore the review and filters unless another month was explicitly selected. Assistance remains read-only. |

### [UX-504](https://docs.google.com/document/d/1RhhpQnT_JAYYIpDLIhlgfMGt7DnISpXO/edit) — Confirmed validation decisions

- **Q504-1** — Count one violation per category and distinct person/date, person/month, person/activity, person/overlapping pair or person/scheduled task as defined in the layout. Use the union of affected violations across activities. A shared warning contributes once to a total.
- **Q504-2** — The summary and category details cover the entire selected scope. Filters affect only the overview, its staffing totals and its unique warning total. Restore the original filters on return. The pre-generation check uses the entire final report period.

### [UX-505](https://docs.google.com/document/d/1tlN6n96e8bG0j1lZr2wG1pYcehbq05Sz/edit) — Confirmed duplicate handling

**Q505-1** — A repeated reference alone triggers one duplicate warning for that Volunteer and scheduled task. Apply [BR-006](https://docs.google.com/document/d/1X-5y4thoqCplbdFrgTnDrF3sFKNus84l/edit) using one logical assignment for all other checks. For example, two references to Onthaal plus one to Kassa within a single activity produce one duplicate, one multiple-task and one same-day warning. UX-504 counts each once.

## Open questions

None for Epic 5 UX.

## Acceptance review

Use the 52 story acceptance checks in the five layouts and the additional decision checks in UX-501 through UX-505. Test a filled task with a warning, a wholly empty activity, a conflict outside the visible month and a replacement on a full task. Repeat with keyboard navigation and a narrow viewport. Verify that Volunteer-only and Administrator-only requests cannot access operational review or assignment changes.

## Source documents and folders

[Product vision](https://docs.google.com/document/d/1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc/edit) · [Users and roles](https://docs.google.com/document/d/1wgVq3KZna7GKRd6B4_tfWxRuOIQYW4Ct/edit) · [Domain model](https://docs.google.com/document/d/1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA/edit) · [Glossary](https://docs.google.com/document/d/1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG/edit) · [Business rules](https://docs.google.com/document/d/1X-5y4thoqCplbdFrgTnDrF3sFKNus84l/edit) · [Localization](https://docs.google.com/document/d/1zenUuCka9wZOd_7YTGQWhg32WoyxKbLY/edit) · [Design system](https://docs.google.com/document/d/1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9/edit)

[Epic 5 user stories](https://drive.google.com/drive/folders/1BgN6XfGU8ThwAofEa4aO5E_GMxsMh7Lf) · [Screen layouts](https://drive.google.com/drive/folders/1-ZAIPnYOvc9TYn71yuJmHZWIwLPpLA28) · [Wireframes](https://drive.google.com/drive/folders/1nTZr4_OAVReB4mE9Gqgfm3zzGphgiRmt) · [UX requirements](https://drive.google.com/drive/folders/1V0OIlPZxhn0f50X95UYAlcNfAPIdhnsE) · [Epic 3 UX index](https://docs.google.com/document/d/1cj0pmOMy3L5BCcJGrDSB3DdTagOTpeta/edit) · [Epic 4 UX index](https://docs.google.com/document/d/1OpufcdBuDAnreHvqmVM7ILO9bIYznNiK/edit)
