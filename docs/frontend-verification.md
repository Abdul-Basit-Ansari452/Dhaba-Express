# Frontend implementation verification

**Date:** 2026-12-26. **Scope:** Public Home/Menu presentation. Instructor tests were not changed.

## Implemented

- `templates/base.html` provides semantic landmarks, skip link, current-page navigation, mobile disclosure and footer. `home.html` and `menu.html` inherit it; `includes/dish_card.html` displays the real stored dish name and price with an allowlisted local image or text fallback.
- `dhaba/web.py` gets Home preview data and full Menu data from `dhaba.orders.get_menu()`. The preview takes at most four returned rows. No hard-coded dish price is used in templates or routes.
- `static/site.css` implements the approved green/cream/terracotta/gold tokens, responsive 1/2/4-column dish layout, visible focus and reduced-motion behavior. `static/site.js` adds optional Escape handling for the native mobile disclosure.
- `static/images/` contains five original generated compositions with 1600/960 px hero and 720/360 px dish WebP exports. The provenance register is in `specs/001-dhaba-express/image-assets.md`. Images are illustrative; the menu database is authoritative.
- `tests/test_web_public.py` has three public integration checks for real menu prices, landmarks/navigation, OpenAPI and locally served assets.

## Commands and actual results

| Command | Result |
| --- | --- |
| `python -m compileall -q dhaba/web.py` | Exit 0. |
| `python -c "import runpy; tests=runpy.run_path('tests/test_web_public.py'); names=[name for name in tests if name.startswith('test_')]; [(tests[name](), print(name, 'PASS')) for name in names]"` | Exit 0; 3 checks passed under system Python. This is not pytest. |
| `$env:UV_CACHE_DIR=(Join-Path (Get-Location) '.uv-cache'); uv run --offline pytest tests/test_web_public.py -v` | Exit 1 before collection; offline uv cache lacks `argon2-cffi`. 0 tests collected. |
| `python -m uvicorn dhaba.web:app --host 127.0.0.1 --port 8765` | Started successfully under system Python; application startup completed. |
| `Invoke-WebRequest` to `/`, `/menu`, `/static/site.css`, `/static/site.js`, `/static/images/hero-dhaba-table.webp`, `/static/images/dish-karahi.webp` at `127.0.0.1:8765` | All six HTTP responses were 200 with expected HTML/CSS/JS/WebP content types. Server then stopped. |
| Pillow inspection of `static/images/*.webp` | Ten files; hero 1600×900/960×540 under 120 KB/60 KB; each dish 720×540/360×270 under 64 KB/20 KB. |

## Remaining verification and dependencies

- Full `uv run pytest` and `uv run ruff check .` remain blocked by the unavailable package cache/network; the instructor suite has not passed under uv.
- No browser screenshot or interactive viewport, keyboard, reduced-motion or screen-reader audit was completed. CSS targets 320/768/1440 px, but these outcomes are not claimed as verified.
- Playfair Display and Inter are declared with system fallbacks; licensed local font files were unavailable. No Lucide asset set has been added. The public pages rely on text navigation and small decorative Unicode arrows.
- Account and order forms require the C-102 browser session/CSRF decision; kitchen/report exposure requires C-101, and report completion requires C-103. There are no nonfunctional order buttons or links to unavailable pages.
