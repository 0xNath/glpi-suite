# CLAUDE.md — glpi-suite

## Scope

`glpi-suite` is the meta-repository for the 16 companion repositories under `0xNath/glpi-*`.
It provides:

1. `README.md` and `docs/` — architecture overview, compatibility matrix, cross-plugin
   integration guide, and production hardening notes.
2. `catalog.json` — structured machine-readable catalog of all 16 repositories.
3. `compose.yaml`, `.env.example`, `config/`, and `scripts/fetch-plugins.sh` — rootless
   Podman/Docker Compose demo stack for GLPI 12.
4. `scripts/validate.py` and `.github/workflows/ci.yml` — automated integrity checks.

## Rules

- **Language**: Answer the maintainer in French; write all repository files, docs, scripts,
  and commit messages in English.
- **No secrets**: Never commit `.env`, API tokens, passwords, or private keys. All sensitive
  values in `compose.yaml` must reference environment variables (`${VAR:?...}`).
- **Rootless Podman compatibility**: Never publish privileged ports (`< 1024`) in
  `compose.yaml`.
- **Single source of truth**: When adding or updating a repository in `catalog.json`, update
  `README.md`, `docs/compatibility-matrix.md`, and `scripts/fetch-plugins.sh` in the same
  change.
- **Pinned CI**: Every `uses:` in `.github/workflows/` must be pinned to a full 40-character
  commit SHA with a version comment.
- **Verify before committing**:
  ```bash
  python3 scripts/validate.py
  bash -n scripts/fetch-plugins.sh
  ```
