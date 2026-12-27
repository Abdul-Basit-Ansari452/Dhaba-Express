# Dhaba Express design system

**Status:** Draft design tokens for approval. Applies to UI-001–UI-005 and FR-017. This is a specification, not CSS implementation. Visual theme: **Modern Heritage Dhaba**. Brand: **Dhaba Express**. Tagline: **Authentic Flavours. Express Experience.** Do not use the tagline to promise a delivery time.

## Color and use

| Token | Value | Intended use |
| --- | --- | --- |
| Primary | `#182820` | Header, dark panels, primary text/button surfaces |
| Background | `#F8F4EB` | Page canvas |
| Accent | `#D96C32` | Decorative emphasis, selected accents, button surface with dark text only after contrast check |
| Secondary accent | `#D4A64A` | Rules, highlights, decorative marks |
| Text | `#222222` | Body copy |
| Surface | `#FFFFFF` | Cards/forms (design-derived neutral) |
| Muted text | `#4A554E` | Secondary copy; verify contrast on surface/background |
| Border | `#D8D4C9` | Form/card boundaries |
| Error | `#8A2525` | Error text/icon; pair with words |
| Success | `#205C3A` | Success text/icon; pair with words |

White on primary and primary/text on background are the default high-contrast pairs. Do not assume white on orange or gold passes AA for normal text; use dark text or a darker verified variant. Before implementation, calculate all foreground/background contrast pairs and record checks for 4.5:1 body text, 3:1 large text and UI boundaries, including hover/focus/disabled states. Status badges use text labels plus shape/icon, not color alone (UI-002, BR-005).

## Typography

Heading family: **Playfair Display**, with a serif fallback. Body/UI family: **Inter**, with system sans fallback. Self-host font files later only with documented licensing; avoid remote runtime dependence. Proposed scale, in `rem`: display 3.5 desktop / 2.5 mobile; H1 2.75 / 2; H2 2 / 1.625; H3 1.375 / 1.25; body-large 1.125; body 1; small 0.875. Body line-height 1.5–1.65, headings 1.1–1.25. Never rely on all-caps or letter spacing for legibility. Prices and statuses use body/UI font so numbers scan clearly (FR-005, FR-007, FR-013, UI-003).

## Layout, spacing and shape

Base spacing unit 4 px; preferred steps 4, 8, 12, 16, 24, 32, 48, 64, 96 px. Container max width 1200 px, with 16 px mobile and 24–40 px wider side gutters. Section spacing 48 mobile / 80–96 desktop. Card padding 20–32 px. Proposed radii: controls 10 px, cards 16 px, feature images 20 px, pill labels 999 px. Use subtle elevation only on raised cards; no decorative shadow that obscures focus. Maintain 24 px minimum separation between unrelated action groups and 44 px preferred touch control height (UI-002/003).

Breakpoints are design targets, not device labels: small up to 639 px (single column), medium 640–1023 px (two-column content), large from 1024 px (expanded navigation, multi-column menu). At 320 px the UI must remain usable; at 768 px and 1440 px it must remain balanced. Images may crop with `object-fit`, but food must remain recognizable and meaningful content must not be embedded only in pixels.

## Components and interaction tokens

| Component | Visual rule | Function mapping |
| --- | --- | --- |
| Header/nav | Primary background, readable links, visible active state; mobile disclosure with label and expanded state | FR-005, FR-003/004, FR-007, conditional FR-011/013 |
| Primary button | Clear action verb, high contrast, 44 px preferred height, visible focus ring | FR-003/004/006/011/013 |
| Secondary link/button | Outlined or text treatment with recognizable affordance | Navigation to FR-005/007 |
| Dish card | One image/fallback, name, real price, single-dish order action | FR-005/006, UI-005 |
| Form field | Persistent label, helpful constraint text, error text tied to input, no placeholder-only label | FR-003/004/006, UI-002 |
| Status badge | Exact status word plus visual treatment | FR-007/011, BR-005 |
| Notice | Success/error/warning with icon plus text; live announcement where appropriate | FR-015, UI-002 |
| Data summary | Actual report/order values and clear labels; no fabricated trend | FR-007/013, UI-005 |

Use Lucide icons sparingly, at 16–24 px; decorative icons have empty alternative text/are hidden from assistive technology, functional icon buttons have accessible names. Avoid icon-only navigation where a text label fits. All transitions 120–200 ms and non-essential; under `prefers-reduced-motion: reduce`, remove motion and preserve immediate state changes. Hover is supplemental; focus and touch states carry the same information (UI-002/003).

## Imagery and writing

Use locally served optimized WebP food photography for the documented dishes, with warm natural light, authentic Pakistani plating, restrained props and no misleading menu item. See [image-assets.md](image-assets.md). Tone: direct, warm and precise. Examples: “View menu,” “Place order,” “My orders,” “Process waiting orders,” “Generate report.” Describe payment as simulated wherever confusion with a real charge is possible. Use “Estimated delivery time” for weather output, never “Guaranteed arrival” (FR-009/010, UI-001/005).
