# Project questions

## Q-001 · Official logo and branding guidelines · Resolved

Source — Design system draft, sections 1 and 6. Which approved logo file and branding guidelines should the application use? The startup page uses the confirmed logo and the draft palette.

Decision — The project owner identified [Logo_WinkelWelkom.png.webp](specs/06%20UX%20requirements/Screen%20layouts/Logo_WinkelWelkom.png.webp) as the official application logo in their reply to Q-001.

Branding decision — In a follow-up to Q-001, the project owner confirmed that the [design system](specs/06%20UX%20requirements/01-design-system.md) is the only available branding reference. Where it leaves branding details open, the implementer may choose them using design judgment.

## Q-002 · Git remote · Resolved

Source — Local environment setup request. Which remote URL should be configured?

Decision — The project owner supplied [tompoppe/winkelwelkomapp](https://github.com/tompoppe/winkelwelkomapp) in their reply to Q-002. Following the request for a dedicated push key, this checkout fetches from `https://github.com/tompoppe/winkelwelkomapp.git` and pushes to `git@github.com:tompoppe/winkelwelkomapp.git` via SSH.
