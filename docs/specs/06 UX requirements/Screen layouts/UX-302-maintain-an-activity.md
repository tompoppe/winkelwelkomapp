# UX-302 — Activiteit beheren

**User role** — Coordinator  
**Related story** — [US-302](https://drive.google.com/open?id=1EUh6x7f3s-gs2bQatbJ6fAZHoNafT_jZ) · [BR-001, BR-002, BR-003, BR-010, BR-011](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)  
**UX references** — [Design system](https://drive.google.com/open?id=1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9) · [UX-109](https://drive.google.com/open?id=1-8-G5ZfShMSNXtAPzmZkPSeMl0aDqEoy) · [UX-203](https://drive.google.com/open?id=17s4TVSXKV6LqLks5a77Pv-oPEESuTPT2)  
**Implementation baseline** — [Planning template](https://github.com/tompoppe/winkelwelkomapp/blob/d07617cef9d4fbefa2b0087556fe924db5283050/src/templates/work.html) · [Activity models](https://github.com/tompoppe/winkelwelkomapp/blob/d07617cef9d4fbefa2b0087556fe924db5283050/src/activities/models.py) · [Decisions including Q-010](https://github.com/tompoppe/winkelwelkomapp/blob/d07617cef9d4fbefa2b0087556fe924db5283050/docs/questions.md) · source review only.

## User goal

Identify a particular occurrence before changing its dates or staffing.

## Reuse and remaining work

The existing list already renders occurrence names, times and tasks. Reuse these values as the detail heading and task list. Add links to the permitted edits.

## Entry and exit

Planning → Beheren on the chosen occurrence → Terug naar planning. Each completed edit returns to this occurrence.

## Layout and wireframes

Illustrative layout. New Dutch copy and interaction details are proposals. Example data does not define configuration defaults.

```text
Winkelopening
14/05/2027 09:00 – 14/05/2027 12:00
[Datum en tijd wijzigen]
Taken                   Ingepland / vereist
Kassa                   1 / 2
[Bezetting wijzigen]
[Terug naar planning]    [Activiteit verwijderen]
```

Use a header above the tasks. On mobile, place each task action inside its own card. Separate deletion from the ordinary edit actions.

## Interactions

1. Open by occurrence identity. Show the copied description and use the stored task list even if the original configuration is missing.
2. Route date changes to UX-304, task inspection to UX-305 and staffing to UX-306. Keep the saved occurrence visible after an edit and refresh the affected details. Earlier reports retain their original content.
3. Open UX-308 only from the selected occurrence. Do not offer a type replacement or text editor pending the decisions below.

## Screen states

| State | Visible text or content | Behaviour |
| --- | --- | --- |
| Source removed | Use the stored name and description. | Keep dates and staffing editable. |
| Occurrence gone | Deze activiteit bestaat niet meer. | Remove stale actions and offer Terug naar planning. |
| Read failed | Activiteit laden lukt niet. | Offer Opnieuw proberen without showing an empty activity. |

## Accessibility and reuse

Give repeated actions accessible names that include the relevant task or start time. Return focus to the originating control after cancelling an edit. Follow the shared focus and error patterns. Check keyboard navigation and 200% zoom. Reuse the existing access-denied state if permissions change. Enforce Coordinator permissions on every write, including direct submissions.

## Acceptance checks from US-302

- [ ] **AC-01 — Keep the same occurrence** — Given several activities share a source type. When I save a valid change to one occurrence. Then the selected activity retains its identity and the other occurrences and shared configuration remain unchanged.
- [ ] **AC-02 — Maintain an activity after configuration changes** — Given the original type or a task definition has been renamed or removed. When I open the activity and adjust a valid staffing requirement. Then the change succeeds using the stored data. The copied names, descriptions, task set and original references remain intact.
- [ ] **AC-03 — Maintain planning after reporting** — Given a report already includes this activity. When I save a permitted change. Then current planning reflects the change and the earlier report remains unchanged.
- [ ] **AC-04 — Enforce Coordinator permissions** — Given a signed-in user holds only the Volunteer or Administrator role. When they attempt to edit an occurrence through a direct request. Then the operation is denied and current planning remains unchanged.

## Dependency and out of scope

Changing a shared definition is outside this workflow.

## Open questions

1. May a Coordinator edit the copied activity name or description for one occurrence? If so, which fields are mandatory?
2. Can the source type ever be replaced, or must the Coordinator create another occurrence?
