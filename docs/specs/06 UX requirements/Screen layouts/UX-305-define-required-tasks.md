# UX-305 — Vereiste taken

**User role** — Coordinator  
**Related story** — [US-305](https://drive.google.com/open?id=16jfnMDE8QylKMHu615e9CoP1q5KfJxZM) · [BR-001, BR-002, BR-003, BR-010](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)  
**UX references** — [Design system](https://drive.google.com/open?id=1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9) · [UX-109](https://drive.google.com/open?id=1-8-G5ZfShMSNXtAPzmZkPSeMl0aDqEoy) · [UX-203](https://drive.google.com/open?id=17s4TVSXKV6LqLks5a77Pv-oPEESuTPT2)  
**Implementation baseline** — [Planning template](https://github.com/tompoppe/winkelwelkomapp/blob/d07617cef9d4fbefa2b0087556fe924db5283050/src/templates/work.html) · [Activity models](https://github.com/tompoppe/winkelwelkomapp/blob/d07617cef9d4fbefa2b0087556fe924db5283050/src/activities/models.py) · [Decisions including Q-010](https://github.com/tompoppe/winkelwelkomapp/blob/d07617cef9d4fbefa2b0087556fe924db5283050/docs/questions.md) · source review only.

## User goal

Check the full set of tasks copied to an occurrence.

## Reuse and remaining work

Planning lists task names and assignments. Reuse its task iteration, adding the copied task description and required count. UX-201 selects personal eligibility and must remain separate.

## Entry and exit

Part of UX-302 after creation. Open Bezetting wijzigen for a specific task under UX-306.

## Layout and wireframes

Illustrative layout. New Dutch copy and interaction details are proposals. Example data does not define configuration defaults.

```text
Vereiste taken · Winkelopening
Taak       Omschrijving            Vereiste bezetting
Kassa      Aankopen afrekenen      2
Onthaal    Bezoekers verwelkomen   1
```

Use a table within the occurrence. Stack named task cards with visible labels on mobile. Allow long descriptions to wrap.

## Interactions

1. On creation copy each associated task exactly once with its own identity, original reference, name, definition and initial shared count. Require at least one task.
2. Reject invalid sets, including omitted, duplicate, retired or unrelated definitions. Block the entire creation under UX-301. Do not expose task selection, removal or addition controls.
3. Read saved tasks from the occurrence. If configuration changes, only new activities use the revised set. A retired task may still appear here even though UX-201 excludes it from new eligibility choices.

## Screen states

| State | Visible text or content | Behaviour |
| --- | --- | --- |
| Valid set | Vereiste taken | Show all saved tasks even when nobody is assigned. |
| Invalid at creation | Deze activiteit kan niet worden aangemaakt. Laat de configuratie nakijken. | Return to the type field in UX-301. |
| Read failed | Taken laden lukt niet. | Offer Opnieuw proberen. Do not report zero required tasks. |

## Accessibility and reuse

Associate each staffing count with its task name. Use text labels for read-only values instead of disabled checkboxes. Follow the shared focus and error patterns. Check keyboard navigation and 200% zoom. Reuse the existing access-denied state if permissions change. Enforce Coordinator permissions on every write, including direct submissions.

## Acceptance checks from US-305

- [ ] **AC-01 — Include every configured task once** — Given the type has two associated task definitions. When I create an activity. Then it contains two separately identified tasks. Each retains its original definition identity and copies its name, definition and shared staffing default.
- [ ] **AC-02 — Enforce the complete set** — Given an operation would omit, remove, duplicate or add an unrelated task. When the operation is submitted. Then the invalid task set is rejected and no incomplete occurrence is saved.
- [ ] **AC-03 — Keep existing tasks intact** — Given an Administrator changes the associations for future occurrences. When I compare an existing occurrence with a new one. Then the earlier task set is intact and the new occurrence follows the current configuration.
- [ ] **AC-04 — Enforce Coordinator permissions** — Given a signed-in user holds only the Volunteer or Administrator role. When they attempt to create an occurrence with its tasks through a direct request. Then the operation is denied and current planning remains unchanged.

## Dependency and out of scope

The illustration shows the saved occurrence. Whether a pre-save preview is required remains open.

## Open questions

1. Should the Coordinator see a preview of the mandatory tasks before saving?
2. How should an invalid configuration be reported to the Coordinator and Administrator?
