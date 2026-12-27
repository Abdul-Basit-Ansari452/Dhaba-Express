# Codex instructions for Dhaba Express

Before every implementation task, read `.specify/memory/constitution.md`, the relevant approved specifications and tasks, `docs/instructor-requirements.md`, and the cited pages of `docs/instructor-requirements.pdf`.

- Follow the required sequence: Discovery → Constitution → Specification → Clarification → UI/UX Specification → Technical Plan → Tasks → Analysis → Implementation → Verification. Do not implement application code until the specifications, plan and tasks are approved.
- Trace every business feature to an instructor page or explicit enhancement approval. Record and clarify documentation/test conflicts; do not invent behavior.
- Preserve starter modules, public signatures, `main.py`, instructor tests and required Python concepts. Explain and seek approval for breaking changes.
- Use uv with project `.venv`, existing `pyproject.toml` and Python `>=3.11`; commit `uv.lock`. Use `uv sync`, `uv add`, `uv add --dev` and `uv run`; never `uv init` here. Keep `.env`, `.venv`, caches and generated artifacts out of Git.
- Work test first. Do not weaken instructor tests. Run relevant milestone tests after each task and the full suite before completion; report actual results.
- Keep FastAPI routes and Jinja2 templates as delivery layers over shared domain logic. Keep the CLI working. Build only approved, functional, accessible English UI flows.
- Validate input, hash passwords, parameterize SQL, scope user data, protect secrets and implement the approved web session/CSRF model.
- Update documentation and verify the constitution's Definition of Done before declaring completion.
