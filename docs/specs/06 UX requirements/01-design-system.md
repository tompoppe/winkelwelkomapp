# 01 — Design system

[UX index](README.md) · [Application layout](02-application-layout.md) · [Screen layouts](Screen%20layouts/README.md)

[landing.css](../../../src/static/landing.css) defines the application styles over local Bootstrap 5.3.9. [base.html](../../../src/templates/base.html) loads both in that order. The [approved logo](Screen%20layouts/Logo_WinkelWelkom.png.webp) appears as a 54 px wide image with the alternative text “Sociale kruidenier” beside Winkel Welkom. See [Q-001](../../questions.md).

## Colour and meaning

| Use | Foreground | Surface or treatment |
| --- | --- | --- |
| Body and panels | `#17233b` | Cream `#fef5e8` canvas, white panels, `#d8ccbf` rules |
| Header, primary actions, selected tabs | White | Navy `#103b8b` |
| Headings, links, active navigation | Navy | Peach `#fdd4a2` for current navigation, assistance and personal highlights |
| Help and entry | `#4b5365` help | White controls with `#727989` border |
| Confirmation | `#17664b` | Mint `#e0f5eb` |
| Error or destructive action | `#a52828` | Alert on `#fff0ef`, destructive button in solid red with white text |
| Shortfall or exceeded limit | `#794600` | `#fff0cb` with count or explanation |
| Warning count | `#754000` | `#ffebc5` for active issues, muted `#48566e` for zero |
| Monthly limit, selected candidate, scope note | Navy emphasis | `#edf4ff` |

## Type and spacing

The local Nunito Sans variable font supports weights 200–1000 with a sans-serif fallback. Body text is 16 px with 1.5 line height. Page headings use 2 rem at weight 800 and a 20 px bottom margin. Section headings use 1.375 rem at 800. The brand is 1.25 rem at 800. Labels and legends are 1 rem at 700. Help text is 0.925 rem. See [layout breakpoints](02-application-layout.md) for compact headings.

Panels have a 1 px rule, 10 px corners and 20 px padding. Planning reviews and occurrence cards use 16 px padding. Action groups wrap with 6 px row and 20 px column gaps and 8 px block margins. Text fields and selects fill their column with 10 px padding, 8 px corners and margins of 5 px above and 16 px below. Standard buttons use 11 px by 20 px padding and 10 px corners.

## Components and accessibility

- **Actions.** Primary buttons and primary links have white bold text. Secondary buttons have a navy outline on white. Standard links, buttons and disclosure summaries have a 44 px minimum height. Checkboxes and candidate radios are 20 px inside their labels. Busy or disabled buttons use 60% opacity.
- **Navigation.** The current sidebar link has a 5 px inset navy bar and peach fill. Current profile and planning tabs use solid navy. Links carry `aria-current`. The Menu button exposes its controlled list and expansion state.
- **Calendar.** Seven columns run Monday to Sunday. Buttons have date labels, `aria-pressed` for selection and `aria-current="date"` for today. Selected dates use a navy fill and underline. Historical availability has a dashed treatment. The legend distinguishes Beschikbaar, Niet beschikbaar and Verleden. Read-only task checkboxes retain native appearance in forced colours.
- **Planning.** Native details and summary elements expose occurrences and warning groups. Count text, open places, named cues and warning labels convey meaning alongside colour. Coverage tables retain header associations and expose inline labels when stacked.
- **Focus and feedback.** The visible focus style combines a 3 px white outline with a 6 px navy shadow. Use the existing field labels, group legends, live status regions and alert text described in [interaction patterns](04-interaction-patterns.md). These are implemented behaviours. Conformance has not been audited.
