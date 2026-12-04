# Cross-Plugin Integrations Map

Every plugin in `glpi-suite` is **standalone and fail-open**. When sibling plugins are installed and activated in the same GLPI instance, they discover one another via GLPI's `Plugin::isPluginActive()` or shared Valkey channels and unlock end-to-end operational workflows.

## Key Integration Patterns

### 1. Real-Time Collaboration + AI Assistance (`glpi-realtime` + `glpi-hive` + `glpi-documentaliste`)
- `glpi-hive` streams LLM tokens live into `glpi-realtime` Shared drafts v2 via the restricted `rt-ai` Valkey ACL (`rt:d:*`, `rt:dl:*`, `rt:dc`).
- Technicians review, edit, and click **Take over** before anything is sent to the requester.
- When `glpi-documentaliste` is installed, `glpi-hive` reuses its local OCR/text extraction and unconditionally runs `SensitiveContentDetector::redact()` before indexing documents or building LLM prompts.

### 2. Major Incident Response (`glpi-warroom` + `glpi-oncall` + `glpi-chatbridge` + `glpi-wallboard` + `glpi-realtime`)
- A SEV1 incident opened in `glpi-warroom` resolves the active on-call responder from `glpi-oncall`, opens a bridged crisis channel via `glpi-chatbridge` (enforcing the private-never-leaks-to-public invariant and secret redaction), updates live TV tiles in `glpi-wallboard`, and pushes real-time timeline updates through `glpi-realtime`.
- Post-mortem exports pass through redaction guards so credentials and PII never leak into published reports.

### 3. Governed Change & CMDB Operations (`glpi-changeguard` + `glpi-approvalflow` + `glpi-cmdb-drift` + `glpi-agent-rs` + `glpi-runbooks`)
- `glpi-agent-rs` reports native GLPI JSON inventory and live WebSocket telemetry.
- `glpi-cmdb-drift` compares GLPI CMDB items against Dynatrace entities and `glpi-agent-rs` snapshots to flag Shadow IT and configuration drift on the Business Service Impact Map.
- `glpi-changeguard` evaluates freeze windows, CI collisions, and deterministic 0–100 risk scores, routing high-risk changes or emergency waivers through `glpi-approvalflow` DAGs and attaching executable `glpi-runbooks` checklists.

### 4. Zero-Plaintext HR Lifecycle (`glpi-onboarding` + `glpi-vault` + `glpi-approvalflow` + `glpi-runbooks`)
- `glpi-onboarding` orchestrates Arrivals, Departures, and Mobility blueprints.
- Sensitive initial credentials are shared exclusively via `glpi-vault` AEAD burn-after-reading links (zero plaintext in tickets, DB, or logs).
- Access grants route through `glpi-approvalflow` and trigger HMAC-signed n8n provisioning webhooks only after HITL approval.

### 5. Customer Signal & NOC Visibility (`glpi-csat-pulse` + `glpi-realtime` + `glpi-wallboard` + `glpi-chatbridge`)
- `glpi-csat-pulse` collects 1-click HMAC micro-surveys and computes offline FR/EN sentiment.
- Negative streaks or VIP detractors emit weak-signal alerts over `glpi-realtime`, surface on `glpi-wallboard`, and notify leads via `glpi-chatbridge`.

### 6. Unified Compliance & SIEM Auditing (`glpi-siem-bridge` + All Plugins)
- Every plugin emits structured audit events that `glpi-siem-bridge` normalizes into a unified NIS2/ISO-27001 schema.
- All outbound payloads pass through an unconditional `SecretScrubber` before delivery to JSON, CEF, RFC 5424 Syslog, or Dynatrace Grail sinks.
