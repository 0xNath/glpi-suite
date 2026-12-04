# Changelog

All notable changes to `glpi-suite` are documented in this file.

## [0.2.2] - 2026-12-04

### Changed
- Bumped `glpi-agent-rs` to `v0.4.0` (dual-mode GLPI + native `ferrum-itsm` HMAC CMDB telemetry protocol, published `amd64`/`arm64` `.tar.gz` and `.deb` packages) across `catalog.json`, `compose.yaml`, `.env.example`, `README.md`, `docs/compatibility-matrix.md`, and `docs/security-posture.md`.

## [0.2.1] - 2026-12-04

### Changed
- Bumped pinned `glpi-hive` and `glpi-agent-rs` references from `v0.3.0` to `v0.3.1` across `catalog.json`, `scripts/fetch-plugins.sh`, `compose.yaml`, `.env.example`, `README.md`, `docs/compatibility-matrix.md`, `docs/screenshots-gallery.md`, and `docs/security-posture.md` to track the published binary/container release tags (`glpi-hive` `v0.3.1` with `GLPIKey::decrypt()` `SECURED_CONFIGS` fix and `release.yml` artifacts; `glpi-agent-rs` `v0.3.1` with `amd64`/`arm64` `.tar.gz`, `.deb` packages, and `SHA256SUMS`).

## [0.2.0] - 2026-12-04

### Added
- Curated live GLPI 12.0.2 screenshots gallery ([`docs/screenshots-gallery.md`](docs/screenshots-gallery.md)) indexing 42 authentic screenshots across all 15 visual plugins (zero synthetic mockups).
- Consolidated Security & Compliance Posture guide ([`docs/security-posture.md`](docs/security-posture.md)) covering strict CSP, permanent `security-and-csp` CI gates, `Hooks::SECURED_CONFIGS`, GLPI 12 `Firewall` exemptions, OWASP CSV formula neutralization, zero-egress `NoNetworkEgressTest`, Sovereign Lock circuit breaker, Valkey `rt-ai` ACL isolation, Rust `#![forbid(unsafe_code)]`, and NIS2 / ISO 27001 / SOC 2 / RGPD mapping.
- `REF=<branch-or-tag>` environment variable override in `scripts/fetch-plugins.sh` (e.g. `REF=master ./scripts/fetch-plugins.sh`).

### Changed
- Synced `catalog.json`, `README.md`, `docs/compatibility-matrix.md`, `scripts/fetch-plugins.sh`, `compose.yaml`, and `.env.example` to exact shipped tags across all 16 repositories:
  - `glpi-realtime` `v0.10.0` (post-0.10.0 modular drafts, zero-PII client diagnostics/RTT, graceful drain `/readyz`)
  - `glpi-documentaliste` `v0.1.0` (zero-egress OCR, `.eml`, hardened Secret/RGPD Guard, DPO CSV dashboard, 4 live GLPI 12 screenshots)
  - `glpi-hive` `v0.3.0` (Tabler AI Copilot SSE, FinOps, Rust ACL-scoped cache, BM25+RRF RAG, Sovereign Lock circuit breaker, `/metrics`, 3 live GLPI 12 screenshots)
  - `glpi-agent-rs` `v0.3.0` (`#![forbid(unsafe_code)]`, native GLPI inventory + WS live telemetry, `/sys/block`, UDP, PEM cert watchdog, mTLS, distroless `Containerfile` + `.deb` packager)
  - All 12 enterprise plugins (`glpi-approvalflow`, `glpi-vault`, `glpi-warroom`, `glpi-chatbridge`, `glpi-runbooks`, `glpi-wallboard`, `glpi-oncall`, `glpi-siem-bridge`, `glpi-changeguard`, `glpi-cmdb-drift`, `glpi-onboarding`, `glpi-csat-pulse`) at `v0.2.0` with permanent `security-and-csp` CI gates and live GLPI 12.0.2 screenshots.
- Updated `compose.yaml` and `.env.example` to `glpi-hive:v0.3.0` and `glpi-agent-rs:v0.3.0`, documenting the hardened `glpi-hive/server/Containerfile` and `glpi-agent-rs/Containerfile` build paths while preserving rootless ports (`>= 1024`) and zero hardcoded secrets.
- Upgraded `scripts/validate.py` to enforce strict `v0.x.y` semver format (preventing accidental `1.0.0` pre-prod tags or floating branches) and 100% version synchronization across `catalog.json`, `README.md`, `docs/compatibility-matrix.md`, `docs/screenshots-gallery.md`, `compose.yaml`, and `scripts/fetch-plugins.sh`.

## [0.1.0] - 2026-12-04

### Added
- Unified showcase `README.md` with complete 16-project catalog, Mermaid architecture diagram, Security & Compliance Matrix, and rootless Podman/Docker Compose quickstart.
- Machine-readable `catalog.json` covering all 16 `0xNath/glpi-*` repositories.
- All-in-one GLPI 12 demo stack (`compose.yaml`, `.env.example`, `config/valkey.conf`, `config/README.md`) supporting rootless Podman Compose and optional `ai` (Ollama) and `agent` (`glpi-agent-rs`) profiles.
- Plugin fetcher script (`scripts/fetch-plugins.sh`) supporting pinned refs and selective installation.
- Automated validation script (`scripts/validate.py`) and pinned GitHub Actions CI workflow (`.github/workflows/ci.yml`).
- Architecture and operations guides (`docs/compatibility-matrix.md`, `docs/integrations-map.md`, `docs/deployment-guide.md`).
