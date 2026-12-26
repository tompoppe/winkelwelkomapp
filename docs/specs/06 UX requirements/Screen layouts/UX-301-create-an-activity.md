# UX-301 — Activiteit toevoegen

**User role** — Coordinator  
**Related story** — [US-301](https://drive.google.com/open?id=1r7zOWFoSsnCrKGNsNZUMjjVGrbXc_8MC) · [BR-001, BR-002, BR-010](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)  
**UX references** — [Design system](https://drive.google.com/open?id=1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9) · [UX-109](https://drive.google.com/open?id=1-8-G5ZfShMSNXtAPzmZkPSeMl0aDqEoy) · [UX-203](https://drive.google.com/open?id=17s4TVSXKV6LqLks5a77Pv-oPEESuTPT2)  
**Implementation baseline** — [Planning template](https://github.com/tompoppe/winkelwelkomapp/blob/d07617cef9d4fbefa2b0087556fe924db5283050/src/templates/work.html) · [Activity models](https://github.com/tompoppe/winkelwelkomapp/blob/d07617cef9d4fbefa2b0087556fe924db5283050/src/activities/models.py) · [Decisions including Q-010](https://github.com/tompoppe/winkelwelkomapp/blob/d07617cef9d4fbefa2b0087556fe924db5283050/docs/questions.md) · source review only.

## User goal

Create one occurrence in Planning from a valid configured type.

## Reuse and remaining work

The Planning link and list exist. Add the creation action for Coordinators. The model stores a copied name and description. Q-010 confirms retirement of activity types, but the reviewed ActivityDefinition has no retirement field yet.

## Entry and exit

Planning → Activiteit toevoegen → saved occurrence (UX-302). Annuleren returns to Planning.

## Layout and wireframes

Illustrative layout. New Dutch copy and interaction details are proposals. Example data does not define configuration defaults.

```text
Activiteit toevoegen
Activiteitstype  [Kies een activiteitstype ▾]
Start            [dd/mm/jjjj] [uu:mm]
Einde            [dd/mm/jjjj] [uu:mm]
[Opslaan]  [Annuleren]
```

Keep the type above both date rows. On mobile, use a full-width selector and stack the two rows. Keep date and time together where space permits.

## Interactions

1. Choose a current type. Bind the choice to its identity. UX-303 owns the date controls and UX-305 owns task creation. One save creates the occurrence and the complete task set together.
2. Recheck the definition and all associations on submission. Exclude retired types. Block a retired, missing or empty task configuration even if the form opened before the change. Never silently omit a task.
3. After success, show the saved name, dates and task list. A second simultaneous request for the same interval receives the UX-303 duplicate error.

## Screen states

| State | Visible text or content | Behaviour |
| --- | --- | --- |
| No available type | Geen activiteitstypes beschikbaar. | Explain why saving is unavailable. Keep Annuleren accessible. |
| Invalid configuration | Deze activiteit kan niet worden aangemaakt. Laat de configuratie nakijken. | Associate the error with the type. Create nothing. |
| Saved | Activiteit toegevoegd. | Move focus to the saved activity heading. |

## Accessibility and reuse

After a type error, announce the message and focus the selector. Do not select a replacement automatically. Follow the shared focus and error patterns. Check keyboard navigation and 200% zoom. Reuse the existing access-denied state if permissions change. Enforce Coordinator permissions on every write, including direct submissions.

## Acceptance checks from US-301

- [ ] **AC-01 — Create one occurrence** — Given I have selected a valid type and a valid, non-duplicate interval. When I save the activity. Then the activity has its own identity, retains the original type identity and contains the copied name, description and complete task set under US-305.
- [ ] **AC-02 — Reject incomplete configuration** — Given the selected type has no tasks or references a missing task definition. When I try to create the activity. Then no activity or partial task set is created.
- [ ] **AC-03 — Prevent simultaneous duplicates** — Given two Coordinators submit the same type and interval. When both requests are processed. Then only one occurrence is created. The rejected request leaves no extra tasks.
- [ ] **AC-04 — Enforce Coordinator permissions** — Given a signed-in user holds only the Volunteer or Administrator role. When they attempt to create an activity through a direct request. Then the operation is denied and current planning remains unchanged.

## Dependency and out of scope

Configuration is maintained directly in the database. A task preview before saving remains open.

## Open questions

1. Which details should I see when choosing between activity types?
2. If the configuration changes while I am entering dates, should I review the updated details before saving?
