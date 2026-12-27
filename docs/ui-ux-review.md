# Dhaba Express UI/UX review

## Current web review — 2026-12-27

The uv-managed site now serves Home, Menu, Register, Login, My orders, Kitchen, and Report. Live HTTP checks returned 200 for public pages and assets; TestClient exercised the authenticated HTML forms, protected navigation, empty states, persisted orders, kitchen result, and actual sales report. The new shared layout uses labeled forms, skip navigation, status text, focus outlines, responsive CSS grids/tables, and reduced-motion CSS. A local Lucide menu icon and existing original WebP food images are served from `/static`.

Headless Chrome was attempted again at 375 px. It failed during Crashpad/Mojo setup with Windows access-denied errors and produced no screenshot. **No rendered viewport, keyboard traversal, browser console, or screenshot verification is claimed** for 375, 768, 1024, or 1440 px. Inter and Playfair Display have CSS fallbacks but local font files could not be obtained in this network-restricted workspace.

Manual review on an unrestricted computer: run `uv run uvicorn dhaba.web:app --host 127.0.0.1 --port 8000`; open `/`, `/menu`, `/register`, `/login`, `/orders`, `/kitchen`, `/report` at 375/768/1024/1440 px; register and place a one-dish order; process Kitchen; check delivered status and Report revenue; test Tab/Shift+Tab, Enter/Space, focus visibility, mobile disclosure, reduced motion, empty/error states, and browser console. Use a generated `WEB_SESSION_SECRET` in `.env` as described in README.

The sections below are the earlier public-page-only review and remain as historical evidence.

**Date:** 2026-12-26  
**Scope actually inspected:** live Home (`/`) and Menu (`/menu`) HTTP responses on a system-Python Uvicorn server; local image files; templates, CSS and JavaScript. **Browser rendering was not completed.**

## Startup and browser attempts

The specified uv command was attempted:

```powershell
$env:UV_CACHE_DIR=(Join-Path (Get-Location) '.uv-cache')
uv run uvicorn dhaba.web:app --host 127.0.0.1 --port 8000
```

It exited before startup: uv could not fetch `jinja2` from PyPI because network connection was refused. The previously verified fallback, `python -m uvicorn dhaba.web:app --host 127.0.0.1 --port 8765`, started and served the pages.

Installed Chrome and Edge were each launched in headless screenshot mode against the live local server at 375 px. Both crashed before rendering: Windows reported `Access is denied (0x5)` for Crashpad/Mojo and browser profile sandbox operations. No screenshot file was produced. Browser automation, viewport layout, focus traversal, interactive rendering and console output **were not inspected**. The temporary browser profiles were removed after verifying that their resolved paths were inside the workspace.

| Requested viewport | Actual rendered inspection | Screenshot |
| --- | --- | --- |
| 375 px mobile | Not possible: headless browser startup failed | None |
| 768 px tablet | Not attempted after browser startup failure | None |
| 1024 px laptop | Not attempted after browser startup failure | None |
| 1440 px desktop | Not attempted after browser startup failure | None |

## Findings and corrections

| Severity | Area | Evidence | Action/result |
| --- | --- | --- | --- |
| Medium | Menu heading order | Live HTML initially had `h1` followed by four `h3` dish headings. | The shared dish card now renders `h2` on Menu and `h3` beneath the Home section heading. Live HTML now shows `h1, h2, h2, h2, h2` on Menu. |
| Low | Missing-page feedback | The public site had no branded HTML response for an unknown page. | Added an inherited 404 template with a working Home link. Live `Accept: text/html` response is 404 HTML; `Accept: application/json` remains 404 JSON. |
| Low | Skip-link focus target | The skip link targeted `main`, which lacked an explicit programmatic focus target. | Added `tabindex="-1"` to the main landmark. This is a source-level accessibility correction; keyboard behavior still needs browser verification. |
| High, unresolved | Browser session and protected flows | `/register`, `/login`, `/orders`, `/kitchen` and `/report` are not implemented because clarification C-102 (session/CSRF), C-101 (operations access) and C-103 (report rule) remain open. | No forms or business controls were added. Form usability, loading/success feedback and the documented end-to-end browser workflows cannot yet be assessed. |
| Medium, unresolved | Typography and icon set | CSS declares Playfair Display/Inter with local fallbacks, but licensed local font files and Lucide icons are absent. | Fallback typography is available; exact requested typography/iconography is unverified and incomplete. |
| Medium, unresolved | Viewport/accessibility sign-off | Browser failed before rendering. | Responsive breakpoints, keyboard focus behavior, reduced-motion behavior, overflow and visual contrast in context require a working browser check. |

## Checks completed without browser rendering

- On the live server, `/` and `/menu` returned 200. An HTML parser followed every emitted local `href`, `src` and `srcset` URL from both pages: **13 unique references per page, no broken or external URLs**. Both pages contained four image elements with alt attributes.
- The Home response contained one `h1`, section `h2` headings and card `h3` headings. Menu contained one `h1` and card `h2` headings after the correction.
- Menu names and prices originate from `dhaba.orders.get_menu()`; the templates do not contain fixed prices. No fake metrics, reviews, cart, payment or dead ordering buttons were found on the two public pages.
- The five local original food compositions were visually inspected as image files. Chai, naan, karahi and biryani are recognizable and match the seeded menu names; the hero shows only supported dishes. This was **asset inspection**, not an assessment of rendered crops at the requested viewport widths.
- Source-level CSS check found the specified forest green, cream, terracotta and gold tokens, 639/1023 px responsive boundaries, focus rules and `prefers-reduced-motion`. This does not prove rendered layout behavior.
- `tinycss2` parsed 86 stylesheet rules with zero parse errors; `node --check static/site.js` exited successfully. A BeautifulSoup parse of each public response found one document title, one `h1`, one main landmark and three navigation landmarks. These are markup/source checks, not browser-rendering checks.
- Calculated foreground/background contrast ratios from source colors: body on cream 14.49:1; muted text on cream 7.08:1; eyebrow on cream 4.73:1; gold on dark green 6.86:1; light-page focus outline on cream 5.40:1; dark-page focus outline on green 6.86:1. These pairs meet 4.5:1 numerically, but a full visual/WCAG audit was not possible.
- Empty-menu state was exercised by replacing `get_menu()` in a focused TestClient check. Both public pages displayed the factual empty message. Branded HTML and JSON 404 responses were also checked.
- The focused asset test now requests all ten local WebP exports (full and small dish variants plus both hero variants), not just the four full-size dish files.

## Test results

| Command | Result |
| --- | --- |
| `python -c "import runpy; t=runpy.run_path('tests/test_web_public.py'); [(t[n](), print(n,'PASS')) for n in t if n.startswith('test_')]"` | Latest final-review run: exit 0; 5 focused integration checks passed under system Python, including stored-name escaping. This is not pytest. |
| `$env:UV_CACHE_DIR=(Join-Path (Get-Location) '.uv-cache'); uv run --offline pytest tests/test_web_public.py -v` | Exit 1 before collection; `argon2-cffi` is absent from the offline cache. 0 tests collected. |
| Live HTTP audit after changes | `/` and `/menu` 200; all emitted links/assets 200; HTML and JSON 404 responses correct. |

## Remaining review work

When uv can resolve and a browser can launch, rerun the app with the uv command, execute pytest/Ruff, capture Home and Menu at 375/768/1024/1440 px, inspect horizontal overflow and image crops, test native mobile navigation by keyboard/touch, inspect browser console/network errors and reduced motion, and perform a screen-reader/contrast audit. Review form states and complete workflows only after C-101/C-102/C-103 are decided and their routes are implemented. No browser acceptance criterion or full project Definition of Done is claimed here.
