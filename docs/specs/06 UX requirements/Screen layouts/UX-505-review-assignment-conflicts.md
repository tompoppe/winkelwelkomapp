# UX-505 — Waarschuwingen bij toewijzing

**User role** — Coordinator  
**Related story** — [US-505](https://docs.google.com/document/d/1yGzkd8q97IA_0K5qieoqwk2_tykdTRb9/edit) · [BR-004–BR-008, BR-010–BR-012](https://docs.google.com/document/d/1X-5y4thoqCplbdFrgTnDrF3sFKNus84l/edit)  
**Existing UX** — [UX-109](https://docs.google.com/document/d/1-8-G5ZfShMSNXtAPzmZkPSeMl0aDqEoy/edit) · [UX-203](https://docs.google.com/document/d/17s4TVSXKV6LqLks5a77Pv-oPEESuTPT2/edit) · [UX-307](https://docs.google.com/document/d/1HpBUrgiUmyMS2dRR8KDo35aj-Xix8HwF/edit)  
**Related stories** — [US-501](https://docs.google.com/document/d/1ffu-b-3BE_J4-tNq-YgK86p9lIdSUDj1/edit) · [US-502](https://docs.google.com/document/d/1T4om_vN438FuC55mRaGgct5lCmqoMG19/edit) · [US-503](https://docs.google.com/document/d/1AXeh1JTftvHCe38DcVPiEdDil1c03VZ_/edit) · [US-504](https://docs.google.com/document/d/1yVyYR9N0-lHncJlMru0cc8pwXfKjzaxc/edit) · [US-601](https://docs.google.com/document/d/1OKhLUpqDuZh8YizxTOG_tATS7oGEheFC/edit) · [US-603](https://docs.google.com/document/d/1md_0BmzdhIJzg6W5E5M7FzUBjoeLwY4u/edit)  
**Shared conventions** — [Design system](https://docs.google.com/document/d/1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9/edit) · [Localization](https://docs.google.com/document/d/1zenUuCka9wZOd_7YTGQWhg32WoyxKbLY/edit) · [Permissions](https://docs.google.com/document/d/1wgVq3KZna7GKRd6B4_tfWxRuOIQYW4Ct/edit)

## User goal

Understand every warning on one assignment and decide whether to retain, replace or remove it.

## Layout and wireframes

| Illustrated state | Desktop | Mobile |
| --- | --- | --- |
| Filtered-out assignment · four warnings | [Desktop](https://drive.google.com/file/d/1vzNQkxS3wm0DRL3-fjTzsE5hExl6zyL_/view) | [Mobile](https://drive.google.com/file/d/1wCwqisw5yncx1kftZjQVjTnWw1LO1jHH/view) |

The wireframes illustrate a proposed layout. Sample data, placement and new wording are proposals. Story-defined controls, messages and behaviours apply. Q505-1 is confirmed.

## Entry and exit

Open a warning count on an activity in UX-503 or a category in UX-504. Identify the affected assignment by person, activity, task and full local interval. Show all the assignment’s warnings, even if the Coordinator entered through just one category. In UX-501 and UX-502 reuse the explanations for the **projected** outcome before the choice is confirmed.

## Reviewing shared warnings

Use [UX-504](https://docs.google.com/document/d/1RhhpQnT_JAYYIpDLIhlgfMGt7DnISpXO/edit) Q504-1 and Q504-2 for warning counts and scope. The number beside a category counts distinct violations. A single violation may lead to several assignments.

| Entry | What opens |
| --- | --- |
| Activity warning count | The distinct warnings affecting that occurrence. For a shared warning, include the related assignments even when hidden. |
| Category in Controleresultaten | All violations in that category across the entire selected scope. Show each once with the complete set of affected assignments, independent of filters. |
| Affected assignment | Its person, task, activity, full interval and every applicable explanation. Keep other involved assignments identifiable and accessible. |

For a shared monthly warning, show the person, month, assigned days, maximum and affected assignments. For an overlap, show both activities and their intervals. Distinguish assignments hidden by the current filters from related work outside the review scope. Opening either leaves the original filters intact.

In the 15 January example, **Onderhoud** is the active filter. The full summary still contains one overlap between Winkelopening and Goederentransport. Both are hidden from the list. Selecting Winkelopening shows four warnings for Jan. **Terug** restores the category and its affected assignments. Returning to **Planning** restores the original scope, filters and scroll position. After changes, recalculate the visible and full totals independently.

## Warning detail

Keep the open position count separate. For a scheduling conflict, name each other activity and task with its date and time. Include off-screen assignments when relevant. The examples below are independent. The wireframe uses the 15 January case from UX-504.

| Situation | Example Dutch explanation |
| --- | --- |
| Two tasks in one occurrence | Deze vrijwilliger is ook ingepland voor Kassa tijdens dezelfde winkelopening op 15/01/2027 van 13:00 tot 16:00. |
| Multiple assignments starting that day | Ook ingepland voor Chauffeur bij Goederentransport op 15/01/2027 van 08:00 tot 10:00. |
| Overlap across midnight | Onderhoud (Schoonmaak) van 31/01/2027 om 22:00 tot 01/02/2027 om 02:00 overlapt met deze activiteit. |
| Duplicate reference | **Dubbele toewijzing** — Jan Peeters is meerdere keren toegewezen aan Onthaal binnen dezelfde activiteit. Voor de bezetting en de planningscontrole telt deze toewijzing slechts één keer mee. |
| Missing availability | Niet beschikbaar op 15/01/2027. |
| Excess days | Maandmaximum overschreden in januari 2027 (5 van 4 dagen). |

## Q505-1 — Duplicate references and daily warnings

Repeated references to the same Volunteer on the same scheduled task produce **one duplicate warning**. They cannot by themselves trigger a same-day, multiple-task or overlap warning. The person fills one position and works one day.

1. Find repeated references by Volunteer and scheduled task identity. A task with the same name in another occurrence is a different scheduled task.
2. Show one **Dubbele toewijzing** warning for each repeated combination, regardless of the number of copies.
3. For staffing and all other checks, treat each combination as one logical assignment. Keep the saved references intact during review.
4. Evaluate the remaining warnings independently. Another distinct task starting that day still triggers the daily warning. Missing availability and an exceeded monthly maximum still apply when relevant.
5. Apply the distinct warning counts from [UX-504](https://docs.google.com/document/d/1RhhpQnT_JAYYIpDLIhlgfMGt7DnISpXO/edit). Show the person once on the task. Use the existing [UX-502](https://docs.google.com/document/d/1-vnNyy1E13JRNcMkHjWUHMLym-S9AuDE/edit) actions to remove or replace all references together.

### Examples

Jan is available and within his monthly maximum. All activities start on the same Belgian-local date. Onthaal and Kassa belong to one shop opening. Transport is a separate activity. Each number counts distinct warnings for Jan under [BR-006](https://docs.google.com/document/d/1X-5y4thoqCplbdFrgTnDrF3sFKNus84l/edit).

| Assignments | Duplicate | Multiple tasks in one activity | Same day | Overlap | Unique total |
| --- | ---: | ---: | ---: | ---: | ---: |
| Onthaal twice | 1 | 0 | 0 | 0 | 1 |
| Onthaal three times | 1 | 0 | 0 | 0 | 1 |
| Onthaal and Kassa | 0 | 1 | 1 | 0 | 2 |
| Onthaal twice and Kassa | 1 | 1 | 1 | 0 | 3 |
| Onthaal and non-overlapping transport | 0 | 0 | 1 | 0 | 1 |
| Onthaal twice and overlapping transport | 1 | 0 | 1 | 1 | 3 |

## Interactions and states

- **Two tasks in one activity** trigger both the multiple-task and daily warnings. The occurrence cannot overlap itself. Distinct non-overlapping activities starting the same day trigger the daily warning. Cross-midnight overlap can occur without a shared start date.
- **Terug** leaves everything unchanged. Require no acknowledgement, justification or confirmation for retaining an assignment. Store no acknowledgement history. No dismissal or suppression action is available.
- **Vervangen** and **Verwijderen** open the corresponding UX-502 confirmation. If cancelled, keep the assignment. After a successful change refresh UX-503 and UX-504. Show any resulting vacancy even when all warnings clear.
- **Still applicable** — Keep the warning visible to every Coordinator. **Resolved** — Clear only resolved items and update counts following revalidation. If the assignment has gone, explain that the planning changed and return to current results.
- **Unavailable** — Offer retry for a failed read. Deny direct warning access to Volunteer-only and Administrator-only accounts. Keep validation data outside the Volunteer response and PDF.
- Warnings permit assignment, replacement and report generation. Eligibility and overstaffing remain blocking. A vacancy persists until filled, independently of any warning.

## Responsive layout and accessibility

Stack explanations under the assignment heading in both layouts. Use a warning symbol with a text heading and full explanation. Keep long names and overnight intervals readable. Make the return action and both change actions keyboard accessible, with focus restored to the result on return.

## Shared safeguards

Follow UX-109 for the signed-in header, role-based navigation and mobile **Menu**. Recheck permissions on every request. Clear restricted data on access loss. Use Dutch (Belgium), local dates in dd/MM/yyyy and times in HH:mm (Europe/Brussels). Support keyboard operation, visible focus, labelled controls, status announcements and reflow at 320 CSS px and 200% zoom. Aim for 44 px controls. Prevent repeated submissions while busy.

## Acceptance checks from US-505

- [ ] **AC-01 — Two tasks in one activity** — Assign two tasks in one activity. Show multiple-task and daily warnings without self-overlap.
- [ ] **AC-02 — Same day without overlap** — Compare morning and afternoon on the same day. Show only the daily conflict if otherwise valid.
- [ ] **AC-03 — Overlap across months** — Overlap 31 January 22:00–1 February 02:00 with 1 February 01:00. Show overlap without a daily conflict.
- [ ] **AC-04 — Duplicate reference** — Load an existing repeated reference. Count one filled position and one duplicate warning. Check that the duplicate alone produces no daily warning.
- [ ] **AC-05 — Show simultaneous warnings** — Show daily, overlap, availability and excess warnings together. Retain the assignment and all vacancies.
- [ ] **AC-06 — Review after correction** — Remove one of two overlapping same-day assignments. Clear both conflicts and show any vacancy.
- [ ] **AC-07 — Restrict validation** — Deny a Volunteer-only review or change, including direct access.
- [ ] **AC-08 — Explain each warning on the assignment** — Inspect person, task, full interval, other assignments and monthly figures in Dutch.
- [ ] **AC-09 — Review without acknowledgement** — Leave without acknowledgement. Reopen or use the existing confirmed change actions.
- [ ] **AC-10 — Keep unresolved warnings visible to all Coordinators** — Recheck as another Coordinator before and after a correction. Only resolved warnings disappear.
- [ ] **AC-11 — Keep warnings non-blocking** — Keep a warned eligible assignment within capacity and generate a report after checking.

## Shared warning checks

- [ ] With the Onderhoud filter active, follow the one overlap to both hidden assignments. Open either and inspect every relevant warning, then return to the same filtered list.
- [ ] Review an overlap with one start outside the selected period. Show the related assignment as context without including its staffing or unrelated warnings in the original totals.

## Verification of Q505-1

- [ ] Reproduce all six examples using saved test data. Compare the warning categories and unique totals in UX-503, UX-504 and this detail. Validation leaves the assignments unchanged.
- [ ] For Onthaal repeated three times on one unavailable date with a monthly maximum of zero, verify one duplicate, one availability and one monthly warning. Count one working day and no daily conflict.
- [ ] Repeat the same task type in two distinct non-overlapping activities on the same day. Expect a daily warning and no duplicate warning.

## Open questions

None.
