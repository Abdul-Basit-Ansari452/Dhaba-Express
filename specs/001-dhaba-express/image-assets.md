# Dhaba Express image asset specification

**Status:** Five original image compositions and five responsive variants were generated and stored locally on 2026-12-26. The rest of this document is the original asset brief. Image choice cannot create a menu item or claim absent from the database (FR-005, UI-005; PDF p. 53).

**Local icon addition (2026-12-27):** `static/icons/menu.svg` is a local Lucide menu icon used beside the mobile navigation label. [Source](https://github.com/lucide-icons/lucide/blob/main/icons/menu.svg); [ISC license](https://github.com/lucide-icons/lucide/blob/main/LICENSE). The license notice is stored at `static/icons/LICENSE-lucide.txt`. The icon is decorative; the word “Menu” supplies the accessible name. Local Inter and Playfair Display font files remain unavailable in this workspace; CSS uses system fallbacks.

## Visual brief

Use original generated or properly licensed photography of the four supported dishes: chai, naan, karahi and biryani (`dhaba/database.py`; PDF pp. 47, 53). Direction: authentic Pakistani dhaba food, natural warm light, rich texture, dark green/cream/terracotta surroundings, modest props, genuine-looking portions. Avoid brand logos, people whose likeness/permission is unclear, watermarks, readable fake menu text, or additional pictured dishes presented as orderable. Photography illustrates the menu; dish name, price and availability always come from stored data.

## Planned local asset manifest

| Asset role | Proposed local filename | Composition and use | Alt text rule | Requirement |
| --- | --- | --- | --- | --- |
| Hero | `hero-dhaba-table.webp` | Wide 16:9 table scene featuring only supported dishes; leave calm negative space for live HTML heading. | If purely decorative and adjacent heading names the brand, `alt=""`; otherwise describe visible food, not promotional claims. | UI-001, FR-005 |
| Menu chai | `dish-chai.webp` | One clear cup of Pakistani chai, 4:3 crop. | “Cup of chai” | FR-005, UI-005 |
| Menu naan | `dish-naan.webp` | Naan on simple serving plate, 4:3 crop. | “Naan on a plate” | FR-005, UI-005 |
| Menu karahi | `dish-karahi.webp` | Karahi in pan with recognizable serving, 4:3 crop. | “Karahi served in a pan” | FR-005, UI-005 |
| Menu biryani | `dish-biryani.webp` | Biryani rice dish in a serving bowl/plate, 4:3 crop. | “Biryani served on a plate” | FR-005, UI-005 |

No separate generic service, kitchen, report, owner or dashboard illustration is required. Those pages should prioritize live data and clear text. A subtle crop of the hero may be reused as an account-panel decorative image; avoid redundant downloads. If real menu gains another dish through existing data, use a text-only card until an approved, correctly identified photo exists. Never show a wrong dish photo with a real name/price.

## Technical delivery requirements

- Store final files under a project-local static image directory chosen by the technical plan, for example `static/images/`; no hotlinked runtime URLs (User).
- Deliver WebP with descriptive lowercase filenames; strip unnecessary metadata. Keep originals/source references outside runtime assets as appropriate for provenance review.
- Target hero 1600 px and 960 px widths, menu images 720 px and 360 px widths, with `srcset`/`sizes` matched to layout; exact export sizes can be adjusted after visual inspection.
- Set width and height attributes to reserve space, lazy-load below-the-fold dish images, and prioritize the hero only if it is actually above the fold. Use an appropriate quality/size balance verified visually; initial target is hero under 250 KB per variant and dish card under 120 KB per variant, not a reason to accept visible artifacts.
- Provide a CSS/text fallback so missing imagery never hides dish data or controls (UI-004/005).
- Alt text identifies meaningful food; decorative imagery uses empty alt. Do not put essential text inside images (UI-002).
- Check crops at 320, 768 and 1440 CSS-pixel layouts so food remains recognizable and overlay text retains contrast (UI-003).

## Source and license register

The source register below identifies each generated composition. Each `-small.webp` is a second export of the same source PNG. The images are illustrative generated food photography, not documentary photographs of an actual restaurant. No third-party photograph or attribution was used. Project use remains subject to the image-generation service's terms; no separate license certificate was supplied by the tool.

| Final file | Source or generator/job ID | Creator/owner | License or usage permission | Attribution requirement | Transformation/export | Verified by/date |
| --- | --- | --- | --- | --- | --- | --- |
| `hero-dhaba-table.webp`, `hero-dhaba-table-small.webp` | OpenAI built-in imagegen `exec-e02261c2-d4a9-450b-8035-124ed18a7050` | Original generated composition | User-directed generated output; service terms apply | None supplied by generator | PNG to 1600/960 px WebP, quality 78, metadata omitted | Codex / 2026-12-26 |
| `dish-chai.webp`, `dish-chai-small.webp` | OpenAI built-in imagegen `exec-89c9303e-b0e7-465b-91ba-2ab34b4397d0` | Original generated composition | Same | None supplied by generator | PNG to 720/360 px WebP, quality 78, metadata omitted | Codex / 2026-12-26 |
| `dish-naan.webp`, `dish-naan-small.webp` | OpenAI built-in imagegen `exec-d40ed4b4-a41d-4d14-923c-63a1e19910b7` | Original generated composition | Same | None supplied by generator | PNG to 720/360 px WebP, quality 78, metadata omitted | Codex / 2026-12-26 |
| `dish-karahi.webp`, `dish-karahi-small.webp` | OpenAI built-in imagegen `exec-ae370972-1f8a-4de4-a675-684200f880b2` | Original generated composition | Same | None supplied by generator | PNG to 720/360 px WebP, quality 78, metadata omitted | Codex / 2026-12-26 |
| `dish-biryani.webp`, `dish-biryani-small.webp` | OpenAI built-in imagegen `exec-13006f53-9415-4dfa-9160-06a3b49b067b` | Original generated composition | Same | None supplied by generator | PNG to 720/360 px WebP, quality 78, metadata omitted | Codex / 2026-12-26 |

For third-party photos, record the exact source page, author, license version and required credit; archive evidence that the chosen use is permitted. For original generated images, record the generating service/job, generation date, usage terms and any editing. Do not label generated images as documentary photographs of the actual restaurant. Font files and Lucide icons also require license verification in the technical plan; they are not food-image assets.

## Acceptance checks

| ID | Given / When / Then | Mapping |
| --- | --- | --- |
| IMG-AC-001 | **Given** the final local asset set, **when** the site is served without external image access, **then** all chosen photos render and no broken URL appears. | UI-001, UI-005 |
| IMG-AC-002 | **Given** each dish card, **when** its photo is inspected, **then** it depicts the named supported dish and its price/name remain live text from the menu. | FR-005, UI-005 |
| IMG-AC-003 | **Given** the source register, **when** each final image is reviewed, **then** source, rights, attribution and transformations are documented and permitted for use. | User image requirement |
| IMG-AC-004 | **Given** mobile and desktop views, **when** images load or fail, **then** crops remain useful, text stays readable, layout does not jump materially, and controls remain functional. | UI-002–UI-005 |
