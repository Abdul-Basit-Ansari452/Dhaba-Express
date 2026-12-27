# Dhaba Express UI/UX specification

**Status:** Draft for approval. Business source: `spec.md` and instructor PDF pp. 46–59. Design authority: user's Modern Heritage Dhaba brief. Open gates: `clarifications.md` C-101 (web cook/report access), C-102 (web sessions), C-103 (report ranking). This document specifies presentation only; route names are proposed, not an approved API contract. No HTML/CSS/JS or assets have been implemented.

## Experience goal and scope

Present the instructor's one-dish ordering, own-order status, simulated kitchen processing, weather-based delivery estimate and report in a calm, premium English interface. Use authentic Pakistani food imagery and honest copy. “Express” is brand language, not a delivery guarantee. Do not claim real payment, live rider tracking, a table reservation, inventory availability, customer ratings or fabricated operating metrics (FR-003–FR-017; UI-001, UI-005; PDF pp. 47–48).

## Sitemap and information architecture

```text
Home (brand introduction and real menu preview) [FR-005, FR-017, UI-001]
├── Menu (all seeded/stored dishes; order entry) [FR-005, FR-006, FR-017]
├── Account
│   ├── Register [FR-003, FR-017]
│   └── Log in [FR-004, FR-017]
├── My orders (authenticated, own records only) [FR-007, BR-004, FR-017]
└── Operations (authenticated; visibility pending C-101)
    ├── Kitchen (process placed orders, show results/estimate) [FR-011, FR-012, FR-017]
    └── Report (actual totals/statuses, JSON generation) [FR-013, FR-017]
```

The home page is a presentation surface for existing menu and navigation, not a new business workflow. “Dashboard” is not a separate page: a small signed-in overview may appear at the top of My orders using that user's actual order records only; no new metrics. “Services” is not a standalone page: payment simulation and weather are explained contextually in Kitchen results. No booking, gallery, cart, tracking, checkout or admin page. Proposed routes for plan review: `/`, `/menu`, `/register`, `/login`, `/orders`, `/kitchen`, `/report`. The PDF p. 59 sketches `/menu` and `POST /orders`; exact HTTP route/redirect contracts await the technical plan (C-201).

## Page-level wireframes

Each line names visible function and its requirement. “Conditional” means no implementation until C-101/C-102 is decided.

### Home — public

```text
┌ Logo + tagline [UI-001] | Menu [FR-005] | Log in / Register [FR-003/004] ┐
│ Heritage hero photograph [UI-001, image-assets]                         │
│ Dhaba Express / Authentic Flavours. Express Experience.                 │
│ View menu [FR-005]                                                       │
├ Intro: order from the actual menu [FR-005/006]                            ┤
│ Dish preview: name, real Rs price, image if available [FR-005, UI-005]  │
│ View full menu [FR-005]                                                   │
└ Footer: brand, navigation, factual payment/weather note [FR-009/010] ┘
```

No invented opening hours, address, testimonials, claims of speed or counts. Dish preview reflects stored menu; missing image falls back to a styled text card (FR-005, UI-005).

### Menu — public viewing, authenticated ordering

```text
Heading: Menu [FR-005]
Dish cards: photo/fallback | dish name | Rs price | quantity 1–20 | Order [FR-005/006]
Inline order state: validation error OR saved order ID + total [FR-006, FR-015]
Signed-out state: Log in / Register to order [FR-003/004/014]
```

One dish per submission. No add-to-cart, modifiers or stock badges. Server validation is authoritative; numeric input can offer client hints, without bypassing BR-003. A submitted order is initially `placed` and must not be shown as already paid (BR-005).

### Register / Log in — public

```text
Brand panel / compact food image [UI-001]
Register: username | password (minimum 8) | Create account [FR-003, BR-001]
Log in: username | password | Log in [FR-004, BR-001]
Feedback: field guidance; generic credential failure; duplicate-name error [FR-003/004]
```

Use visible labels and password masking. Never echo password. Registration success may lead to My orders because CLI registration creates a current session, but the browser outcome is conditional on C-102. Do not specify password reset or social login (unsupported).

### My orders — authenticated

```text
Heading: My orders [FR-007, BR-004]
Personal list: order ID | dish | quantity | total Rs | saved status [FR-007]
Empty: “No orders yet.” + View menu [FR-005/006]
Optional top summary: count of this user's returned orders only [FR-007, UI-005]
```

No global order feed, live tracking timeline or fabricated ETA per order. Status labels use the stored values `placed`, `paid`, `cooked`, `delivered`, `failed` (BR-005). A status is a record, not a push update promise.

### Kitchen — conditional authenticated operations

```text
Heading: Kitchen [FR-011]
Context: processes all waiting placed orders; payment is simulated [FR-009/011]
Run kitchen [FR-011/012]  (state-changing form with CSRF protection)
Results: processed order ID/dish/status; today's 30/50-minute estimate [FR-010/011]
Empty: “No waiting orders.” [FR-011]
Failure: per-order failed status while other results remain visible [FR-012]
```

The action is global, not limited to the viewer's orders. Do not present it to users until C-101 access is approved. The delivery figure is an estimate for this processing run, not a rider tracker or guarantee (PDF pp. 47–48).

### Report — conditional authenticated operations

```text
Heading: Sales report [FR-013]
Actual values: orders | counts by status | delivered revenue Rs | best seller [FR-013]
Generate / refresh report (also saves JSON) [FR-013]
Empty: zero totals and “No delivered sales yet” when appropriate [FR-013]
```

No charts unless they visualize the actual four report values and their category meaning; no fabricated trends or periods. Best-seller label/definition awaits C-103. Do not expose global sales data until C-101 is decided.

## Navigation and reusable components

Header: logo/title, primary links for eligible pages, account action; mobile disclosure menu with visible expanded state and keyboard support. Footer: brand/tagline, repeated navigation and factual attribution if imagery or weather attribution requires it. Components: `SiteHeader`, `SiteFooter`, `PageHeading`, `DishCard`, `FormField`, `StatusBadge`, `Notice`, `EmptyState`, `ResultSummary`, `ConfirmingActionButton` (a loading label, not an extra confirmation step). Each component only renders underlying FR-005/006/007/010/011/013/017 data or UI-001–UI-005 presentation. Navigation hides unauthorized destinations but the server must enforce access too (C-101/C-102).

Lucide icons are decorative/supporting cues: menu, user, receipt, chef hat, chart, warning, check, arrow. Pair every icon-only control with an accessible name. Icons cannot substitute for text status. Load an approved local SVG/icon subset or package in the later plan; avoid remote runtime dependency and respect the icon license (User).

## Interaction and state rules

| Context | State and response | Requirements |
| --- | --- | --- |
| Menu/account/order forms | Idle with labels/help; submit disables only duplicate submission while request is pending; success shows persisted result; validation shows text beside field and summary; input values except passwords may be retained. | FR-003–FR-006, FR-015, UI-002 |
| Kitchen run | Pending state says “Processing orders…”; result lists each processed status and estimate; a payment failure is shown as `failed` for that order. Do not animate a fake progress percentage. | FR-009–FR-012, UI-005 |
| Weather fallback | If weather is unavailable, show the normal 30-minute estimate without pretending the weather was observed; log warning server-side. | FR-010, BR-008 |
| My orders/report | Empty states state factual absence; no placeholder customer orders or sales figures. | FR-007, FR-013, UI-005 |
| Authentication | Signed-out protected action leads to login guidance; wrong name/password gets the same generic message; exact persistence/redirects await C-102. | FR-004, FR-014, C-102 |
| Unexpected error | Plain English error, no stack trace or secret; preserve data already saved and offer valid navigation. | FR-015, NFR-006 |

Micro-interactions: short color/shadow transitions on hover/focus, button press state, menu disclosure and notice appearance. No autoplay video, parallax or motion essential to understanding. Honor `prefers-reduced-motion: reduce` (UI-002/003).

## Responsive and accessible behavior

Use the breakpoints and tokens in [design-system.md](design-system.md). On mobile, one-column hero/cards and full-width form controls; on tablet, two-column cards; on desktop, wider hero and two-to-four-column menu grid depending on available width. Header collapses to an accessible disclosure on narrow screens. Tables such as order/report data must remain readable through stacked labeled rows or horizontal scrolling with clear headers, never clipped. Target WCAG 2.2 AA: semantic landmarks, one `h1` per page, logical headings, visible focus, full keyboard operation, labels, descriptive errors, status announcements via appropriate live region, 4.5:1 normal-text and 3:1 large-text/non-text contrast, 24×24 CSS-pixel minimum target or adequate spacing, no color-only meaning. Screen readers should receive status text and images' meaningful alt text (UI-002/003; User).

## Measurable UI acceptance criteria

| ID | Given / When / Then | Requirement mapping |
| --- | --- | --- |
| UX-AC-001 | **Given** a fresh menu, **when** Home/Menu render, **then** only persisted dishes and prices appear and each order control selects one dish and quantity 1–20. | FR-005/006, BR-003, UI-005 |
| UX-AC-002 | **Given** invalid dish/quantity or account input, **when** submitted, **then** server validation prevents invalid persistence and shows labeled, perceivable feedback without echoing passwords. | FR-003/006/015, UI-002 |
| UX-AC-003 | **Given** two users, **when** one opens My orders, **then** only that user's records and saved statuses are displayed; signed-out access is denied. | FR-007, BR-004, FR-017 |
| UX-AC-004 | **Given** authorized Kitchen access under C-101, **when** processing completes, **then** actual per-order outcomes and 30/50-minute estimate appear, including isolated failures and an honest no-waiting state. | FR-010–FR-012, UI-005 |
| UX-AC-005 | **Given** authorized Report access under C-101, **when** generated, **then** actual orders, status counts, delivered revenue and approved best-seller rule appear, including zero-sales state; JSON save occurs. | FR-013, UI-005, C-103 |
| UX-AC-006 | **Given** 320, 768 and 1440 CSS-pixel viewports, **when** every approved page is inspected, **then** primary content and controls are readable and operable without horizontal page overflow or clipped text. | UI-002/003 |
| UX-AC-007 | **Given** keyboard-only use and reduced-motion preference, **when** a user navigates and submits every approved flow, **then** focus remains visible/logical, feedback is perceivable, and essential meaning is available without animation. | UI-002/003/004 |
| UX-AC-008 | **Given** disabled JavaScript or missing optional food imagery, **when** pages load, **then** core forms/navigation remain usable and dish data remain visible. | UI-004/005 |

## Approval dependencies

Approve this visual/sitemap direction together with C-101/C-102/C-103 before finalizing routes and protected pages. The technical plan must define exact route methods, session/CSRF implementation, and test strategy. No mock restaurant data or front-end implementation is authorized by this draft.
