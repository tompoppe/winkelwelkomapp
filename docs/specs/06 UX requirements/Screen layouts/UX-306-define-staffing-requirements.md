# UX-306 — Bezetting wijzigen

**User role** — Coordinator  
**Related story** — [US-306](https://drive.google.com/open?id=1DtvyjEoaZVIPV3few3EafVqx02rvkVZS) · [BR-003, BR-004, BR-006, BR-010, BR-011](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)  
**UX references** — [Design system](https://drive.google.com/open?id=1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9) · [UX-109](https://drive.google.com/open?id=1-8-G5ZfShMSNXtAPzmZkPSeMl0aDqEoy) · [UX-203](https://drive.google.com/open?id=17s4TVSXKV6LqLks5a77Pv-oPEESuTPT2)  
**Implementation baseline** — [Planning template](https://github.com/tompoppe/winkelwelkomapp/blob/d07617cef9d4fbefa2b0087556fe924db5283050/src/templates/work.html) · [Activity models](https://github.com/tompoppe/winkelwelkomapp/blob/d07617cef9d4fbefa2b0087556fe924db5283050/src/activities/models.py) · [Decisions including Q-010](https://github.com/tompoppe/winkelwelkomapp/blob/d07617cef9d4fbefa2b0087556fe924db5283050/docs/questions.md) · source review only.

## User goal

Change the required headcount for one task without changing the shared default.

## Reuse and remaining work

Reuse the positive staffing fields on the task models, assignment data and edit-form safeguards. Add a task-specific number field and check current assigned Volunteers at save.

## Entry and exit

UX-302 → Bezetting wijzigen on a task → updated task in UX-302.

## Layout and wireframes

Illustrative layout. New Dutch copy and interaction details are proposals. Example data does not define configuration defaults.

```text
Bezetting wijzigen · Kassa
Winkelopening · 14/05/2027 09:00 – 12:00
Ingepland                  2
Vereiste bezetting         [3]
Nog nodig                  1
[Opslaan]  [Annuleren]
```

Align counts beside their labels. On mobile keep the activity, date and task above the field and the resulting shortage directly below.

## Interactions

1. Start with this task’s current requirement. Show the difference between required and distinct assigned Volunteers. Duplicate references count once and receive a separate warning.
2. Accept positive whole numbers at least equal to actual staffing. Recheck assignments on save. A new assignment may make the entered value too low. Preserve the old requirement on rejection.
3. Refresh Planning after success. Other occurrences, shared defaults and earlier reports are unchanged. Editing remains possible after reporting or retirement of a source definition.

## Screen states

| State | Visible text or content | Behaviour |
| --- | --- | --- |
| Invalid number | Vul een geheel getal van minstens 1 in. | Reject blank, zero, negative and fractional values. |
| Below actual | Er zijn al 2 vrijwilligers ingepland. Vul minstens 2 in. | Use the live count and correct singular or plural. |
| Repeated Volunteer | Een vrijwilliger staat meermaals bij deze taak. | Count that person once. |
| Saved | Bezetting opgeslagen. | Show the updated requirement and remaining shortage. |

## Accessibility and reuse

Connect the minimum and error to the number field. Announce the resulting shortage in text. Keep keyboard entry available. Follow the shared focus and error patterns. Check keyboard navigation and 200% zoom. Reuse the existing access-denied state if permissions change. Enforce Coordinator permissions on every write, including direct submissions.

## Acceptance checks from US-306

- [ ] **AC-01 — Adjust a single requirement** — Given two occurrences use the same task type with a default of two. When I raise one requirement to three after report generation. Then only the selected task requires three. The shared default, other occurrence and earlier report remain unchanged.
- [ ] **AC-02 — Reject invalid counts** — Given a task has no assignments. When I submit zero, a negative number or a fraction. Then the requirement remains unchanged because only positive integers are valid.
- [ ] **AC-03 — Prevent overstaffing** — Given three distinct Volunteers are assigned. When I try to reduce the requirement to two. Then the reduction is rejected. A requirement of three is allowed.
- [ ] **AC-04 — Count actual coverage** — Given a task requires three Volunteers and has two references to the same Volunteer. When I review the staffing. Then one position is filled and two are unfilled. The duplicate is flagged separately.
- [ ] **AC-05 — Enforce Coordinator permissions** — Given a signed-in user holds only the Volunteer or Administrator role. When they attempt to change an activity-specific requirement through a direct request. Then the operation is denied and current planning remains unchanged.

## Dependency and out of scope

Assigning or removing Volunteers belongs to Epic 5.

## Open questions

1. Should Coordinators be able to adjust staffing during creation as well as afterwards?
2. If several tasks are edited together, should one invalid change prevent all changes from being saved?
