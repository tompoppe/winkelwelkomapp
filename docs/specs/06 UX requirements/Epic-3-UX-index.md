# Epic 3 · Winkel Welkom — UX index

**Scope** — Activity management, US-301 through US-308. Extend Planning for Coordinators. The eight documents describe shared screens and interactions. The layouts cover desktop and mobile behaviour, feedback, accessibility checks and story decisions.

**Baseline** — [Repository main at d07617c](https://github.com/tompoppe/winkelwelkomapp/commit/d07617cef9d4fbefa2b0087556fe924db5283050) · [Design system](https://drive.google.com/open?id=1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9) · [UX-109](https://drive.google.com/open?id=1-8-G5ZfShMSNXtAPzmZkPSeMl0aDqEoy) · [UX-203](https://drive.google.com/open?id=17s4TVSXKV6LqLks5a77Pv-oPEESuTPT2). Source inspection only. New copy and layouts are proposals. Open questions remain with each layout.

## Screen layouts and wireframes

| Layout | Story | Dutch heading | Where it appears | Desktop | Mobile |
| --- | --- | --- | --- | --- | --- |
| [UX-301](https://drive.google.com/open?id=1a6JHhdbcbvfetodtveLP_PDcifA3_9X1) | [US-301](https://drive.google.com/open?id=1r7zOWFoSsnCrKGNsNZUMjjVGrbXc_8MC) | Activiteit toevoegen | Creation form | [Desktop](https://drive.google.com/file/d/1oWWxIfVHHSoBBaoK2BusqVJ1ydKHG_ub/view) | [Mobile](https://drive.google.com/file/d/1Z0H_4EvBSKGkg0uPDMIIZZubFuKqvXRf/view) |
| [UX-302](https://drive.google.com/open?id=1DZvxY2WnXZxhWufff8ZBNzjIaQC9qELL) | [US-302](https://drive.google.com/open?id=1EUh6x7f3s-gs2bQatbJ6fAZHoNafT_jZ) | Activiteit beheren | Occurrence detail | [Desktop](https://drive.google.com/file/d/1GUmsE48vF8d9C43X7gXktjRd3ZJCrAsD/view) | [Mobile](https://drive.google.com/file/d/19pcqTYGhHthUbfMQiBiqLrt9HJTEuY37/view) |
| [UX-303](https://drive.google.com/open?id=18oMiZU-Ln516JoAdeGhRnUS9IKSu3R4q) | [US-303](https://drive.google.com/open?id=1GwebD3yVhNs7VE72f-OfmhrQVJCzBQtH) | Datum en tijd instellen | Shared date fields | [Desktop](https://drive.google.com/file/d/1uGoI4dCWt0vsSRCV2CggFVSV1-xZDIEv/view) | [Mobile](https://drive.google.com/file/d/1xSjxjt7M3V3VMYMXRTHc2QVg5jMWuVfj/view) |
| [UX-304](https://drive.google.com/open?id=1Yr7KpYwvRYh9DdTUwgHZAKjp2lmBoPK5) | [US-304](https://drive.google.com/open?id=1DH06PE-fsCwvs4pL30k4N9wZXMulPnH8) | Datum en tijd wijzigen | Edit interval | [Desktop](https://drive.google.com/file/d/1Va8TAMcp-e3Y2U8DolkQZJt5rPX0ABn7/view) | [Mobile](https://drive.google.com/file/d/19n1po9F1JVi6qx5vU1JAxOZoKWhNrO0-/view) |
| [UX-305](https://drive.google.com/open?id=1Xks-dGZyyIQxt8XmrvGZrDgrzqFuKGXa) | [US-305](https://drive.google.com/open?id=16jfnMDE8QylKMHu615e9CoP1q5KfJxZM) | Vereiste taken | Task list within detail | [Desktop](https://drive.google.com/file/d/1Kxct2iXQdOO-VZb1XNL7OPsZj8B0xnCh/view) | [Mobile](https://drive.google.com/file/d/147LNEA9KMpPspjoMi54F-4-IuKakscsU/view) |
| [UX-306](https://drive.google.com/open?id=1ELm2zQSk6mrd8WLlFLHvZRy2pJP7EJJj) | [US-306](https://drive.google.com/open?id=1DtvyjEoaZVIPV3few3EafVqx02rvkVZS) | Bezetting wijzigen | One task within one occurrence | [Desktop](https://drive.google.com/file/d/1S09P9VI9S7OUqGd-kcIBLuOWAxhI1WOn/view) | [Mobile](https://drive.google.com/file/d/1A47TVLwTMmAo703IUqK4Z4hnr44dWjRL/view) |
| [UX-307](https://drive.google.com/open?id=1HpBUrgiUmyMS2dRR8KDo35aj-Xix8HwF) | [US-307](https://drive.google.com/open?id=1VzBxdBm2NQGcFYx_RGvJzZoGlhRXWn8M) | Planning | Foldable activities and staffing totals | [Desktop](https://drive.google.com/file/d/1ls4Q3611tXu6pRshg_Ylzh_Tl0jK34lQ/view) | [Mobile](https://drive.google.com/file/d/1-H37qy10j61zSIlJAGoiLKSO2st-XkXg/view) |
| [UX-308](https://drive.google.com/open?id=1tVc4VwMSPUaLfp0LPQcCAk3ynqRP1kxw) | [US-308](https://drive.google.com/open?id=1S0-I7rdGio9WeCyeQp7LHn3fEL_TYp5c) | Activiteit verwijderen | Deletion review proposal | [Desktop](https://drive.google.com/file/d/1FD8LC0z4Curm-V4T9gjkcrAUjYkC7aL4/view) | [Mobile](https://drive.google.com/file/d/11W4QHFf1XbtUmZu7gvux62PsXN6EPhJh/view) |

## Implementation handover

1. Start with UX-307. Reuse [Planning navigation](https://github.com/tompoppe/winkelwelkomapp/blob/d07617cef9d4fbefa2b0087556fe924db5283050/src/templates/base.html), the [schedule query](https://github.com/tompoppe/winkelwelkomapp/blob/d07617cef9d4fbefa2b0087556fe924db5283050/src/volunteers/views.py) and [list template](https://github.com/tompoppe/winkelwelkomapp/blob/d07617cef9d4fbefa2b0087556fe924db5283050/src/templates/work.html). Follow [UX-503](https://docs.google.com/document/d/1AiYw7SCU2DMNc8porg3EkaqVdhHYJgD-/edit) Q503-1 to Q503-4. A folded activity uses one desktop line and may wrap on mobile. Show the name, date, both times, overnight end date when applicable, filled/required counts, open positions and a separate warning count for operational Coordinators. **Alles inklappen** and **Alles uitklappen** act on the whole list. Keep the assisted Volunteer context read-only. Check permissions independently of which links are displayed.
2. Open UX-301 from Planning. UX-303 captures the interval and UX-305 describes the required task set. Save once. Follow [Q-010](https://github.com/tompoppe/winkelwelkomapp/blob/d07617cef9d4fbefa2b0087556fe924db5283050/docs/questions.md) for retired types and tasks. A missing source must not prevent use of an existing occurrence.
3. From UX-302, edit the interval in UX-304 or the headcount in UX-306. Reuse [form safeguards](https://github.com/tompoppe/winkelwelkomapp/blob/d07617cef9d4fbefa2b0087556fe924db5283050/src/static/app.js). Use Belgian local dates and 24-hour times. Test overnight intervals, simultaneous duplicate saves and changes after report generation.
4. UX-308 removes the selected occurrence under BR-014. Check [monthly counts](https://github.com/tompoppe/winkelwelkomapp/blob/d07617cef9d4fbefa2b0087556fe924db5283050/src/planning/monthly.py) after a move or deletion, including two assignments on one start date. Verify the last deletion restores the existing empty state.

## Decisions still needed

Review the questions in each layout before committing to bulk entry, clock-change handling, editable text fields, assignment changes, confirmation or notifications. The task list is mandatory. Its pre-save preview remains open. Activity and task configuration stays outside the application UI.

## Files

[Screen layouts](https://drive.google.com/drive/folders/1-ZAIPnYOvc9TYn71yuJmHZWIwLPpLA28) · [Epic 3 user stories](https://drive.google.com/drive/folders/1wuqd3tea3E2_dO36XC7l17Znyv0_Pss7) · [Epic 2 UX index](https://drive.google.com/open?id=1F7Le4hS7G202zOwNt2L96h1TkmwOHDjT)
