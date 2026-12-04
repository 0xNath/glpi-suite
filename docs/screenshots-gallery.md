# Live GLPI 12 Screenshots Gallery

Every screenshot indexed below was captured from an **authentic running GLPI 12.0.2 instance** (zero synthetic mockups, zero wireframes). All 15 visual plugins in `glpi-suite` are represented (`glpi-agent-rs` is a headless Rust endpoint daemon).

---

## Core Platform: Real-Time, AI & Privacy

### 1. `glpi-realtime` (`v0.10.0`)

- [Live presence indicator](https://github.com/0xNath/glpi-realtime/blob/v0.10.0/docs/img/presence.png) — Real-time viewer avatars & typing status on tickets
- [Shared drafts v2](https://github.com/0xNath/glpi-realtime/blob/v0.10.0/docs/img/draft.png) — Collaborative multi-drafts, handoff & inline images
- [Field lock indicators](https://github.com/0xNath/glpi-realtime/blob/v0.10.0/docs/img/fields-lock.png) — Live concurrent-edit prevention badges
- [Live ticket list](https://github.com/0xNath/glpi-realtime/blob/v0.10.0/docs/img/list.png) & [Live list change highlight](https://github.com/0xNath/glpi-realtime/blob/v0.10.0/docs/img/list-changed.png) — Real-time queue updates
- [Live notification bell](https://github.com/0xNath/glpi-realtime/blob/v0.10.0/docs/img/bell.png) — Instant WebSocket notification badge
- [Asset live telemetry panel](https://github.com/0xNath/glpi-realtime/blob/v0.10.0/docs/img/asset.png) — Endpoint status streamed from `glpi-agent-rs`
- [Diagnostics & health checks](https://github.com/0xNath/glpi-realtime/blob/v0.10.0/docs/img/checks.png) — Built-in Valkey & WebSocket check panel

### 2. `glpi-documentaliste` (`v0.1.0`)

- [Secret / RGPD Guard block modal](https://github.com/0xNath/glpi-documentaliste/blob/v0.1.0/docs/img/secret-guard-block.png) — Intercepts credentials & PII with 1-click Redact & Submit
- [DPO / RSSI Compliance Dashboard](https://github.com/0xNath/glpi-documentaliste/blob/v0.1.0/docs/img/dpo-compliance-dashboard.png) — Audited redaction metrics & OWASP-safe CSV export
- [Document OCR & `.eml` extraction](https://github.com/0xNath/glpi-documentaliste/blob/v0.1.0/docs/img/document-description.png) — Zero-egress local Tesseract OCR & email parsing
- [Plugin configuration](https://github.com/0xNath/glpi-documentaliste/blob/v0.1.0/docs/img/config.png) — `GLPIKey`-encrypted settings & zero-egress toggles

### 3. `glpi-hive` (`v0.3.1`)

- [Tabler AI Copilot (SSE)](https://github.com/0xNath/glpi-hive/blob/v0.3.1/docs/img/copilot.png) — Live streaming hybrid AI copilot with ACL-before-LLM RAG citations
- [FinOps & Token Accounting Dashboard](https://github.com/0xNath/glpi-hive/blob/v0.3.1/docs/img/finops.png) — Per-entity token quotas, cost tracking & CSV export
- [Hybrid AI & Sovereign Lock configuration](https://github.com/0xNath/glpi-hive/blob/v0.3.1/docs/img/config.png) — Local Ollama/vLLM routing, Sovereign Lock circuit breaker & Valkey `rt-ai` settings

---

## Enterprise Plugins (`v0.2.0` — Live GLPI 12.0.2 Captures)

### 4. `glpi-approvalflow` (`v0.2.0`)

- [DAG Workflow Designer](https://github.com/0xNath/glpi-approvalflow/blob/v0.2.0/docs/img/designer.png) — Visual algorithmic approval DAG editor
- [Dry-Run Simulator](https://github.com/0xNath/glpi-approvalflow/blob/v0.2.0/docs/img/dry-run-simulator.png) — Pre-flight evaluation of approval paths before publishing
- [Configuration](https://github.com/0xNath/glpi-approvalflow/blob/v0.2.0/docs/img/config.png) — Workflow defaults & `glpi-hive` AI designer bridge

### 5. `glpi-vault` (`v0.2.0`)

- [Ephemeral Secret Workbench](https://github.com/0xNath/glpi-vault/blob/v0.2.0/docs/img/vault-workbench.png) — AEAD burn-after-reading secret creation & one-time reveal
- [Vault Configuration](https://github.com/0xNath/glpi-vault/blob/v0.2.0/docs/img/vault-config.png) — TTL bounds, burn-on-read policy & zero-plaintext controls

### 6. `glpi-warroom` (`v0.2.0`)

- [War Room Command Center](https://github.com/0xNath/glpi-warroom/blob/v0.2.0/docs/img/warroom-command-center.png) — Major incident roles, timeline & post-mortem generator
- [Business Service Status Page](https://github.com/0xNath/glpi-warroom/blob/v0.2.0/docs/img/status-page.png) — Live service health overview
- [Self-Service SEV1 Banner](https://github.com/0xNath/glpi-warroom/blob/v0.2.0/docs/img/self-service-banner.png) — Proactive outage banner & duplicate ticket deflection

### 7. `glpi-chatbridge` (`v0.2.0`)

- [Bridged Channels Directory](https://github.com/0xNath/glpi-chatbridge/blob/v0.2.0/docs/img/channels.png) — Teams / Mattermost / Slack channel mappings & redaction status
- [Bridge Configuration](https://github.com/0xNath/glpi-chatbridge/blob/v0.2.0/docs/img/config.png) — Encrypted webhook tokens & private-never-leaks-to-public enforcement

### 8. `glpi-runbooks` (`v0.2.0`)

- [Interactive Checklist Runner](https://github.com/0xNath/glpi-runbooks/blob/v0.2.0/docs/img/runner.png) — Step-by-step operational checklists & HITL-gated n8n actions
- [Runbooks Configuration](https://github.com/0xNath/glpi-runbooks/blob/v0.2.0/docs/img/config.png) — HMAC signing secrets & execution policies

### 9. `glpi-wallboard` (`v0.2.0`)

- [Live Dark-Mode TV Wallboard](https://github.com/0xNath/glpi-wallboard/blob/v0.2.0/docs/img/wallboard-live.png) — Strict-CSP NOC display with live SLA, incident & agent tiles
- [Wallboard Configuration](https://github.com/0xNath/glpi-wallboard/blob/v0.2.0/docs/img/wallboard-config.png) — HMAC kiosk tokens & IP/CIDR allowlist

### 10. `glpi-oncall` (`v0.2.0`)

- [On-Call Rotation Schedule](https://github.com/0xNath/glpi-oncall/blob/v0.2.0/docs/img/schedule.png) — DST-safe schedules, overrides, public holidays & shift handover
- [On-Call Configuration](https://github.com/0xNath/glpi-oncall/blob/v0.2.0/docs/img/config.png) — Multi-step P1 escalation policies

### 11. `glpi-siem-bridge` (`v0.2.0`)

- [Unified Audit Explorer](https://github.com/0xNath/glpi-siem-bridge/blob/v0.2.0/docs/img/audit-explorer.png) — Searchable NIS2 / ISO 27001 / SOC 2 event stream with `SecretScrubber`
- [SIEM Sinks Configuration](https://github.com/0xNath/glpi-siem-bridge/blob/v0.2.0/docs/img/config.png) — JSON, CEF, RFC 5424 Syslog & Dynatrace Grail targets

### 12. `glpi-changeguard` (`v0.2.0`)

- [CAB Dashboard](https://github.com/0xNath/glpi-changeguard/blob/v0.2.0/docs/img/cab-dashboard.png) — Freeze windows, CI collision checks, deterministic 0–100 risk scores & waivers
- [ChangeGuard Configuration](https://github.com/0xNath/glpi-changeguard/blob/v0.2.0/docs/img/config.png) — Freeze calendars & risk weight tuning

### 13. `glpi-cmdb-drift` (`v0.2.0`)

- [Drift & Shadow IT Dashboard](https://github.com/0xNath/glpi-cmdb-drift/blob/v0.2.0/docs/img/drift-dashboard.png) — CMDB vs Dynatrace / `glpi-agent-rs` delta view & Business Service Impact Map
- [CMDB Drift Configuration](https://github.com/0xNath/glpi-cmdb-drift/blob/v0.2.0/docs/img/config.png) — Discovery source endpoints & reconciliation rules

### 14. `glpi-onboarding` (`v0.2.0`)

- [HR Lifecycle Cases Portal](https://github.com/0xNath/glpi-onboarding/blob/v0.2.0/docs/img/cases-portal.png) — Arrivals, Departures & Mobility tracking with Vault & Approval gates
- [Preboarding Portal](https://github.com/0xNath/glpi-onboarding/blob/v0.2.0/docs/img/preboarding-portal.png) — Guided pre-arrival onboarding experience
- [Onboarding Configuration](https://github.com/0xNath/glpi-onboarding/blob/v0.2.0/docs/img/config.png) — Blueprints & signed n8n provisioning webhooks

### 15. `glpi-csat-pulse` (`v0.2.0`)

- [CSAT Pulse Dashboard](https://github.com/0xNath/glpi-csat-pulse/blob/v0.2.0/docs/img/pulse-dashboard.png) — Offline FR/EN sentiment analysis & VIP / negative-streak alerts
- [1-Click HMAC Vote Page](https://github.com/0xNath/glpi-csat-pulse/blob/v0.2.0/docs/img/vote-page.png) — Frictionless signed ticket satisfaction micro-survey
