# 02 — Application layout

[UX index](README.md) · [Navigation model](03-navigation-model.md) · [Wireframe gallery](Wireframes/README.md)

## Shell

The [base template](../../../src/templates/base.html) centres the page at a maximum of 1160 px. Body padding follows `clamp(12px, 3vw, 32px)`. The wrapping navy header has 12 px by 20 px padding, 10 px corners and 32 px below it. The logo and brand link to `/`. Signed-in users see their name on the right. Opening it reveals a 200 px right-aligned panel with Mijn account and Uitloggen.

| Context | Content placement | Example |
| --- | --- | --- |
| No request grants | Centred column up to 490 px wide with 6 vh vertical margins. Public form buttons span the column. | [Inloggen](Screen%20layouts/S01-login.md) |
| Granted access | A 220 px sidebar, 32 px gap and flexible main column. The account menu remains in the header. | [Overzicht](Screen%20layouts/S09-overview.md) |
| Assistance | A peach banner precedes the target heading, with Andere vrijwilliger kiezen and Stoppen. | [Assisted profile](Screen%20layouts/S29-assist.md) |
| Planning | Title and optional add action, applicable tabs, review controls, summary and occurrence disclosures. | [Coordinator view](Screen%20layouts/S35-planning.md) |

Main content starts with applicable notices, the initially hidden busy status and connection alert. Context or return links can precede the page heading. Overview cards use as many columns as fit at a minimum of 280 px, shrinking to the available width, with 16 px gaps. Profile tabs sit inside the panel. The calendar column is capped at 24 rem, followed by a 24 px gap and the limit panel. Date fields use auto-fitting 12 rem columns with 16 px gaps.

## Responsive rules

The [stylesheet](../../../src/static/landing.css) uses both viewport and container widths. For example, a profile can stack while the sidebar remains visible.

| Maximum viewport width | Change |
| --- | --- |
| 920 px | Coverage rows become bordered blocks with inline labels. Occupants get their own line. The header row stays accessible. |
| 740 px | The sidebar becomes an initially closed Menu above the content. Opening it reveals links in document flow. Header padding becomes 10 px, bottom margin 16 px, section padding 16 px and h1 size 1.75 rem. Buttons and action links generally fill the row. Tabs, calendar arrows, fold controls and review controls have their own sizing. |
| 576 px | Stack the availability assistance banner and stretch availability actions. |
| 560 px | Ready-screen actions span the available width. |
| 540 px | Planning titles use 1.35 rem, the add action 0.85 rem and planning tabs 0.9 rem. |

| Maximum container width | Change |
| --- | --- |
| 720 px | The staffing summary wraps into compact rows. At 721 px and above the checked overview has a dedicated warnings column. |
| 670 px | Stack the monthly limit below the centred calendar with an 8 px gap. Personal planning puts the activity first, then date, time and labelled tasks without repeating the interval. |
| 610 px | Report comparison labels span both columns above the previous and current values. |

The [desktop and mobile diagrams](Wireframes/README.md) illustrate these layouts with sample data. Long screens continue vertically.
