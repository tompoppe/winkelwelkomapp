# UX-307 — Planning

**User role** — Coordinator  
**Related story** — [US-307](https://drive.google.com/open?id=1VzBxdBm2NQGcFYx_RGvJzZoGlhRXWn8M) · [BR-002, BR-004, BR-010, BR-014](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)  
**UX references** — [Design system](https://drive.google.com/open?id=1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9) · [UX-109](https://drive.google.com/open?id=1-8-G5ZfShMSNXtAPzmZkPSeMl0aDqEoy) · [UX-203](https://drive.google.com/open?id=17s4TVSXKV6LqLks5a77Pv-oPEESuTPT2)  
**Implementation baseline** — [Planning template](https://github.com/tompoppe/winkelwelkomapp/blob/d07617cef9d4fbefa2b0087556fe924db5283050/src/templates/work.html) · [Activity models](https://github.com/tompoppe/winkelwelkomapp/blob/d07617cef9d4fbefa2b0087556fe924db5283050/src/activities/models.py) · [Decisions including Q-010](https://github.com/tompoppe/winkelwelkomapp/blob/d07617cef9d4fbefa2b0087556fe924db5283050/docs/questions.md) · source review only.

## User goal

Find an occurrence and identify shortages for each of its tasks.

## Reuse and remaining work

Extend /planning/ and the planning branch of work.html. Preserve the existing assignment names, Geen toewijzingen and empty list. The assisted Volunteer view uses the same template. Keep that view read-only.

## Entry and exit

Existing Planning navigation → Beheren (UX-302) or Activiteit toevoegen (UX-301). Return to the originating list position.

## Layout and wireframes

Illustrative layout. New Dutch copy and interaction details are proposals. Example data does not define configuration defaults.

```text
Planning                         [Activiteit toevoegen]
Winkelopening · 14/05/2027 09:00 – 12:00     [Beheren]
Taak       Ingepland   Vereist   Nog nodig
Kassa          1          3          2
Onthaal        0          2          2
Vervoer        2          2          0
```

Group tasks by occurrence. Keep assignment names beneath each task. On mobile, show a card per occurrence and a labelled count row per task, e.g. “1 van 3 ingepland · Nog 2 nodig”. Show both dates for overnight activities.

## Interactions

1. Keep the current chronological list as the baseline pending the filter decision. Identify each occurrence by copied name and Belgian-local interval. Use its identity for actions.
2. Count distinct assigned Volunteers per task. Show an unfilled task, a partial shortage and a fully covered task distinctly. Do not hide a task with no assignments.
3. After a change refresh the relevant row. Exclude deleted activities. Keep occurrences whose definitions have disappeared. Limit management actions to the Coordinator’s own planning context. Preserve existing read permissions pending clarification.

## Screen states

| State | Visible text or content | Behaviour |
| --- | --- | --- |
| Loading | Planning laden… | Mark the list busy. |
| Empty | Geen activiteiten gepland | Keep creation available to Coordinators. |
| Read failed | Planning laden lukt niet. | Offer Opnieuw proberen instead of an empty result. |
| Covered | Volledig bezet | Show zero remaining alongside the status. |

## Accessibility and reuse

Use a heading per occurrence and scoped table headers. Include the name and interval in each Beheren accessible name. Express shortages numerically as well as visually. Follow the shared focus and error patterns. Check keyboard navigation and 200% zoom. Keep assistance read-only. Enforce Coordinator permissions on every write, including direct submissions.

## Acceptance checks from US-307

- [ ] **AC-01 — Distinguish occurrences** — Given two activities share a copied name and start on the same day at different times. When I consult the overview. Then I can distinguish their intervals in Belgian local time and see the tasks for each occurrence.
- [ ] **AC-02 — Identify shortages** — Given one task requires three Volunteers and has one assigned, another requires two and has none, and a third is fully staffed. When I review their coverage. Then the first two each show two unfilled positions and the third shows no shortage.
- [ ] **AC-03 — Show current planning** — Given one activity has lost its source definition and another has been deleted. When I review current activities. Then the first remains readable using its copied data and the deleted activity is absent.
- [ ] **AC-04 — Enforce Coordinator permissions** — Given a signed-in user holds only the Volunteer or Administrator role. When they attempt to change staffing from the overview through a direct request. Then the operation is denied and current planning remains unchanged.

## Dependency and out of scope

Assignment editing and publication remain in Epics 5 and 6.

## Open questions

1. Which date range and ordering should appear initially? Should a date filter include activities that started earlier but overlap the range?
2. Which filters or views are needed, and what should appear when there are no results?
3. Which other roles, if any, may consult this overview?
