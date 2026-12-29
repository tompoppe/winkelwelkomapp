# UX-502 — Vrijwilliger verwijderen of vervangen

**User role** — Coordinator  
**Related story** — [US-502](https://docs.google.com/document/d/1T4om_vN438FuC55mRaGgct5lCmqoMG19/edit) · [BR-004–BR-008, BR-010–BR-012](https://docs.google.com/document/d/1X-5y4thoqCplbdFrgTnDrF3sFKNus84l/edit)  
**Existing UX** — [UX-109](https://docs.google.com/document/d/1-8-G5ZfShMSNXtAPzmZkPSeMl0aDqEoy/edit) · [UX-203](https://docs.google.com/document/d/17s4TVSXKV6LqLks5a77Pv-oPEESuTPT2/edit) · [UX-306](https://docs.google.com/document/d/1ELm2zQSk6mrd8WLlFLHvZRy2pJP7EJJj/edit) · [UX-307](https://docs.google.com/document/d/1HpBUrgiUmyMS2dRR8KDo35aj-Xix8HwF/edit) · [UX-308](https://docs.google.com/document/d/1tVc4VwMSPUaLfp0LPQcCAk3ynqRP1kxw/edit)  
**Related stories** — [US-501](https://docs.google.com/document/d/1ffu-b-3BE_J4-tNq-YgK86p9lIdSUDj1/edit) · [US-503](https://docs.google.com/document/d/1AXeh1JTftvHCe38DcVPiEdDil1c03VZ_/edit) · [US-504](https://docs.google.com/document/d/1yVyYR9N0-lHncJlMru0cc8pwXfKjzaxc/edit) · [US-505](https://docs.google.com/document/d/1yGzkd8q97IA_0K5qieoqwk2_tykdTRb9/edit) · [US-602](https://docs.google.com/document/d/1HAYyDlaQUQz16Li9Aom7Ay59_p8_KadJ/edit)  
**Shared conventions** — [Design system](https://docs.google.com/document/d/1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9/edit) · [Localization](https://docs.google.com/document/d/1zenUuCka9wZOd_7YTGQWhg32WoyxKbLY/edit) · [Permissions](https://docs.google.com/document/d/1wgVq3KZna7GKRd6B4_tfWxRuOIQYW4Ct/edit)

## User goal

Change one assignment while keeping the task, other assignments and the scheduled staffing requirement intact.

## Layout and wireframes

| Illustrated state | Desktop | Mobile |
| --- | --- | --- |
| Review a replacement | [Desktop](https://drive.google.com/file/d/1yfQeCeue5ChGbYY6VrqIH5QqLwtA6jwd/view) | [Mobile](https://drive.google.com/file/d/1PII6aLQtHxfQRV7KySdMsr7ixy4tO1xs/view) |
| Confirm removal | [Desktop](https://drive.google.com/file/d/1ylC0bQt37UFZxpfdosILhDBwew0TH_ni/view) | [Mobile](https://drive.google.com/file/d/1K7maHZYC-JjzqNX5aeN9ES8nfRxFlLI0/view) |

The wireframes illustrate a proposed layout. Sample data, placement and new wording are proposals. Story-defined controls, messages and behaviours apply. Q502-1 is confirmed.

## Entry and exit

Open the actions beside an assigned name on an expanded task (UX-503) or in its warning detail (UX-505). Show **Verwijderen** and **Vervangen** separately. Always name the person, task, activity and local interval. UX-306 changes a requirement. UX-308 deletes an activity. Neither operation belongs here.

| Action | Review before confirmation | Confirmed result |
| --- | --- | --- |
| Verwijderen | Ask “Jan Peeters verwijderen van Onthaal?” Show the resulting open count and make **Annuleren** available. | Remove all references to this person on this scheduled task. The number of open positions increases by one. |
| Vervangen | Use the [UX-501 picker](https://docs.google.com/document/d/1gVckr3RVaqIp4VzXzQQRciGGCt5eFa2S/edit) and its projected warnings. Keep the outgoing person and all other current occupants visible under **Toegewezen aan**. Exclude all of them from the replacement choices. Show the outgoing and incoming names before **Vervanging bevestigen**. | In one atomic operation, remove all references to the outgoing person on this scheduled task and assign the eligible replacement exactly once. The number of open positions stays unchanged. |
| Annuleren | Available while selecting or confirming either operation. | Return to the original assignment without saving. |

## Q502-1 — Handling existing duplicate assignments

Treat all references to the same Volunteer on the same scheduled task as one assignment. Match the person and the scheduled task by identity. Leave all other people, tasks and occurrences unchanged, including another occurrence with the same task name.

- Show the person once in the task’s assigned list with one pair of actions. If the person appears more than once in the underlying data, show the duplicate warning beside their name. Count them once for staffing.
- Use the existing confirmation whether the Coordinator starts in [UX-503](https://docs.google.com/document/d/1AiYw7SCU2DMNc8porg3EkaqVdhHYJgD-/edit) or [UX-505](https://docs.google.com/document/d/1tlN6n96e8bG0j1lZr2wG1pYcehbq05Sz/edit). Explain the effect on all references before confirmation. No separate cleanup or acknowledgement is required.
- On cancellation or failure, apply no part of the change. Keep the warning while the duplicate persists.
- After success, revalidate the task and affected Volunteers. Clear the resolved duplicate warning, recalculate staffing and distinct monthly working days, and keep any remaining warnings visible.

### Confirmation examples

**Verwijderen**

> Jan Peeters staat meerdere keren ingepland voor Onthaal. Je verwijdert al zijn toewijzingen voor deze taak. Er komt één plaats vrij.
>
> Wil je Jan Peeters verwijderen van Onthaal?

**Vervangen**

> Jan Peeters staat meerdere keren ingepland voor Onthaal. Je verwijdert al zijn toewijzingen voor deze taak en plant Luc Willems één keer in. De bezetting blijft gelijk.
>
> Wil je Jan Peeters vervangen door Luc Willems?

## Interactions and screen states

- **No replacement available** — Apply both UX-501 empty states. If nobody is eligible, show “Er zijn geen vrijwilligers die voor deze taak in aanmerking komen.” If there are eligible people and all are already on this task, show “Alle vrijwilligers die voor deze taak in aanmerking komen, zijn al toegewezen.” Keep the original assignment and prevent confirmation in both cases.

- **Existing eligibility changed** — Leave an unchanged assignment valid. Moving to a different task or assigning after removal requires a new match.
- **Confirming** — Check current access and assignment context. For replacement recheck the selected person’s eligibility and resulting coverage. Keep non-blocking warnings reviewable without an extra acknowledgement.
- **Concurrent change** — As part of the atomic swap, recheck that the incoming Volunteer is not already on this scheduled task. If another request assigned them first, do not remove the outgoing person or create a duplicate. Refresh the assignments and choices, explain “Deze vrijwilliger is al aan deze taak toegewezen.” and show the applicable empty state if necessary.
- **Rejected or failed replacement** — Explain the cause. For lost eligibility use UX-501. For a known transaction failure show “Vervangen is niet gelukt. De oorspronkelijke toewijzing is behouden.” Save no partial change. If the response is uncertain, reload before claiming a result.
- **Saved** — Return to the originating review. Show the revised staffing, remaining warnings and monthly comparison for each affected person, including the outgoing person. Use UX-203 and UX-504. Removing the last assignment starting that day reduces the count by one. Earlier downloads stay unchanged.
- **Result no longer listed** — Keep the success message visible if the warning disappears or the filter excludes the task. Return focus to the nearest remaining activity or the result heading.

## Responsive layout and accessibility

On desktop place the name and assignment context above the decision. On mobile keep both names in the confirmation and stack actions. Give each repeated action an accessible name including the person and task. In a dialog, contain focus, support keyboard cancellation and restore focus on exit. Use the destructive style for confirmed removal only.

## Shared safeguards

Follow UX-109 for the signed-in header, role-based navigation and mobile **Menu**. Recheck permissions on every request. Clear restricted data on access loss. Use Dutch (Belgium), local dates in dd/MM/yyyy and times in HH:mm (Europe/Brussels). Support keyboard operation, visible focus, labelled controls, status announcements and reflow at 320 CSS px and 200% zoom. Aim for 44 px controls. Prevent repeated submissions while busy.

## Acceptance checks from US-502

- [ ] **AC-01 — Leave a position open** — Remove one of two people. Verify one vacancy and unchanged unrelated work.
- [ ] **AC-02 — Change the Volunteer** — Replace the sole occupant. Verify no temporary vacancy, revised counts for both people and updated warnings.
- [ ] **AC-03 — Check eligibility again** — Retain a now-ineligible assignment. Reject re-adding or moving without eligibility.
- [ ] **AC-04 — Recount working days** — Remove the first and then last assignment on one date. Only the last changes the monthly count.
- [ ] **AC-05 — Adjust previously reported work** — Compare current staffing after removal with a previously downloaded copy.
- [ ] **AC-06 — Protect changes** — Deny removal and replacement without Coordinator permission, including direct submissions.
- [ ] **AC-07 — Confirm removal** — Cancel at the removal prompt and verify the original assignment.
- [ ] **AC-08 — Select a replacement and review warnings** — Exclude the outgoing person and all other occupants. Verify both UX-501 empty states. Keep an eligible person assigned to another task selectable with warnings. Keep the original until confirmation.
- [ ] **AC-09 — Cancel a replacement** — Cancel after choosing a replacement and verify both people’s counts.
- [ ] **AC-10 — Recheck eligibility at confirmation** — Remove eligibility between selection and confirmation. Reject the swap and explain why.
- [ ] **AC-11 — Preserve the original assignment on failure** — Simulate a failed swap. Also test a concurrent assignment of the replacement to another position on this task. Verify the outgoing person remains assigned, the incoming person appears at most once and coverage, counts and warnings reflect only successful changes.

## Verification of Q502-1

For Onthaal with two required positions, start each check with two references to Jan Peeters and one to Marie Janssens.

- [ ] Show Jan and Marie once each, two filled positions, zero open positions and a duplicate warning for Jan.
- [ ] Remove Jan. Verify only Marie remains, one position opens and Jan’s duplicate warning clears.
- [ ] Replace Jan with Luc Willems. Verify one assignment each for Luc and Marie, no vacancy and no remaining reference to Jan on this task.
- [ ] Cancel either action or simulate a failed replacement. Verify the original references, counts and warning remain intact.
- [ ] Repeat with Jan assigned to another task starting on the same day. Keep that assignment and count the day once. Verify other applicable warnings remain visible.

## Open questions

None.
