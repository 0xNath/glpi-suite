# Changelog

All notable changes to `glpi-suite` are documented in this file.

## [0.1.0] - 2026-12-04

### Added
- Unified showcase `README.md` with complete 16-project catalog, Mermaid architecture diagram, Security & Compliance Matrix, and rootless Podman/Docker Compose quickstart.
- Machine-readable `catalog.json` covering all 16 `0xNath/glpi-*` repositories.
- All-in-one GLPI 12 demo stack (`compose.yaml`, `.env.example`, `config/valkey.conf`, `config/README.md`) supporting rootless Podman Compose and optional `ai` (Ollama) and `agent` (`glpi-agent-rs`) profiles.
- Plugin fetcher script (`scripts/fetch-plugins.sh`) supporting pinned refs and selective installation.
- Automated validation script (`scripts/validate.py`) and pinned GitHub Actions CI workflow (`.github/workflows/ci.yml`).
- Architecture and operations guides (`docs/compatibility-matrix.md`, `docs/integrations-map.md`, `docs/deployment-guide.md`).
