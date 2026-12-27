# Dhaba Express verification report

**Updated:** 2026-12-27. **Verdict:** Instructor CLI and approved HTML web workflows pass automated checks. Browser visual/accessibility sign-off, C-103 best-seller ranking/ties, local font assets, and hand-in evidence remain open. All instructor test files remain untouched.

## Environment and exact verification

Python 3.13.7 satisfies the instructor's `>=3.11` constraint. The project uses uv 0.12.1, local `.venv`, and a resolved `uv.lock`; `uv sync --locked --offline` succeeded. No `.git` directory is present, so lockfile commit and tracked-secret checks cannot be demonstrated.

Pytest's default private temporary directories are inaccessible in this restricted Windows sandbox. These ignored, test-only settings provide writable temporary paths; they do not change application or instructor tests:

```powershell
$env:UV_CACHE_DIR=(Join-Path (Get-Location) '.uv-cache')
$env:PYTHONPATH=(Join-Path (Get-Location) '.review-tmp')
$env:PYTEST_DEBUG_TEMPROOT=(Join-Path (Get-Location) '.review-tmp')
$env:PYTEST_ADDOPTS='-p no:cacheprovider'
uv run pytest -v
uv run ruff check .
uv run ruff format --check .
```

Latest complete verbose run: **63 passed, 0 failed**, including **35/35 instructor cases**, 13 additional domain checks, five public web checks, and ten authenticated web workflow checks. Both prior report regressions pass. The latest project-wide Ruff lint and format checks pass.

## Integration evidence

- Domain tests verify registration, order boundaries, SQL-safe ownership, persisted kitchen transitions, weather fallback, delivered-only revenue, all status counts, JSON round-trip, and a deterministic CLI register → order → cook → report workflow.
- Web tests verify OpenAPI registration of approved HTML routes; register/login/logout; separate browser clients; tampered/expired cookies; CSRF failures; order validation and ownership; authenticated Kitchen/Report; actual delivered revenue and saved report JSON; empty states; safe HTML 500 response; and navigation link resolution.
- `uv run uvicorn dhaba.web:app --host 127.0.0.1 --port 8766` started successfully. Live GET requests returned 200 for `/`, `/menu`, `/register`, `/login`, `/docs`, `/openapi.json`, `/static/site.css`, and a local dish WebP. The OpenAPI schema lists `/register`, `/login`, `/logout`, `/orders`, `/kitchen`, `/kitchen/process`, and `/report` in addition to Home/Menu.
- Browser screenshot attempt at 375 px failed with Windows Crashpad/Mojo access-denied errors. No rendered browser inspection or screenshots are claimed. Manual steps are in [UI/UX review](ui-ux-review.md).

## Remaining gates

24 of 33 tasks are checked; T018 and T026–T033 remain open. C-101/C-102 are approved and implemented. C-103 is still open: current backend ranking counts delivered units and uses first-seen ties. Local Inter/Playfair Display files remain unavailable; CSS fallbacks work, and one licensed local Lucide icon is present. Instructor p. 58 GitHub link and full-order video/screenshots are not yet available. See [requirement coverage](requirement-coverage.md) and [web gap analysis](web-gap-analysis.md).
