# UX-303 — Datum en tijd instellen

**User role** — Coordinator  
**Related story** — [US-303](https://drive.google.com/open?id=1GwebD3yVhNs7VE72f-OfmhrQVJCzBQtH) · [BR-002, BR-006, BR-007, BR-008, BR-010](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)  
**UX references** — [Design system](https://drive.google.com/open?id=1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9) · [UX-109](https://drive.google.com/open?id=1-8-G5ZfShMSNXtAPzmZkPSeMl0aDqEoy) · [UX-203](https://drive.google.com/open?id=17s4TVSXKV6LqLks5a77Pv-oPEESuTPT2)  
**Implementation baseline** — [Planning template](https://github.com/tompoppe/winkelwelkomapp/blob/d07617cef9d4fbefa2b0087556fe924db5283050/src/templates/work.html) · [Activity models](https://github.com/tompoppe/winkelwelkomapp/blob/d07617cef9d4fbefa2b0087556fe924db5283050/src/activities/models.py) · [Decisions including Q-010](https://github.com/tompoppe/winkelwelkomapp/blob/d07617cef9d4fbefa2b0087556fe924db5283050/docs/questions.md) · source review only.

## User goal

Enter a valid Belgian-local interval for one occurrence.

## Reuse and remaining work

The activity model enforces positive duration and uniqueness. Add labelled input fields and translate rejected saves into actionable feedback. The existing month selector cannot represent an interval.

## Entry and exit

Embedded in UX-301. UX-304 reuses the same fields and validation. The parent form owns save and cancel.

## Layout and wireframes

Illustrative layout. New Dutch copy and interaction details are proposals. Example data does not define configuration defaults.

```text
Datum en tijd · Belgische tijd
                Datum        Tijd
Start           [31/01/2027] [22:00]
Einde           [01/02/2027] [01:00]
Voor de beschikbaarheid telt 31/01/2027.
```

Group each date and time under Start or Einde. On mobile, stack groups in chronological order. Keep the end date explicit, including on the same day.

## Interactions

1. Use Europe/Brussels with seasonal offsets. A crossing of midnight or a month boundary counts once on the local start date. Do not infer the next day from an earlier end time.
2. Allow overlaps, different types at the same time and multiple intervals of one type per day. Reject only an exact match of original type identity, start and end against another existing activity. Ignore deleted occurrences, copied names, staffing and assignments in this comparison.
3. Validate again at save, including simultaneous submissions. Keep entered values visible after rejection. No override or partial save.

## Screen states

| State | Visible text or content | Behaviour |
| --- | --- | --- |
| Incomplete | Vul de start- en einddatum en beide tijdstippen in. | Identify the missing fields. |
| Invalid order | Kies een eindmoment na het startmoment. | Focus the end group. |
| Duplicate | Deze activiteit is al gepland met dezelfde start- en eindtijd. Kies een ander tijdstip. | Link the message to both groups. Use the same wording in UX-304. |

## Accessibility and reuse

Label all four controls independently, for example Startdatum and Starttijd. Make typed entry possible and do not require a pointer-operated calendar. Follow the shared focus and error patterns. Check keyboard navigation and 200% zoom. Reuse the existing access-denied state if permissions change. Enforce Coordinator permissions on every write, including direct submissions.

## Acceptance checks from US-303

- [ ] **AC-01 — Schedule across a month boundary** — Given an activity starts on 31 January at 22:00 and ends on 1 February at 01:00 Belgian time. When I save this non-duplicate occurrence. Then it spans both dates. Availability and working-day counts use 31 January only.
- [ ] **AC-02 — Reject an invalid interval** — Given the end equals or precedes the start. When I try to save. Then the activity is not created.
- [ ] **AC-03 — Allow distinct overlapping occurrences** — Given a type is scheduled from 09:00 to 12:00. When I schedule the same type from 10:00 to 12:00 on that day. Then both activities exist. A different type may also use the original interval.
- [ ] **AC-04 — Block an exact duplicate** — Given an existing activity has the same original type identity and start and end times. When I try to schedule it again with different staffing. Then creation is blocked without override or partial data. A copied name change does not bypass this check.
- [ ] **AC-05 — Enforce Coordinator permissions** — Given a signed-in user holds only the Volunteer or Administrator role. When they attempt to schedule an occurrence through a direct request. Then the operation is denied and current planning remains unchanged.

## Dependency and out of scope

The example illustrates one interval. Batch entry and recurrence remain undecided.

## Open questions

1. Should several dates be entered together, through recurrence, or individually? If entered together, what happens when one date fails?
2. How should users enter ambiguous or nonexistent times during Belgian clock changes?
3. What Dutch wording should explain a duplicate on creation and rescheduling (US-304)?
