# UX-202 — Maximum per maand

**User role** — Volunteer; Coordinator acting on behalf of a current Volunteer  
**Related story** — [US-202](https://drive.google.com/open?id=1ObXkmkRKhMI8xjl1lswy3YnY99gMW8TN) · BR-008, BR-009, BR-010, BR-013

**UX references** — [Epic 1 index](https://drive.google.com/open?id=1EK3uqAU-GP5Vn0u9EJh6AmeP8bGlfyZ-) · [Design system](https://drive.google.com/open?id=1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9) · [UX-106 — Mijn profiel](https://drive.google.com/open?id=1SzGGNpFgO9rpmA3rm_WFFp9KbnEb6JrP) · [UX-107 — Gebruikers zoeken](https://drive.google.com/open?id=1MFa3dPGZOxImYSwLLw0mj2QkB8wEFXYf) · [UX-110 — Assistance](https://drive.google.com/open?id=1d91etLcItsDaJZZaI7QuoVNFumANF5No)

**Implementation baseline** — [GitHub main at cb5e765](https://github.com/tompoppe/winkelwelkomapp/commit/cb5e7651ea593acbbfbfccdea7dfeb69ef53ade1), inspected 23 December 2026. Status below means source code exists, not that every acceptance check has passed in a running application.

## Implemented profile layout

[Current design and interactions](../../../ux/profile/README.md) · [Desktop](../../../ux/profile/availability-desktop.jpg) · [Mobile](../../../ux/profile/availability-mobile.jpg)

The two tabs are **Beschikbaarheid** and **Taken**. Both offer **Naar overzicht**. The calendar arrows select the month for available dates, the editable maximum and the comparison with the saved maximum. One **Opslaan** or **Annuleren** covers all draft dates and limits across months. Assistance retains **Planning** outside the tabs. These screens supersede earlier profile wireframes.

## User goal

Set, modify or remove the maximum number of working days I am willing to undertake in a selected calendar month/year. A Coordinator may do the same for any current Volunteer.

## Reuse and remaining work

| Area | Existing implementation | Epic 2 delta |
| --- | --- | --- |
| Entry | Separate limit editor | Open Beschikbaarheid under Mijn gegevens or Vrijwilliger helpen. |
| Period | Dedicated month field | Use the calendar arrows. Retain all pending edits on month changes. |
| Comparison | Separate profile readout | Show saved maximum, scheduled days and difference beside the editable maximum. |

## Interactions

| Control | Behaviour |
| --- | --- |
| Maximum per maand | Load the saved number or leave the field empty for Geen maandlimiet. Accept whole non-negative numbers. |
| Maandlimiet verwijderen | Available for a saved limit, including zero. Confirm the selected month and, during assistance, the target. Stage removal until Opslaan. Verwijdering ongedaan maken restores the saved number. |
| Opslaan | Save all edited limits and availability dates together. Remain on the selected month and refresh the comparison. |
| Annuleren | Restore saved dates and limits across all months. |

## Screen states

| State | Required presentation |
| --- | --- |
| Positive maximum | Number input populated; read-only profile uses “1 werkdag” or “[n] werkdagen”. |
| Explicit zero | Input 0; profile shows “0 werkdagen”. Remove action available. |
| No entry | “Geen maandlimiet”; empty numeric input; save requires a number. Remove action hidden/disabled. |
| Invalid month/year or number | Field error: “Kies een geldige maand en jaar.” or “Vul een geheel getal van 0 of meer in.” Keep saved value intact. |
| Save of a number | The shared confirmation identifies the Volunteer, month and number of working days. |
| Successful removal | The shared confirmation identifies the Volunteer, month and removal. Show no-limit state; preserve other saved periods. |
| Data unavailable / failed write | “Maandlimiet niet beschikbaar” or actionable save error and “Probeer opnieuw”; do not turn missing data into a no-limit state. |
| Maximum reduced below assigned days | Saving is permitted. Preserve assignments; the comparison in UX-203 and planning validation show the exceeded limit once assignment data is available. |
| Permission/target withdrawn | Refuse save/remove, clear inaccessible content, return safely. |

## Accessibility and reuse

Reuse the current application shell, official logo, sidebar/mobile Menu, form controls, messages, loading indicators and permission checks. Apply the existing design system (navy, warm cream, peach; Nunito Sans). Use semantic headings, persistent labels, a visible focus treatment, keyboard navigation, 44 px preferred touch targets, and reflow at 320 CSS px. Do not rely on colour alone. Announce loading, success and errors using existing status/alert patterns; prevent duplicate submission. Confirm before discarding unsaved edits; no data from a previous Volunteer or period may be applied to a newly selected one. If the role is lost, clear unauthorised content and return safely under US-111; if the assisted Volunteer ceases to be eligible for assistance, end assistance and prohibit further writes. Keep email private.

## Acceptance checks from US-202

| AC | UX check | Scope |
| --- | --- | --- |
| 01 | Choose January 2027, enter 4, save, confirm correct period and value. | Reuse; **extend period persistence** |
| 02 | Open January and February in turn and see saved 4 and 2; change January only to 3. | **Extend period-specific loading** |
| 03 | Enter 0; show zero, not no limit. | Reuse |
| 04 | Use explicit removal on positive/zero entry; see “Geen maandlimiet”. | **Extend removal interaction** (underlying delete exists) |
| 05 | Coordinator sees target while saving/removing; confirmation names Volunteer and period. | Reuse; extend removal confirmation |
| 06 | Reject negative, fractional, non-numeric or invalid period. No accidental delete via blank. | Reuse validation; **extend blank handling** |
| 07 | Reduce to 2 with 3 assigned working days; accept edit, keep assignments; warning in comparison/planning. | Dependency on UX-203 / Epic 5 |
| 08 | Unauthorised or invalid assistance requests cannot write; safe error. | Reuse and verify |
| 09 | Reopen selected month and profile; show only latest value. | Reuse; verify period consistency |

Changing a maximum leaves assignments intact.
