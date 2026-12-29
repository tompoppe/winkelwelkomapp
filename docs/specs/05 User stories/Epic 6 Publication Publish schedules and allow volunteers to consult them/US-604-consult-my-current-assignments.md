# US-604 — Consult my current assignments

## User story

As a Volunteer, I want to find my own assignments so that I know when to attend and which tasks to perform.

## Description

1. Open **Planning** for the current month or use **Toewijzingen** on my own profile for the selected month. Both open **Mijn planning**.
2. Review the monthly summary and each assigned task. Expand an activity to see who else is working and what they are doing.
3. Switch to **Volledige planning** to see all activities for the same month (US-603).
4. If needed, ask a Coordinator to consult the schedule on my behalf under US-110.

### Example — Mijn planning · Januari 2027

**4 dagen ingepland · Maandmaximum 5 dagen**

| Datum | Tijd | Activiteit | Mijn taak |
| --- | --- | --- | --- |
| Vr 08/01 | 09:00–12:00 | Winkelopening | Onthaal |
| Za 09/01 | 14:00–16:00 | Goederentransport | Chauffeur |
| Di 12/01 | 09:00–12:00 | Winkelopening | Groenten |
| Vr 22/01 | 09:00–12:00 | Winkelopening | Kassa |

## Preconditions

- For direct access I am signed in and hold the Volunteer role. For assisted access a signed-in Coordinator has selected an eligible account under US-110. The Volunteer need not sign in for assistance.

## Acceptance criteria

### AC-01 — Identify my work

- **Given** several Volunteers have assignments across different activity types  
- **When** I consult my assignments  
- **Then** I can distinguish each of my own tasks, its activity and scheduled start and end from other Volunteers’ assignments, regardless of report generation.

### AC-02 — Show all assignments

- **Given** I have two assigned tasks on one date and an overnight activity  
- **When** I consult my assignments  
- **Then** both same-day tasks are visible and the overnight activity shows its actual start and end dates and times in Belgian local time.

### AC-03 — Reflect changes

- **Given** a Coordinator has replaced me on one task and assigned me to another  
- **When** I consult my assignments again  
- **Then** the new task is included and the previous task is no longer shown as mine, even if an earlier report lists me.

### AC-04 — Consult on behalf of a Volunteer

- **Given** a Coordinator is assisting a Volunteer under US-110  
- **When** the Coordinator opens the selected Volunteer’s assignments  
- **Then** the selected Volunteer’s name stays visible and their current assignments are shown. The account menu still identifies the Coordinator. No report or Volunteer sign-in is required.

### AC-05 — Keep roles distinct

- **Given** a Coordinator does not hold the Volunteer role  
- **When** they consult the planning  
- **Then** they can assist a Volunteer but do not gain a personal Volunteer assignment view for themselves.

### AC-06 — Open the personal tab and retain the month

- **Given** I open **Planning** as a Volunteer  
- **When** the screen first loads  
- **Then** **Mijn planning** is selected for the current calendar month in Europe/Brussels. Switching between **Mijn planning** and **Volledige planning** preserves the selected month and year in both directions.

### AC-07 — Navigate personal assignments

- **Given** I am on **Mijn planning**  
- **When** I use the previous or next arrow, the month and year selector or **Vandaag**  
- **Then** I can browse past and future months or return to the current month. The initial position follows AC-14 using the selected Volunteer’s own assignments.
- **And** the personal view has no additional filters. Full-schedule filters never hide my personal assignments.

### AC-08 — Read the schedule without expanding activities

- **Given** I have assignments in the selected month  
- **When** I review **Mijn planning**  
- **Then** only my assignments appear, in chronological order, with a separate row for each task showing the date, time, activity and task. Expanding an activity reveals the other Volunteers and their tasks using US-603.

### AC-09 — Summarise distinct working days

- **Given** I select a month and year  
- **When** I review the personal summary  
- **Then** the summary uses US-203 to count distinct Belgian-local activity start dates. Two tasks on one date count as one working day. The summary shows the count and current maximum, including zero, or **Geen maandmaximum** when no limit exists.
- **And** the summary is informational. It displays no Coordinator validation warnings.

| Situation | Example |
| --- | --- |
| Below maximum | 3 dagen ingepland · Maandmaximum 5 dagen |
| Maximum reached | 5 dagen ingepland · Maandmaximum 5 dagen |
| Above maximum | 6 dagen ingepland · Maandmaximum 5 dagen |
| No maximum | 3 dagen ingepland · Geen maandmaximum |
| No assignments | 0 dagen ingepland · Maandmaximum 5 dagen |

### AC-10 — Recognise personal assignments in the full schedule

- **Given** I am assigned to an activity in **Volledige planning**  
- **When** I view it collapsed or expanded  
- **Then** the activity is highlighted even when collapsed. When expanded, my name is highlighted on each assigned task and labelled **(ik)**, for example **Jan Peeters (ik)**. Use a subtle background consistent with the design system and a textual cue so identification does not depend on colour.

### AC-11 — Show an empty month

- **Given** I have no assignments in the selected month  
- **When** I open **Mijn planning**  
- **Then** I see “Je bent deze maand niet ingepland.” Selecting **Bekijk volledige planning** opens **Volledige planning** for that same month.

### AC-12 — Identify the assisted Volunteer

- **Given** a Coordinator is assisting Jan Peeters under US-110  
- **When** the Coordinator switches between the two tabs  
- **Then** the personal tab reads **Planning van Jan Peeters**. The summary and highlights refer to Jan Peeters. The full schedule highlights his name without **(ik)**. The assistance banner and **Stoppen** action remain available.

### AC-13 — Keep the personal view read-only

- **Given** I am viewing the personal schedule  
- **When** I inspect the available actions  
- **Then** I cannot accept, decline, request a replacement, swap assignments or sign up for open positions from this view. Coordinator planning permissions remain unchanged.

### AC-14 — Position the month using personal assignments

- **Given** the selected month contains assignments for the Volunteer whose schedule is open  
- **When** I open the personal schedule, navigate to a month or select **Vandaag**  
- **Then** in the current Belgian month the list scrolls to the first assignment starting today, otherwise the next one this month. If all assignments started before today, it scrolls to the most recent one. In a past or future month it starts at the first assignment. Full-schedule filters have no effect.
- **And** the selected month never advances automatically. All earlier assignments remain accessible. An empty month follows AC-11.

### AC-15 — Open my schedule from my profile

- **Given** I am a Volunteer viewing **Mijn profiel**  
- **When** I select **Toewijzingen**  
- **Then** the shared Planning screen opens on **Mijn planning** for the month and year selected in my profile, or the current Belgian month if no month is selected. My personal tab remains read-only.

### AC-16 — Use the planning shortcuts during assistance

- **Given** a Coordinator is assisting Jan Peeters  
- **When** the Coordinator selects **Toewijzingen** or **Planning** in the assistance navigation  
- **Then** **Toewijzingen** opens **Planning van Jan Peeters** and **Planning** opens **Volledige planning** with Jan’s assignments highlighted. Both retain the selected month and year, defaulting to the current Belgian month if none is selected. Both remain read-only and preserve the identities and controls in AC-12.

### AC-17 — Show one shared detail section per occurrence

- **Given** I have two tasks in the same scheduled activity  
- **When** I inspect the collapsed group and then expand it  
- **Then** both task rows remain visible. A single control shows one **Taken en vrijwilligers** section below the last personal row with all tasks, assigned names and staffing. My name is highlighted on both assigned tasks. Collapsing hides only that section. The two tasks count as one working day.

### AC-18 — Expand separate occurrences independently

- **Given** I have tasks in two different activity occurrences on the same day  
- **When** I expand both groups and then collapse one  
- **Then** the other group stays expanded. Each group uses the identity of its scheduled activity, even if names or displayed intervals match. Both occurrences contribute one working day in total for that date.

## Related specifications

- **Business rules** — [BR-006, BR-008, BR-009, BR-010, BR-011, BR-013, BR-014](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)
- **Screens or wireframes** — [UX-604 — Mijn planning](https://docs.google.com/document/d/1RkTTdu4qFX7tSFL9IHfYNLe_GYiT7nfY/edit). Assisted access follows [UX-110](https://drive.google.com/open?id=1d91etLcItsDaJZZaI7QuoVNFumANF5No).
- **Related stories** — [US-110](https://drive.google.com/open?id=1bxP3SXnCcmym4h2PKWaiB57U0XvF1kHJ) · [US-203](https://drive.google.com/open?id=1LMXq7hXN6UHOR6T_f_2MCINkURxikLTP) · [US-501](https://drive.google.com/open?id=1ffu-b-3BE_J4-tNq-YgK86p9lIdSUDj1) · [US-502](https://drive.google.com/open?id=1T4om_vN438FuC55mRaGgct5lCmqoMG19) · [US-603](US-603-consult-the-full-current-planning.md)
- **Sources** — [Product vision §5](https://drive.google.com/open?id=1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc) · [Users and roles §4](https://drive.google.com/open?id=1wgVq3KZna7GKRd6B4_tfWxRuOIQYW4Ct) · [Domain model, ontology and taxonomy](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA) · [Domain glossary](https://drive.google.com/open?id=1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG)

## Open items

None.
