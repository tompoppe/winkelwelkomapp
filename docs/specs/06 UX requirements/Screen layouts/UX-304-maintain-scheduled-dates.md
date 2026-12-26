# UX-304 — Datum en tijd wijzigen

**User role** — Coordinator  
**Related story** — [US-304](https://drive.google.com/open?id=1DH06PE-fsCwvs4pL30k4N9wZXMulPnH8) · [BR-002, BR-006, BR-007, BR-008, BR-010, BR-011, BR-014](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)  
**UX references** — [Design system](https://drive.google.com/open?id=1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9) · [UX-109](https://drive.google.com/open?id=1-8-G5ZfShMSNXtAPzmZkPSeMl0aDqEoy) · [UX-203](https://drive.google.com/open?id=17s4TVSXKV6LqLks5a77Pv-oPEESuTPT2)  
**Implementation baseline** — [Planning template](https://github.com/tompoppe/winkelwelkomapp/blob/d07617cef9d4fbefa2b0087556fe924db5283050/src/templates/work.html) · [Activity models](https://github.com/tompoppe/winkelwelkomapp/blob/d07617cef9d4fbefa2b0087556fe924db5283050/src/activities/models.py) · [Decisions including Q-010](https://github.com/tompoppe/winkelwelkomapp/blob/d07617cef9d4fbefa2b0087556fe924db5283050/docs/questions.md) · source review only.

## User goal

Move one existing occurrence without creating a second activity.

## Reuse and remaining work

Reuse the stored occurrence identity, existing dirty-form handling and UX-303 controls. Add the original interval as a comparison above the editable values.

## Entry and exit

UX-302 → Datum en tijd wijzigen → UX-302. Annuleren leaves the saved interval intact.

## Layout and wireframes

Illustrative layout. New Dutch copy and interaction details are proposals. Example data does not define configuration defaults.

```text
Datum en tijd wijzigen · Winkelopening
Huidig   14/05/2027 09:00 – 14/05/2027 12:00
Start    [14/05/2027] [10:00]
Einde    [14/05/2027] [13:00]
[Opslaan]  [Annuleren]
```

Keep the current interval visible above the form on both widths. Let it wrap at the interval separator on narrow screens.

## Interactions

1. Prefill the saved values. Compare with other occurrences only. Keeping the original interval is valid. Use the retained definition identity even if the source is gone.
2. Apply UX-303 interval validation. If another Coordinator takes the slot first, keep the proposed values available for correction and leave the stored activity untouched.
3. After success show the updated interval in detail and Planning. Use the new start date for availability and monthly attribution under UX-203. Keep earlier reports unchanged. Assignment handling remains open.

## Screen states

| State | Visible text or content | Behaviour |
| --- | --- | --- |
| Duplicate | Deze activiteit is al gepland met dezelfde start- en eindtijd. Kies een ander tijdstip. | Keep the current interval above the rejected edit. |
| Saved | Datum en tijd gewijzigd. | Announce the saved interval. |
| Removed while editing | Deze activiteit bestaat niet meer. | Return to Planning without creating a replacement. |

## Accessibility and reuse

Use separate labels for current and proposed times. On error, preserve the current interval as readable text and focus the first invalid field. Follow the shared focus and error patterns. Check keyboard navigation and 200% zoom. Reuse the existing access-denied state if permissions change. Enforce Coordinator permissions on every write, including direct submissions.

## Acceptance checks from US-304

- [ ] **AC-01 — Reschedule an occurrence** — Given the proposed Belgian-local end is later than the start and the interval is unique for this type. When I save the revised interval. Then the same occurrence has the new times. Its new start date determines daily and monthly attribution. Earlier reports remain unchanged.
- [ ] **AC-02 — Exclude the current activity** — Given no other activity has the same original type and interval. When I save the existing times unchanged. Then the activity does not conflict with itself.
- [ ] **AC-03 — Reject a conflicting change** — Given another occurrence of the same original type already uses the proposed interval, or the end is no later than the start. When I submit the change. Then the original data remains intact. A duplicate cannot be overridden, even during concurrent edits or when the source definition is gone.
- [ ] **AC-04 — Enforce Coordinator permissions** — Given a signed-in user holds only the Volunteer or Administrator role. When they attempt to reschedule an occurrence through a direct request. Then the operation is denied and current planning remains unchanged.

## Dependency and out of scope

Deletion is covered by UX-308. No notification or automatic reassignment is specified.

## Open questions

1. When dates change, what happens to existing assignments and how should affected Volunteers learn of the change?
2. What Dutch duplicate message should be shared with US-303?
