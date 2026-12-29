# Epic 2 · Winkel Welkom — UX index

[Implemented two-tab profile with desktop and mobile examples](../../ux/profile/README.md)

**Scope:** Volunteer management (US-201, US-202 and US-203). These are delta specifications: extend the Epic 1 application instead of implementing another profile or separate coordinator workflow.

**Baseline:** [Repository main at cb5e765](https://github.com/tompoppe/winkelwelkomapp/commit/cb5e7651ea593acbbfbfccdea7dfeb69ef53ade1), reviewed 23 December 2026. Source inspection only; not a claim of passing live UI tests. Where the source and current Drive specs differ, the current user stories and business rules govern. See [Epic 1 UX index](https://drive.google.com/open?id=1EK3uqAU-GP5Vn0u9EJh6AmeP8bGlfyZ-) and [Design system](https://drive.google.com/open?id=1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9).

## Screen layouts and wireframes

| Reference | Screen | Desktop | Mobile |
| --- | --- | --- | --- |
| [UX-201](https://docs.google.com/document/d/1nrnBh8SaY4924JftG4IkDbtt6dch5Q4m/edit?usp=drivesdk&ouid=116132984894844860500&rtpof=true&sd=true) · [US-201](https://drive.google.com/open?id=1P7QxKVV_ZFeasP_2pAquHUNcq86vHOKg) | Inzetbaar voor | [Desktop](https://drive.google.com/file/d/14n01wrv1cu0gfxSTNiT0XU_AXc3F8MuG/view?usp=drivesdk) | [Mobile](https://drive.google.com/file/d/1-e5eJO6BQZpxWK3ue_0ljHojYK3fXBPg/view?usp=drivesdk) |
| [UX-202](https://docs.google.com/document/d/1OIePWW8Vq4adPHhWnA9Lc9be-XD3h5pv/edit?usp=drivesdk&ouid=116132984894844860500&rtpof=true&sd=true) · [US-202](https://drive.google.com/open?id=1ObXkmkRKhMI8xjl1lswy3YnY99gMW8TN) | Maximum per maand | [Desktop](https://drive.google.com/file/d/1596SglF_rc4h7wwR6EX9YlFHpL2gGbrj/view?usp=drivesdk) | [Mobile](https://drive.google.com/file/d/1-VEXCrbcFn_ggAE258QJoCSMeBglqdDf/view?usp=drivesdk) |
| [UX-203](https://docs.google.com/document/d/17s4TVSXKV6LqLks5a77Pv-oPEESuTPT2/edit?usp=drivesdk&ouid=116132984894844860500&rtpof=true&sd=true) · [US-203](https://drive.google.com/open?id=1LMXq7hXN6UHOR6T_f_2MCINkURxikLTP) | Maandelijkse inzet | [Desktop](https://drive.google.com/file/d/1R-Fl4SyNT3xBYgdGfu2Ko2xj_hhRjv9g/view?usp=drivesdk) | [Mobile](https://drive.google.com/file/d/1GEuYDkSC2rclvhzL6U2DBfMa4AJuYyKD/view?usp=drivesdk) |

All mockups are illustrative, not screenshots of a running app. They show fictional names, tasks and values, use a text brand stand-in and retain the existing app design; implementation must retain its approved logo, font, shell and components. Suggested new labels and confirmation copy are UX proposals. Desktop JPGs: 1740 × 1215; mobile JPGs: 585 × 1215.

## Implementation handover

| Story | Status from source inspection | Reuse | Remaining UX work |
| --- | --- | --- | --- |
| US-201 | Largely implemented | Existing task selection, save, assistance and profile display | Preserve retired/removed eligibility references in storage without displaying them; update only current task selections; handle stale/configuration failures; regression checks |
| US-202 | Partly implemented | Month input, numeric limit, save/delete logic, zero vs absent values, recorded list | Load and persist the selected period, explicit removal, safe state and permission handling |
| US-203 | New comparison; existing foundations | Profile/directory, limit display, assignment models and read-only assignment views | Period selection, count and difference, state feedback and comparison-specific access |
 
### Existing Epic 1 components to retain

- Shared app shell, current design system, approved logo, role-based navigation and Menu.
- Mijn profiel and Gebruikers zoeken; profile fields and existing read-only return/filter.
- Volunteer assistance banner, target isolation, account menu and stop/switch behaviour.
- Existing permission checks, form validation, dirty-form warning, success messages and error/access feedback.

Do not re-create already implemented functions or add a new main navigation group. Validate existing code against the desired behaviours in the new UX documents before implementing only the gaps.

### Existing-spec alignment

The current US-107 specification grants any signed-in user read-only access to non-anonymised profiles, including retained profiles after role removal. The reviewed source still restricts some profile links/access to current Volunteers and a directory grant. Reconcile this as an Epic 1 regression task; UX-203 does not make the assignment comparison available to Administrator-only accounts and never permits editing merely because another profile can be viewed.

### Integration dependencies

- Epic 3: activity changes/deletion and copied task definitions.
- Epic 5: operational assignment management and validation. US-203 can be tested against existing assignment models and fixtures now; full integration follows actual activity/assignment flows.
- Epic 4: availability dates are separate from monthly maximum and remaining capacity.

## Files

[Screen layouts folder](https://drive.google.com/drive/folders/1-ZAIPnYOvc9TYn71yuJmHZWIwLPpLA28) · [Wireframes folder](https://drive.google.com/drive/folders/1nTZr4_OAVReB4mE9Gqgfm3zzGphgiRmt) · [Epic 2 user stories](https://drive.google.com/drive/folders/1mVAzgehDTzhS1-2RU-SL_4ItqHVzyfMl)
