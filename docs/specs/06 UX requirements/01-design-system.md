# Design system

**Status:** Illustrative draft for discussion; not an approved requirement.

**Visual reference:** [Winkel Welkom public website](https://www.winkelwelkom.be/home/) — homepage inspected on 16 December 2026. Brand colours, typography and shape language below are taken from the rendered website and its computed styles. Application-specific tokens and components are proposals, not an official brand guide.

Based on the Product vision, Users and roles examples, Domain glossary and Localization requirements in sections 01, 02, 03 and 07.

## 1. Design principles

- The application should be recognisably part of Winkel Welkom: a warm cream canvas, deep blue navigation and headings, peach accents, coral highlights, rounded surfaces and friendly typography.
- Design for everyday use by non-technical volunteers and coordinators. Prioritise legibility, predictable interactions and clear planning exceptions over decoration.
- Adapt the organisation's public website style to an operational web application rather than copying the homepage's promotional content or public navigation.
- Use the existing Winkel Welkom logo in the application header, subject to approval of the official logo asset. Preserve its proportions and colours; use an accessible text alternative.
- Use consistent, reusable components and a clearly visible primary action for each task.

## 2. Visual foundations

### 2.1 Brand colours

These values were observed in the computed styles of the public homepage.

| Token | Value | Source / application usage |
| --- | --- | --- |
| Brand primary / navy blue | #103B8B | Website navigation bar, headings and blue information card; use for application header, primary actions, links and headings |
| Brand canvas / warm cream | #FEF5E8 | Website page background; use as the application canvas |
| Brand secondary / peach | #FDD4A2 | Website information panel; use for contextual highlights, selected navigation backgrounds and informative panels |
| Brand accent / coral | #EA6D6A | Website action tiles; use sparingly for emphasis and decorative accents, not as the default background for controls with white body-size text |
| White | #FFFFFF | Website navigation text and light surfaces; use for working surfaces and text on navy backgrounds |

### 2.2 Application colour tokens

These are proposed extensions to the observed palette for planning screens, tables, forms and accessible feedback. Do not equate the brand's coral accent with an error state.

| Token | Proposed value | Usage |
| --- | --- | --- |
| Primary | #103B8B | Primary buttons, selected navigation, active controls and links |
| On primary | #FFFFFF | Text and icons on navy |
| Canvas | #FEF5E8 | Page background |
| Surface | #FFFFFF | Main cards, tables, dialogs and form surfaces |
| Text | #17233B | Dark ink for body text and data |
| Heading | #103B8B | Page and section headings |
| Muted text | #4B5365 | Secondary labels and explanatory text |
| Highlight | #FDD4A2 | Contextual information and selected navigation; pair with navy text |
| Brand accent | #EA6D6A | Limited coral emphasis; pair with dark ink on labelled accents |
| Subtle border | #D8CCBF | Decorative panel and table dividers |
| Control border | #727989 | Input boundaries where contrast is required |
| Success | #17664B | Text and icons for completed staffing or saved confirmation; pale green background as needed |
| Warning | #8A4B08 | Text for uncovered staffing or review needed; peach/pale amber background |
| Error | #A52828 | Invalid input, blocking error or destructive action; pale red background, or white text on dark red |
| Focus | #103B8B | Visible focus outline on light surfaces; white or contrasting two-tone outline on navy |

### 2.3 Typography

The homepage uses **Nunito Sans** for navigation, headings, cards and body text, and **Damion** script for an expressive accent in the main heading. Observed examples include 16 px / 400 navigation, 35 px / 800 main headings, 20 px / 800 section headings, 21 px / 700 action-tile headings and 14 px / 300 body copy.

Adapt the typography for accessible, data-heavy application use:

| Token | Proposed application value | Usage |
| --- | --- | --- |
| Primary typeface | Nunito Sans, Arial, sans-serif | All functional text, forms, data tables, buttons and navigation |
| Accent typeface | Damion, cursive | Optional short brand accent on a welcome screen only; never use for operational labels, dates, instructions or data |
| Page heading | 32 px / 800 | Main screen title |
| Section heading | 22 px / 800 | Major section or panel |
| Subheading | 18–20 px / 700 | Subsections, summary cards |
| Body / form labels | 16 px / 400–600 | Standard application text; increase size where needed |
| Secondary text | 14 px / 400 | Hints and secondary details, with adequate contrast |
| Navigation | 16 px / 400–700 | Menu items; selected item uses stronger weight |
| Line height | 1.4–1.5 for general text | Comfortable reading; allow wrapping and zoom |

Use tabular numerals for coverage counts, dates and times where supported. Do not inherit the public website's lighter 300-weight body text or 14 px default for primary application content.

### 2.4 Shape, spacing and visual composition

| Token | Proposed application value | Usage |
| --- | --- | --- |
| Corner radius | 10 px | Match the observed rounded website navigation bar and cards; use for panels, cards and buttons |
| Spacing scale | 4 / 8 / 12 / 16 / 24 / 32 px | Consistent spacing; use larger gaps between major regions |
| Card padding | 20–24 px | Inspired by the website's comfortably padded information cards |
| Control size | 44 px preferred | Comfortable touch and pointer use |
| Elevation | Flat surfaces, light borders; minimal shadow | Match the website's simple, clearly separated colour blocks |
| Icons | Simple, consistent outline or solid pictograms | Accompany visible functional labels; use a single coherent icon family |

### 2.5 Application shell styling

The public homepage uses a centred layout, a deep navy horizontal navigation band with rounded corners, the circular Winkel Welkom logo, a cream background and a grid of rounded coloured panels.

Apply this visual language to the app:

- **Header:** a rounded navy brand bar with the approved logo at the left and the account/profile control at the right. Use white text and accessible focus treatments.
- **Navigation:** retain the role-based desktop sidebar and mobile menu defined in [02-application-layout-example.md](02-application-layout-example.md). Style the desktop sidebar with light/cream surfaces, navy text and a peach selected item with a clear active indicator. The mobile menu uses the same brand colours. Do not reuse the public site's marketing menu labels.
- **Main content:** warm cream page canvas, white work surfaces, navy headings and appropriately padded rounded panels. Use responsive grids for meaningful summary cards, not the homepage's promotional tiles.
- **Planning tables:** give dense data enough space on large screens; keep table surfaces white, borders subtle and headings/readable data high contrast. Use green, amber and red only for semantic feedback with accompanying text.
- **Buttons:** navy primary actions; white or cream secondary actions with navy text/border. Reserve coral for limited emphasis and use dark text when it carries meaning.

The public site uses a centred content width of approximately 1140 px at the inspected desktop viewport. This is a visual reference, not a hard maximum for the application: monthly planning may require wider content on large screens. Retain the application-specific responsive layout and navigation specification.

## 3. Reusable components

| Component | Purpose | Variants / states | Rules |
| --- | --- | --- | --- |
| Brand header | Identify the application and account | Desktop / mobile | Rounded navy bar; logo and profile controls; white text |
| Navigation item | Navigate between authorised destinations | Default, active, focus, disabled | Navy text; peach selected background plus explicit active indicator; no marketing menu |
| Button | Initiate actions | Primary, secondary, destructive, disabled, busy | Navy primary with white text, navy outlined secondary; dark red destructive; one dominant action per task |
| Input / select | Capture form data | Default, focus, invalid, disabled | White surface, readable control border, persistent label, inline error and visible focus |
| Table | Planning and management lists | Loading, populated, empty, error | White surface, navy headings, row dividers, sortable columns where useful; mobile alternative |
| Calendar / date list | Select period or session | Available, unavailable, not registered | Use text labels and keyboard-operable controls; navy selection, not colour alone |
| Status badge | Show coverage or schedule state | Volledig, Tekort, Concept, Gepubliceerd | Use semantic feedback colours with readable text; navy/neutral for ordinary states |
| Notice | Provide action feedback | Information, warning, error, success | Peach/navy informational panel or semantic colours; state the problem and next step |
| Dialog | Confirm significant change | Confirm, cancel, busy | White rounded panel; appropriate navy or destructive action; keyboard focus contained and restored |
| Summary card | Show actionable planning totals | Normal, alert | White or peach panel with navy heading; warning treatment for shortages; label and counts with useful drill-down |

## 4. Content and localization

Specifications use English; UI copy uses Dutch (Belgium) per the glossary and localization requirements. Show dates as dd/MM/yyyy, times as HH:mm, week starts Monday, time zone Europe/Brussels and decimal comma. Use clear labels such as “Beschikbaarheid”, “Planning”, “Vereiste bezetting” and “Taakvoorkeur”. Use short action verbs (“Opslaan”, “Annuleren”, “Publiceren”). Keep draft/confirmed wording explicit. Proposed new terminology must be reviewed against the glossary rather than silently redefining domain concepts.

## 5. Accessibility and consistency

Proposed target: WCAG 2.2 AA. Use text/background contrasts of at least 4.5:1 for ordinary text and 3:1 for large text and relevant non-text controls. Check actual component combinations, not just individual tokens.

Examples calculated from the proposed colour combinations:

| Foreground / background | Approximate contrast | Application guidance |
| --- | --- | --- |
| White on navy | 10.39:1 | Suitable for header and primary buttons |
| Navy on cream | 9.62:1 | Suitable for headings and links |
| Navy on peach | 7.48:1 | Suitable for selected navigation and information panels |
| White on coral | 3.05:1 | Insufficient for normal-size text; do not copy this website tile treatment for ordinary application controls |
| Dark ink (#17233B) on coral | 5.14:1 | Suitable for normal-size text on coral accents |

Verify focus visibility, semantic headings, table headings, input labels, error announcements and keyboard operation. Do not rely on icons, colour or hover-only hints. At 200% zoom, content should remain usable; dense planning tables have an equivalent list view or their own scroll region. Reuse shared components rather than creating screen-specific variants unnecessarily.

## 6. Open decisions and acceptance checks

- Confirm the official logo asset, approval to use it in the application, and any organisational branding guidelines beyond the observed website.
- Validate the proposed navy/cream/peach/coral theme and Nunito Sans with representative volunteers. Verify the optional Damion use is limited to brand accents.
- Ensure all screens use consistent buttons, controls, status words, spacing and 10 px corner radii; inspect desktop and mobile layouts.
- Verify accessible colour combinations in all states, including focus and disabled controls; shortages remain identifiable in grayscale.
- Verify keyboard users can complete availability registration and planning review.
- Confirm accessibility and supported device targets in section 07.
- Align any application-layout mockups still using the earlier green example palette with this revised design system before using them as implementation references.
