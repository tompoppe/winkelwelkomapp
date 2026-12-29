# Mijn profiel

**Mijn gegevens** opens `/profile/` with **Beschikbaarheid** active. **Taken** opens the existing task checklist. Both tabs include **Naar overzicht** and a separate **Toewijzingen** link. **Vrijwilliger helpen** uses the same two tabs with an assistance banner and a separate link to the selected Volunteer’s **Planning**.

## Implemented screens

These screenshots use test accounts. The signed-in account is Anna. The assisted example shows Jos.

| Screen | Desktop | Mobile |
| --- | --- | --- |
| Beschikbaarheid with four dates and a draft maximum of seven | [Desktop](availability-desktop.jpg) | [Mobile](availability-mobile.jpg) |
| Taken with two saved choices | [Desktop](tasks-desktop.jpg) | [Mobile](tasks-mobile.jpg) |
| Vrijwilliger helpen | [Desktop](assisted-desktop.jpg) | [Mobile](assisted-mobile.jpg) |

## Beschikbaarheid

The calendar and the monthly limit sit alongside each other on wide screens. On narrow screens the limit follows the calendar. The calendar arrows select one month for both. The initial month is the current Belgian month unless the link supplies a month.

- Select or deselect available dates. Dates before today in Europe/Brussels remain visible and read-only.
- Enter a whole number of working days in **Maximum per maand**. Zero means no working days. **Geen maandlimiet** means there is no recorded maximum. Clearing a saved number cannot delete it. Confirm **Maandlimiet verwijderen** to stage its removal. Undo the removal before saving if needed.
- **Ingeplande werkdagen** counts distinct Belgian start dates. The comparison uses **Opgeslagen maximum** until a save succeeds. A warning about the maximum never changes assignments.
- Changing months retains unsaved dates and limits. While the next month loads, the previous month's figures disappear. A failed read offers **Probeer opnieuw**.
- **Opslaan** saves every changed date and monthly limit for this Volunteer in one transaction. Validation errors, stale edits and failed writes leave the whole batch unapplied. Review the confirmation on the displayed month. **Annuleren** discards all pending edits across months.
- In assistance mode **Opslaan voor [naam]** identifies the target. Switching Volunteers prompts before discarding a draft. **Stoppen** exits assistance without saving.

## Taken

The checklist opens with current eligible tasks checked. Select or clear tasks and choose **Opslaan**. Retired and removed task definitions stay hidden. Saving preserves their existing references. Switching tabs carries the selected month and protects unsaved edits.

## Vrijwilligers · read-only profiles (UX-107)

Select a current Volunteer in **Gebruikers zoeken**. The heading identifies the selected person. The two tabs use the same layout as **Mijn gegevens**. The directory accepts no profile edits.

| Screen | Desktop | Mobile |
| --- | --- | --- |
| Beschikbaarheid | [Desktop](directory-availability-desktop.jpg) | [Mobile](directory-availability-mobile.jpg) |
| Taken | [Desktop](directory-tasks-desktop.jpg) | [Mobile](directory-tasks-mobile.jpg) |

- All viewers with access to the profile, including Administrator-only viewers, can browse months and see selected dates and the saved maximum. Volunteers and Coordinators also see the scheduled working-day comparison.
- **Taken** shows the current task checklist with eligible tasks checked. Dates, limits and checkboxes are read-only.
- **Vrijwilliger helpen** is available only to Coordinators. It opens the selected tab and month in the separate assistance context.
- **Alle gebruikers** returns to the filtered results with focus on the profile link. **Naar overzicht** returns to the overview.
- Removing a role hides its profile link and blocks direct access. Stored records are retained.

See [Q-016 through Q-020](../../questions.md) for the owner's decisions.
