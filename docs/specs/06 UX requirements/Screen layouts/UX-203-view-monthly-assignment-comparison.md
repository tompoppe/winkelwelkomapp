# UX-203 — Maandelijkse inzet

**User role** — Volunteer or Coordinator  
**Related story** — [US-203](https://drive.google.com/open?id=1LMXq7hXN6UHOR6T_f_2MCINkURxikLTP) · BR-006, BR-008, BR-010, BR-013, BR-014 · Domain model D14

**UX references** — [Epic 1 index](https://drive.google.com/open?id=1EK3uqAU-GP5Vn0u9EJh6AmeP8bGlfyZ-) · [Design system](https://drive.google.com/open?id=1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9) · [UX-106 — Mijn profiel](https://drive.google.com/open?id=1SzGGNpFgO9rpmA3rm_WFFp9KbnEb6JrP) · [UX-107 — Gebruikers zoeken](https://drive.google.com/open?id=1MFa3dPGZOxImYSwLLw0mj2QkB8wEFXYf) · [UX-110 — Assistance](https://drive.google.com/open?id=1d91etLcItsDaJZZaI7QuoVNFumANF5No)

**Implementation baseline** — [GitHub main at cb5e765](https://github.com/tompoppe/winkelwelkomapp/commit/cb5e7651ea593acbbfbfccdea7dfeb69ef53ade1), inspected 23 December 2026. Status below means source code exists, not that every acceptance check has passed in a running application.

## Implemented profile layout

[Current design and interactions](../../../ux/profile/README.md) · [Desktop](../../../ux/profile/availability-desktop.jpg) · [Mobile](../../../ux/profile/availability-mobile.jpg)

The two tabs are **Beschikbaarheid** and **Taken**. Both offer **Naar overzicht**. The calendar arrows select the month for available dates, the editable maximum and the comparison with the saved maximum. One **Opslaan** or **Annuleren** covers all draft dates and limits across months. Assistance retains **Planning** outside the tabs. These screens supersede earlier profile wireframes.

## User goal

Consult assigned working days, the current maximum and the difference for a selected Volunteer and calendar month/year. This supports fair planning without imposing a fairness target.

## Reuse and remaining work

| Area | Existing implementation | Epic 2 delta |
| --- | --- | --- |
| Profile and directory | Own profile and other Volunteer profile display name, eligibility and current month's maximum; name search and return/filter already exist | Extend the existing profile, not a separate destination. Keep the directory entry and read-only behaviour. |
| Period selection | Monthly limit edit has a month input; profile itself displays the current local month | Reuse the month/year visual pattern from UX-202 as shared selection inside profile. |
| Assignment data | Read-only Planning and Toewijzingen already exist; Assignment links to activity start/end | Add calculated distinct working-day count and comparison; do not duplicate assignment views. |
| Comparison | No dedicated comparison found in current profile/assignment templates or view | Add read-only summary and states for remaining, met, exceeded, no limit and unavailable. |
| Permissions | Existing GitHub baseline restricts other profile links to users with directory grant and current Volunteer profiles; see US-107 latest Drive specification | Preserve US-107's broader read-only profile access (including Administrator-only and retained non-anonymised profiles); comparison is only for Volunteer/Coordinator viewers. Do not widen assistance or reveal anonymised profiles. Treat existing US-107 differences as Epic 1 regression fixes, not a new Epic 2 directory. |

Evidence: [profile and directory view](https://github.com/tompoppe/winkelwelkomapp/blob/cb5e7651ea593acbbfbfccdea7dfeb69ef53ade1/src/volunteers/views.py) · [profile template](https://github.com/tompoppe/winkelwelkomapp/blob/cb5e7651ea593acbbfbfccdea7dfeb69ef53ade1/src/templates/profile.html) · [directory template](https://github.com/tompoppe/winkelwelkomapp/blob/cb5e7651ea593acbbfbfccdea7dfeb69ef53ade1/src/templates/directory.html) · [work template](https://github.com/tompoppe/winkelwelkomapp/blob/cb5e7651ea593acbbfbfccdea7dfeb69ef53ade1/src/templates/work.html) · [assignment model](https://github.com/tompoppe/winkelwelkomapp/blob/cb5e7651ea593acbbfbfccdea7dfeb69ef53ade1/src/planning/models.py) · [volunteer tests](https://github.com/tompoppe/winkelwelkomapp/blob/cb5e7651ea593acbbfbfccdea7dfeb69ef53ade1/tests/test_volunteers.py).

## Entry and exit

- Own: Mijn gegevens → Mijn profiel. Display the comparison beside Maximum per maand in Beschikbaarheid.
- Other: Gebruikers zoeken → select a Volunteer profile (US-107). Same read-only summary for Volunteer and Coordinator viewers. Selecting another Volunteer reuses the directory; returning via Alle gebruikers preserves filter and focus.
- Assisted: if viewing the selected person's profile in an active assistance context, preserve the UX-110 banner and target. No assistance session is required merely to read the comparison.
- A Coordinator without Volunteer role has no own personal Volunteer profile, but can consult other accessible Volunteers. An Administrator-only user may view ordinary profile fields under US-107, but not the assignment comparison; no comparison link/summary and direct requests denied.
- Never reveal anonymised accounts. A retained non-anonymised Volunteer profile remains readable under US-107; role removal alone is not anonymisation. Editing remains restricted to current Volunteers and valid assistance.

## Layout and wireframes

| View | Proposed wireframe | State |
| --- | --- | --- |
| Desktop | [Desktop](https://drive.google.com/file/d/1R-Fl4SyNT3xBYgdGfu2Ko2xj_hhRjv9g/view?usp=drivesdk) | Other Volunteer: 5 assigned days, maximum 4 |
| Mobile | [Mobile](https://drive.google.com/file/d/1GEuYDkSC2rclvhzL6U2DBfMa4AJuYyKD/view?usp=drivesdk) | Same month and comparison, stacked or reflowed |

The following read-only layout applies to directory profiles. Keep their heading, name, eligibility and return/assistance actions. Replace the formerly standalone monthly maximum readout for authorised comparison viewers with a single period-specific read-only group; do not display a second duplicate maximum. Administrator-only profile view retains its ordinary maximum field with period as allowed by US-107.

| Order | Dutch UI | Component / behaviour |
| --- | --- | --- |
| 1 | Mijn profiel / Vrijwilligersprofiel | Existing heading |
| 2 | Naam; Inzetbaar voor | Existing profile fields |
| 3 | Maandelijkse inzet | New section within profile |
| 4 | Maand en jaar | Period selector shared with UX-202; default current Belgian-local month/year |
| 5 | Ingeplande werkdagen | Current count of distinct local Activity start dates |
| 6 | Maximum per maand | Existing limit semantics and labels; no limit / zero / positive / unavailable |
| 7 | Comparison status | Text and semantic styling: remaining / met / exceeded / no limit / unavailable |
| 8 | Existing actions | Own profile section links or Alle gebruikers / permitted Vrijwilliger helpen. No assignment edit controls. |

## Interactions

| Control | Action | Result |
| --- | --- | --- |
| Maand en jaar | Change | Load both count and current maximum for this month/year; keep selected Volunteer visible. Clear stale values until the selection resolves. |
| Alle gebruikers | Activate | Restore the existing directory search filter and focus; select another Volunteer there. |
| Probeer opnieuw | Activate | Reload the selected profile and period, keeping access restrictions. |
| Shared Opslaan | Save edits | Refresh the comparison against the saved maximum for the displayed month. |
| Toewijzingen | Activate on my own Volunteer profile | Open **Mijn planning** in the shared Planning screen for the selected month and year. |
| Toewijzingen | Activate during authorised assistance | Open **Planning van [naam vrijwilliger]** for the selected Volunteer and period. Retain the assistance banner and **Stoppen**. |

Follow [UX-604](https://docs.google.com/document/d/1RkTTdu4qFX7tSFL9IHfYNLe_GYiT7nfY/edit) Q604-1. Use the current Belgian month if no month is selected. Both shortcuts open the same read-only personal tab. Viewing another person’s monthly comparison alone does not grant access to their personal tab. Existing directory and assistance permissions apply.

## Screen states

| Current values | Display |
| --- | --- |
| Assigned 3; maximum 4 | Ingeplande werkdagen: 3 · Maximum per maand: 4 · “Nog 1 werkdag tot de maandlimiet.” |
| Assigned 4; maximum 4 | 4 · 4 · “Maandlimiet bereikt.” (neutral; not a violation) |
| Assigned 5; maximum 4 | 5 · 4 · “Maandlimiet overschreden met 1 werkdag.” (non-blocking amber; text, not colour alone) |
| Assigned 0; maximum 0 | 0 · 0 · “Maandlimiet bereikt.” |
| Assigned 1; maximum 0 | 1 · 0 · “Maandlimiet overschreden met 1 werkdag.” |
| Assigned 0; maximum 4 | 0 · 4 · “Nog 4 werkdagen tot de maandlimiet.” |
| No limit | Count shown · “Geen maandlimiet” · no numerical difference or exceeded status |
| Count or limit unavailable | Show available field independently, mark failed field “Niet beschikbaar”, suppress difference/status requiring missing data; offer retry. Never confuse unavailable with zero or missing MaxPerMonth. |
| Profile inaccessible | Clear all old details, show safe unavailable/denied feedback and return to existing authorised directory. |

The remaining value is maximum minus assigned when non-negative; exceeded value is assigned minus maximum when positive. “Tot de maandlimiet” means remaining capacity under the maximum, not registered calendar availability. Use Belgian-local Activity start dates, not dates of all tasks or end dates: for assignments on the same calendar date count one day; a cross-month activity counts only in its start month. Refresh from current operational data after changes, not downloaded report snapshots.

## Accessibility and reuse

Reuse the current application shell, official logo, sidebar/mobile Menu, form controls, messages, loading indicators and permission checks. Apply the existing design system (navy, warm cream, peach; Nunito Sans). Use semantic headings, persistent labels, a visible focus treatment, keyboard navigation, 44 px preferred touch targets, and reflow at 320 CSS px. Do not rely on colour alone. Announce loading, success and errors using existing status/alert patterns; prevent duplicate submission. Confirm before discarding unsaved edits; no data from a previous Volunteer or period may be applied to a newly selected one. If the role is lost, clear unauthorised content and return safely under US-111; if the assisted Volunteer ceases to be eligible for assistance, end assistance and prohibit further writes. Keep email private.

## Acceptance checks from US-203

| AC | UX check | Scope |
| --- | --- | --- |
| 01 | 3 assigned / max 4 → 1 remaining. | New comparison |
| 02 | 4 / 4 → limit met, no warning. | New comparison |
| 03 | 5 / 4 → amber text warning exceeded by 1; read-only. | New comparison |
| 04 | Missing max → Geen maandlimiet, count remains visible. | Reuse label; new comparison |
| 05 | 1 / 0 exceeded; 0 / 0 met. | Reuse zero semantics; new comparison |
| 06 | Multiple start dates on 31 Jan count once in January; cross-month end does not count in February. | New calculation / integration |
| 07 | Reopen/refresh after assignment, activity or maximum changes; show current results. | New calculation / Epic 5 integration |
| 08 | Confirmed no assignments → zero. | New comparison |
| 09 | Isolate selection; no email. Administrator-only viewer gets ordinary profile (US-107), not comparison; anonymised profiles denied. | Reuse permission shell; **extend comparison guard** |
| 10 | Partial failure → Niet beschikbaar and retry; no fabricated count or difference. | Reuse pattern; new comparison |

## Dependency and out of scope

Epic 2 can display the comparison using existing data structures and test fixtures. Full integration with assignment creation, removal, activity deletion and validation belongs to Epics 3 and 5. No attendance record, fairness score, new stored comparison record, publication change or assignment editor.
