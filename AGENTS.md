# glpi-suite: notes for coding agents

Unified showcase meta-repository, compatibility matrix, integration guide, and all-in-one
GLPI 12 demo stack for the 16-project GLPI Real-Time & AI Operations Suite (`0xNath/glpi-*`).

See `CLAUDE.md` for full project rules.

## Essentials

- Answer the maintainer in **French**; code, comments, docs, and commit messages in **English**.
- Never commit `.env` files, real secrets, or fetched `plugins/` directories.
- Keep `catalog.json`, `README.md`, `docs/compatibility-matrix.md`, and `scripts/fetch-plugins.sh`
  in sync whenever a companion repository version or capability changes.
- Keep `compose.yaml` rootless-Podman safe (all published host ports `>= 1024`, no hardcoded
  secrets).
- Verify every change by running:
  - `python3 scripts/validate.py`
  - `bash -n scripts/fetch-plugins.sh`
- Pin all GitHub Actions in `.github/workflows/` to full commit SHAs (at least two weeks old).
