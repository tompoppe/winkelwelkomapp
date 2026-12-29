# UX-501 — Vrijwilliger toewijzen

**User role** — Coordinator  
**Related story** — [US-501](https://docs.google.com/document/d/1ffu-b-3BE_J4-tNq-YgK86p9lIdSUDj1/edit) · [BR-004–BR-008, BR-010, BR-012](https://docs.google.com/document/d/1X-5y4thoqCplbdFrgTnDrF3sFKNus84l/edit)  
**Existing UX** — [UX-109](https://docs.google.com/document/d/1-8-G5ZfShMSNXtAPzmZkPSeMl0aDqEoy/edit) · [UX-103](https://docs.google.com/document/d/1Oz6kMFlxXe8BHO_Ua0qbuTeojvfWwJEF/edit) · [UX-105](https://docs.google.com/document/d/1qFobQzV5trrv3UxM7NOvubCy5SiOvN9h/edit) · [UX-201](https://docs.google.com/document/d/1nrnBh8SaY4924JftG4IkDbtt6dch5Q4m/edit) · [UX-203](https://docs.google.com/document/d/17s4TVSXKV6LqLks5a77Pv-oPEESuTPT2/edit) · [UX-307](https://docs.google.com/document/d/1HpBUrgiUmyMS2dRR8KDo35aj-Xix8HwF/edit) · [UX-401](https://docs.google.com/document/d/1UL6ibV9Q5_EuEWrUxs1QVObceyW_nnPc/edit)  
**Related stories** — [US-502](https://docs.google.com/document/d/1T4om_vN438FuC55mRaGgct5lCmqoMG19/edit) · [US-503](https://docs.google.com/document/d/1AXeh1JTftvHCe38DcVPiEdDil1c03VZ_/edit) · [US-504](https://docs.google.com/document/d/1yVyYR9N0-lHncJlMru0cc8pwXfKjzaxc/edit) · [US-505](https://docs.google.com/document/d/1yGzkd8q97IA_0K5qieoqwk2_tykdTRb9/edit)  
**Shared conventions** — [Design system](https://docs.google.com/document/d/1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9/edit) · [Localization](https://docs.google.com/document/d/1zenUuCka9wZOd_7YTGQWhg32WoyxKbLY/edit) · [Permissions](https://docs.google.com/document/d/1wgVq3KZna7GKRd6B4_tfWxRuOIQYW4Ct/edit)

## User goal

Fill a specific vacancy by comparing eligible people and the effect of assigning each of them.

## Layout and wireframes

| Illustrated state | Desktop | Mobile |
| --- | --- | --- |
| Compare candidates before choosing | [Desktop](https://drive.google.com/file/d/1Sz-Ak4qI1LFfS_PKrWi6i5rgf3_n4xd4/view) | [Mobile](https://drive.google.com/file/d/1SRYowIrPG51qkZ-f4gfpGTrExGzfF-mQ/view) |

The wireframes illustrate a proposed layout. Sample data, placement and new wording are proposals. Story-defined controls, messages and behaviours apply. The selection rule in Q501-1 is confirmed.

## Entry and exit

From **Planning**, expand the scheduled activity in UX-503 and choose **Vrijwilliger toewijzen** for one task. Carry the occurrence and task identities through the interaction. Show the copied activity and task names, full local interval, assigned names, filled and required positions and open count. Two occurrences can have the same name.

Return to the originating task on cancellation or success. Preserve overview context where possible. If the task leaves a filtered result, announce the new coverage and retain the filter.

## Q501-1 — Confirmed selection rule

For **Toewijzen** and **Vervangen**, keep everyone already assigned to this scheduled task visible under **Toegewezen aan**. Exclude them from the candidate list, including the person being replaced. Compare the Volunteer and the scheduled task by identity. This exclusion applies only to that task in that occurrence.

For example, Jan Peeters already fills one of two Onthaal positions on 08/01/2027. He appears under **Toegewezen aan** and cannot fill the second position. If eligible, he can still be selected for Kassa in the same activity or Onthaal in another occurrence. Show all applicable warnings before selection.

Existing duplicate references still trigger the BR-006 warning in UX-505. Count the person once for coverage under BR-004.

## Candidate list

Reuse this list for **Vervangen** in UX-502. It is a single manual choice. Do not rank, recommend, preselect or automatically assign a person.

| Before choosing | Source and presentation |
| --- | --- |
| Naam | Show the display name. Keep email private. Use current eligibility for the task’s original definition identity. An empty set qualifies for nothing. |
| Beschikbaarheid | Show **Beschikbaar** or **Niet beschikbaar** for the Belgian-local start date. An empty calendar means unavailable. Keep unavailable candidates selectable. |
| Ingeplande werkdagen | Use UX-203 for the start month and year. Show the current count of distinct start dates across all activities and the maximum, including 0, or **Geen maandlimiet**. |
| Waarschuwingen | Show every warning the proposed choice would cause, with UX-505 explanations. Distinguish current counts from the projected result. An additional task on an already counted date adds no day. |

UX-201 hides retired definitions from the editable profile but preserves their references. Match retained identities even after a rename or removal. Never infer eligibility from a copied label. UX-103 and UX-105 preserve existing assignments after anonymisation or role removal. Keep anonymised former users out of person selectors. A Coordinator assigning themselves needs their own Volunteer role and eligibility.

## Interactions and screen states

- **Loading** — Keep the task context visible. Wait until the list loads successfully before showing either empty state.
- **No eligible Volunteers** — If nobody meets the eligibility criteria, show “Er zijn geen vrijwilligers die voor deze taak in aanmerking komen.”
- **All eligible Volunteers already assigned** — If at least one person is eligible and all eligible people already occupy this task, show “Alle vrijwilligers die voor deze taak in aanmerking komen, zijn al toegewezen.”
- **No candidates** — In either empty state, keep existing assignments visible and prevent confirmation.
- **Choice** — Keep all warnings visible before selection and during review. An assignment on another task or occurrence on the same day, an overlap or an excess over the maximum leaves an otherwise eligible candidate selectable. **Annuleren** makes no change.
- **Toewijzen** — Recheck permission, current eligibility and distinct staffing at submission. Reject a lost match with “Deze vrijwilliger komt niet meer in aanmerking voor deze taak.” Reject an extra distinct person on a full task with “Deze taak is al volledig bezet.” Keep the previous assignments. Offer to reload current choices.
- **Repeated or concurrent submission** — Recheck the selected person’s membership of the scheduled task on the server as part of the same atomic operation as the change. If already assigned, add no reference. Refresh the occupants, open positions and choices. For a stale selection, explain “Deze vrijwilliger is al aan deze taak toegewezen.” Two concurrent submissions for the same person and task can create only one assignment.
- **Saved** — Announce the person and task. Refresh names, coverage, affected monthly counts and warnings using UX-504. A warned assignment still counts. Show only confirmed results.
- **Failure** — Distinguish an unavailable list from no candidates. If the save response is lost, check current assignments before retrying.

## Responsive layout and accessibility

Keep each candidate’s name, current figures and projected warnings together in one labelled choice. On mobile stack the same information before the action. Associate the entire explanation with the choice for keyboard and screen reader users. Keep warnings in text, including when no option is selected.

## Shared safeguards

Follow UX-109 for the signed-in header, role-based navigation and mobile **Menu**. Recheck permissions on every request. Clear restricted data on access loss. Use Dutch (Belgium), local dates in dd/MM/yyyy and times in HH:mm (Europe/Brussels). Support keyboard operation, visible focus, labelled controls, status announcements and reflow at 320 CSS px and 200% zoom. Aim for 44 px controls. Prevent repeated submissions while busy.

## Acceptance checks from US-501

- [ ] **AC-01 — Manual choice** — Choose one of two eligible people and verify only that person fills the vacancy.
- [ ] **AC-02 — Eligibility is mandatory** — Attempt a direct assignment with no matching eligibility. Check the explanation and unchanged task.
- [ ] **AC-03 — Match the original definition** — Test a renamed definition, a removed definition with a retained match and a same-name different identity.
- [ ] **AC-04 — Prevent overstaffing** — Try a third distinct person on a two-person task. Keep both occupants.
- [ ] **AC-05 — Warnings allow a decision** — Keep an unavailable person over their maximum after reviewing both warnings. Check coverage.
- [ ] **AC-06 — Apply role permissions** — Test Coordinator-only access, self-assignment and denied Volunteer-only and Administrator-only requests.
- [ ] **AC-07 — Show only eligible Volunteers** — Verify eligibility by retained identity. Exclude an available ineligible person and everyone already on this task.
- [ ] **AC-08 — Show candidate details and warnings before selection** — Before choosing, inspect dates, counts and all projected warnings. Select an eligible person assigned to another task on the same day despite the warnings.
- [ ] **AC-09 — No eligible Volunteers** — Check the exact empty message and absence of an assignment.

## Verification of Q501-1

- [ ] With one of two places filled, show the occupant only under existing assignments. Verify the same exclusion in **Vervangen**.
- [ ] Check the two Dutch empty messages separately. Neither state allows confirmation.
- [ ] Submit the same choice twice, then from two concurrent sessions. Verify a single assignment, one filled position and the correct remaining vacancy.
- [ ] Load a task with existing duplicate references. Verify one counted person and a visible duplicate warning.

## Open questions

None.
