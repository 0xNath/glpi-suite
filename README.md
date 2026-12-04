# glpi-suite

[![CI](https://github.com/0xNath/glpi-suite/actions/workflows/ci.yml/badge.svg)](https://github.com/0xNath/glpi-suite/actions/workflows/ci.yml)
[![GLPI 11 | 12](https://img.shields.io/badge/GLPI-11%20%7C%2012-2f6feb)](docs/compatibility-matrix.md)
[![PHP >= 8.2](https://img.shields.io/badge/PHP-%E2%89%A58.2-777bb4)](docs/compatibility-matrix.md)
[![Rust](https://img.shields.io/badge/Rust-2024-dea584)](catalog.json)
[![License: GPL-3.0-or-later](https://img.shields.io/badge/License-GPL--3.0--or--later-blue)](LICENSE)

Unified showcase, architecture & compatibility matrix, cross-plugin integration guide, and all-in-one rootless Podman/Docker Compose demo stack for the **GLPI 11 & 12 Real-Time & AI Operations Suite** (16 companion repositories under [`0xNath/glpi-*`](https://github.com/0xNath)).

## Executive Overview

Modern IT Service Management (ITSM) and IT Operations teams running **GLPI 11 and 12** often bolt together external SaaS tools for real-time collaboration, AI assistance, secret sharing, crisis rooms, on-call rotations, change governance, CMDB drift detection, and SIEM auditing.

**`glpi-suite`** brings these capabilities directly into GLPI as a **modular, fail-open ecosystem**:

- **Every plugin works standalone**: install only what you need; no hard dependencies between plugins.
- **Automatic cross-plugin synergy**: when sibling plugins are present, they detect one another at runtime and unlock richer workflows (for example, `glpi-hive` streams live AI drafts into `glpi-realtime`, reuses `glpi-documentaliste`'s local OCR and secret redaction, and feeds `glpi-approvalflow` DAGs).
- **Fail-open by design**: if an auxiliary Rust daemon, Valkey instance, LLM endpoint, or webhook sink is slow or unreachable, GLPI continues operating normally without blocking PHP-FPM requests.
- **GLPI remains the sole authority**: identity, entities, groups, profiles, and ACLs are always enforced by GLPI before data reaches any WebSocket subscriber, LLM prompt, or external bridge.

---

## Complete 16-Project Catalog

| # | Repository | Latest Tag | Runtime Stack | Core Capabilities |
|---|---|---|---|---|
| 1 | [glpi-realtime](https://github.com/0xNath/glpi-realtime) | `v0.10.0` | Rust, PHP 8.2+, TypeScript, Valkey | Rust WebSocket server + live presence, typing indicators, Shared drafts v2 (multi-drafts, handoff, images), live timelines, per-module toggles, Prometheus/Dynatrace latency metrics |
| 2 | [glpi-documentaliste](https://github.com/0xNath/glpi-documentaliste) | `master` | PHP 8.2+, Tesseract OCR | Zero-egress local OCR/text extraction, `.eml` parser, Secret/RGPD Guard, 1-click Redact & Submit, `GLPIKey`-encrypted approvals & DPO/RSSI compliance dashboard |
| 3 | [glpi-hive](https://github.com/0xNath/glpi-hive) | `v0.1.0` | Rust, PHP 8.2+, Valkey | Hybrid AI assistant (Ollama/vLLM + cloud), strict ACL-before-LLM RAG (SMB/NFS & SharePoint Delta), HITL n8n tool-calling, Dynatrace Grail DQL, ticket storm correlation & FinOps |
| 4 | [glpi-agent-rs](https://github.com/0xNath/glpi-agent-rs) | `v0.1.0` | Rust | Rust clone of GLPI-Agent (`#![forbid(unsafe_code)]`), native GLPI JSON inventory + bidirectional WebSocket live telemetry & allowlisted read-only on-demand probes |
| 5 | [glpi-approvalflow](https://github.com/0xNath/glpi-approvalflow) | `v0.1.0` | PHP 8.2+, JavaScript | Graphical algorithmic DAG approval workflow engine with AI designer (`glpi-hive`) for Tickets, Changes, Projects & Forms |
| 6 | [glpi-vault](https://github.com/0xNath/glpi-vault) | `v0.1.0` | PHP 8.2+ | AEAD burn-after-reading ephemeral secret sharing (zero plaintext in tickets, databases, or logs) |
| 7 | [glpi-warroom](https://github.com/0xNath/glpi-warroom) | `v0.1.0` | PHP 8.2+ | Major incident crisis room, business service status page, Self-Service SEV1 banner & ticket deflection, redacted post-mortems |
| 8 | [glpi-chatbridge](https://github.com/0xNath/glpi-chatbridge) | `v0.1.0` | PHP 8.2+ | Bidirectional Teams / Mattermost / Slack bridge with strict private-never-leaks-to-public invariant & automatic secret redaction |
| 9 | [glpi-runbooks](https://github.com/0xNath/glpi-runbooks) | `v0.1.0` | PHP 8.2+ | Interactive operational checklists, structured inputs & HITL-gated HMAC-signed n8n remediation actions |
| 10 | [glpi-wallboard](https://github.com/0xNath/glpi-wallboard) | `v0.1.0` | PHP 8.2+ | Dark-mode strict-CSP TV NOC wallboard with HMAC kiosk tokens & IP/CIDR allowlist |
| 11 | [glpi-oncall](https://github.com/0xNath/glpi-oncall) | `v0.1.0` | PHP 8.2+ | DST-safe on-call rotations, overrides, holidays, multi-step P1 escalations & structured shift handover |
| 12 | [glpi-siem-bridge](https://github.com/0xNath/glpi-siem-bridge) | `v0.1.0` | PHP 8.2+ | Unified NIS2/ISO-27001 audit schema, unconditional `SecretScrubber`, JSON / CEF / RFC 5424 Syslog & Dynatrace Grail sinks |
| 13 | [glpi-changeguard](https://github.com/0xNath/glpi-changeguard) | `v0.1.0` | PHP 8.2+ | Freeze windows, CI collision detector, deterministic 0–100 risk scorer, CAB dossier & audited emergency waivers |
| 14 | [glpi-cmdb-drift](https://github.com/0xNath/glpi-cmdb-drift) | `v0.1.0` | PHP 8.2+ | CMDB vs Dynatrace / `glpi-agent-rs` drift & Shadow IT detection + Business Service Impact Map |
| 15 | [glpi-onboarding](https://github.com/0xNath/glpi-onboarding) | `v0.1.0` | PHP 8.2+ | HR Arrivals / Departures / Mobility lifecycle orchestrator (blueprints, zero-plaintext vault handoff, approval gate, signed n8n) |
| 16 | [glpi-csat-pulse](https://github.com/0xNath/glpi-csat-pulse) | `v0.1.0` | PHP 8.2+ | 1-click HMAC ticket satisfaction micro-surveys, offline FR/EN sentiment & VIP/streak weak-signal live alerts |

Machine-readable catalog: [`catalog.json`](catalog.json).

---

## Architecture Overview

```mermaid
flowchart TB
    Browser["Browser / NOC TV / Kiosk"]
    Agents["Endpoints (glpi-agent-rs)"]

    subgraph Core["GLPI 11 / 12 Core & PHP Plugins"]
        GLPI["GLPI 11 / 12 (PHP 8.2+)"]
        Collab["Collaboration: realtime, warroom, chatbridge, wallboard, csatpulse"]
        Gov["Governance & Ops: approvalflow, changeguard, runbooks, oncall, onboarding, cmdbdrift"]
        Sec["Privacy & Audit: documentaliste (zero-egress), vault (AEAD), siembridge"]
        HivePlug["AI Plugin: hive (non-blocking enqueue)"]
    end

    subgraph Data["State & Message Bus"]
        DB["MariaDB 11.8"]
        Valkey["Valkey 9.0 (rt:* & ai:* ACL-isolated)"]
    end

    subgraph Daemons["Rust Daemons (#![forbid(unsafe_code)])"]
        RT["glpi-realtime WS Server"]
        Hive["glpi-hive Async AI Server"]
    end

    subgraph External["Optional External Integrations (Fail-Open)"]
        LLM["Ollama / vLLM / Cloud LLM"]
        DT["Dynatrace API v2 & Grail DQL"]
        N8N["n8n (HITL-gated signed webhooks)"]
        SIEM["SIEM / Syslog RFC 5424 / CEF"]
        Chat["Teams / Mattermost / Slack"]
    end

    Browser -->|HTTP/HTTPS| GLPI
    Browser -->|WSS /ws| RT
    Agents -->|JSON Inventory| GLPI
    Agents -->|WSS Telemetry & Read-Only Probes| RT

    GLPI --- Collab
    GLPI --- Gov
    GLPI --- Sec
    GLPI --- HivePlug

    GLPI --> DB
    Collab --> Valkey
    HivePlug --> Valkey

    Valkey <-->|rt:s:*, rt:g:*, rt:d:*| RT
    Valkey <-->|rt-ai ACL: ai:*, rt:d:* only| Hive

    Hive -->|OpenAI-compatible SSE| LLM
    Hive -->|Read-only DQL| DT
    Hive -->|HITL approved tools| N8N
    Gov -->|Signed webhooks / DQL| N8N
    Gov -->|CMDB drift sync| DT
    Sec -->|Scrubbed audit events| SIEM
    Sec -->|Grail log ingest| DT
    Collab -->|Redacted messages| Chat
```

For detailed pairwise plugin interactions, see [`docs/integrations-map.md`](docs/integrations-map.md).

---

## Security & Compliance Matrix

| Control / Guarantee | Implementation Across the Suite |
|---|---|
| **Strict Content Security Policy (CSP)** | All browser-facing plugins enforce `script-src 'self'` and `style-src 'self'` with zero inline scripts or `eval`. |
| **Encrypted Secret Storage** | All plugin credentials and tokens are registered via `Hooks::SECURED_CONFIGS` (`GLPIKey` encryption at rest); `glpi-vault` adds AEAD burn-after-reading ephemeral secret sharing. |
| **Zero-Egress Privacy Guarantees** | `glpi-documentaliste` performs all OCR (Tesseract) and Secret/RGPD detection strictly locally (enforced by automated `NoNetworkEgressTest`). `glpi-vault`, `glpi-wallboard`, `glpi-changeguard`, and `glpi-csat-pulse` also operate with zero external egress. |
| **Valkey Trust-Boundary Isolation** | `glpi-hive` connects using a dedicated least-privilege `rt-ai` Valkey ACL (`~ai:*`, `~rt:d:*`, `~rt:dl:*`, `&ai:*`, `&rt:dc`) and is explicitly denied `rt:s:*` (sessions) and `rt:g:*` (access grants). |
| **Human-in-the-Loop (HITL) Gates** | Mutating actions in `glpi-hive`, `glpi-runbooks`, `glpi-onboarding`, `glpi-approvalflow`, and `glpi-changeguard` require explicit human approval in GLPI and write a full audit trail. |
| **Memory-Safe Rust Daemons** | `glpi-realtime`, `glpi-hive`, and `glpi-agent-rs` enforce `#![forbid(unsafe_code)]`; `glpi-agent-rs` exposes no remote shell — only four typed, read-only probes. |
| **NIS2 / ISO-27001 / RGPD Coverage** | `glpi-siem-bridge` normalizes audit events across all plugins through an unconditional `SecretScrubber` into JSON, CEF, RFC 5424 Syslog, and Dynatrace Grail. |
| **GLPI 11 & 12 Compatibility** | Every PHP plugin targets PHP `>= 8.2` and guards GLPI 12-only hook constants such as `Hooks::CSRF_COMPLIANT` with `defined()` checks for seamless dual-version support. |

See [`docs/compatibility-matrix.md`](docs/compatibility-matrix.md) for the full per-plugin breakdown.

---

## Quickstart: All-in-One Demo Stack

The included [`compose.yaml`](compose.yaml) runs GLPI 12, MariaDB 11.8, Valkey 9.0, `glpi-realtime`, and `glpi-hive` using **rootless Podman Compose** (all host ports `>= 1024`, bound to `127.0.0.1`) or **Docker Compose**.

### 1. Configure Environment Variables

```bash
cp .env.example .env
# Edit .env and replace every CHANGE_ME_* placeholder with strong values.
```

### 2. Fetch GLPI Plugins

```bash
# Fetch all 15 GLPI PHP plugins into ./plugins/
./scripts/fetch-plugins.sh

# Or fetch a specific subset (run --list to see all plugin keys):
./scripts/fetch-plugins.sh realtime documentaliste hive vault warroom
```

### 3. Start the Stack

```bash
# Core stack: MariaDB + Valkey + GLPI 12 (port 8080) + glpi-realtime (8081) + glpi-hive (8082)
podman compose up -d

# Optional: include local Ollama LLM (port 11434)
podman compose --profile ai up -d

# Optional: include glpi-agent-rs demo daemon
podman compose --profile agent up -d
```

*(Replace `podman compose` with `docker compose` if using Docker.)*

### 4. Install & Activate Plugins in GLPI

```bash
podman compose exec glpi php bin/console plugin:install --username=glpi realtime
podman compose exec glpi php bin/console plugin:activate realtime
```

Repeat for any other fetched plugin key (`documentaliste`, `hive`, `approvalflow`, `vault`, `warroom`, `chatbridge`, `runbooks`, `wallboard`, `oncall`, `siembridge`, `changeguard`, `cmdbdrift`, `onboarding`, `csatpulse`).

Open GLPI at `http://localhost:8080`.

### 5. Tear Down

```bash
podman compose --profile ai --profile agent down
```

---

## Documentation

- [`docs/compatibility-matrix.md`](docs/compatibility-matrix.md) — GLPI 11/12, PHP, Rust, license, and security control matrix for all 16 projects
- [`docs/integrations-map.md`](docs/integrations-map.md) — Fail-open cross-plugin integration patterns and data flows
- [`docs/deployment-guide.md`](docs/deployment-guide.md) — Production hardening (TLS reverse proxy, Valkey ACLs, non-root containers, backups)
- [`catalog.json`](catalog.json) — Machine-readable suite metadata
- [`CHANGELOG.md`](CHANGELOG.md) — Release history

## Validation

```bash
python3 scripts/validate.py
bash -n scripts/fetch-plugins.sh
```

## License

This meta-repository is licensed under **GPL-3.0-or-later** — see [`LICENSE`](LICENSE). Individual companion repositories declare their own license (GPL-3.0-or-later for 15 repositories; MIT for `glpi-documentaliste`).
