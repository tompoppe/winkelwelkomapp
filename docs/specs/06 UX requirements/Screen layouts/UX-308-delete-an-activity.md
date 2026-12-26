# UX-308 — Activiteit verwijderen

**User role** — Coordinator  
**Related story** — [US-308](https://drive.google.com/open?id=1S0-I7rdGio9WeCyeQp7LHn3fEL_TYp5c) · [BR-014, BR-002, BR-008, BR-010, BR-011](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)  
**UX references** — [Design system](https://drive.google.com/open?id=1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9) · [UX-109](https://drive.google.com/open?id=1-8-G5ZfShMSNXtAPzmZkPSeMl0aDqEoy) · [UX-203](https://drive.google.com/open?id=17s4TVSXKV6LqLks5a77Pv-oPEESuTPT2)  
**Implementation baseline** — [Planning template](https://github.com/tompoppe/winkelwelkomapp/blob/d07617cef9d4fbefa2b0087556fe924db5283050/src/templates/work.html) · [Activity models](https://github.com/tompoppe/winkelwelkomapp/blob/d07617cef9d4fbefa2b0087556fe924db5283050/src/activities/models.py) · [Decisions including Q-010](https://github.com/tompoppe/winkelwelkomapp/blob/d07617cef9d4fbefa2b0087556fe924db5283050/docs/questions.md) · source review only.

## User goal

Remove exactly one occurrence and its dependent tasks and assignments from operational planning.

## Reuse and remaining work

Reuse the existing destructive-action confirmation pattern and monthly comparison logic. Add the occurrence-specific operation. The review below is a proposal pending confirmation of the interaction.

## Entry and exit

UX-302 → Activiteit verwijderen → Planning on success. Annuleren returns to the unchanged detail.

## Layout and wireframes

Illustrative layout. New Dutch copy and interaction details are proposals. Example data does not define configuration defaults.

```text
Activiteit verwijderen?
Winkelopening · 14/05/2027 09:00 – 12:00
Ook de taken en toewijzingen van deze activiteit
worden verwijderd. Eerdere rapporten blijven behouden.
[Annuleren]  [Activiteit verwijderen]
```

Keep identity and consequences together above separate actions. On mobile stack the buttons, with Annuleren first. The review text is proposed, including whether confirmation is required.

## Interactions

1. Target the selected identity even for identical display names. Allow past, current and future occurrences with assignments or earlier reports. No preliminary unassignment or report withdrawal.
2. Remove the occurrence, tasks and assignments together or preserve all on failure. Leave other activities, definitions, Volunteer records, availability, eligibility and commitments intact.
3. After success remove the entry from current planning, validation and future reports. Earlier reports remain intact. The same type and interval can be scheduled again if otherwise valid.
4. Refresh UX-203 for the start month. If two assigned Volunteers lose this occurrence and only one retains another assignment on the same local date, only the other person’s monthly count drops by one.

## Screen states

| State | Visible text or content | Behaviour |
| --- | --- | --- |
| Review dismissed | Annuleren | Make no change. Restore focus to the trigger. |
| Success | Activiteit verwijderd. | Focus the next occurrence or the Planning heading if empty. |
| Failed operation | Verwijderen mislukt. Er is niets gewijzigd. | Use only for a confirmed rollback. For an unknown outcome reload before retry. |
| Already gone | Deze activiteit bestaat niet meer. | Refresh Planning without acting on another row. |

## Accessibility and reuse

If a dialog is used, label it by its heading, initially focus Annuleren, contain focus and let Escape dismiss it. Never use colour alone for the destructive action. Follow the shared focus and error patterns. Check keyboard navigation and 200% zoom. Reuse the existing access-denied state if permissions change. Enforce Coordinator permissions on every write, including direct submissions.

## Acceptance checks from US-308

- [ ] **AC-01 — Delete any scheduled occurrence** — Given a past, current or future activity, including one with assigned Volunteers or an earlier planning report. When I delete it. Then the activity disappears from current planning and validation without prior unassignment or report withdrawal.
- [ ] **AC-02 — Delete dependent records together** — Given the activity has tasks and assignments. When I delete it. Then the activity, all its tasks and all their assignments are removed in one operation. If the operation fails, all remain intact.
- [ ] **AC-03 — Preserve unrelated data** — Given another occurrence uses the same configuration or Volunteers. When I delete the selected activity. Then the other occurrence and its assignments, source configuration, Volunteer records, availability, eligibility and monthly commitments remain unchanged.
- [ ] **AC-04 — Recalculate monthly working days** — Given two Volunteers are assigned to the activity and only one has another assignment on the same Belgian-local start date. When I delete the activity. Then that date still counts once for the Volunteer with another assignment. The other Volunteer’s count drops by one in the start month.
- [ ] **AC-05 — Preserve earlier reports** — Given a generated report includes the activity. When I delete it and generate a report for the same period. Then the earlier report remains unchanged and the new report excludes the deleted activity and its assignments.
- [ ] **AC-06 — Release the interval** — Given I deleted an activity and its type is still available. When I schedule an otherwise valid occurrence of that type with the same start and end. Then the deleted occurrence does not trigger a duplicate rejection.
- [ ] **AC-07 — Enforce Coordinator permissions** — Given a user lacks the Coordinator role, including an Administrator or Volunteer without that role. When they attempt deletion, including through a direct request. Then the application denies the request and preserves the activity, tasks and assignments.

## Dependency and out of scope

Physical storage is a technical decision. No archive, undo, notification or cancellation status is introduced.

## Open questions

1. What confirmation and impact information should appear before deletion?
2. Should affected Volunteers be notified of deletion? If so, how and when?
3. Does cancellation mean deletion under BR-014, or is a separate cancellation status required?
