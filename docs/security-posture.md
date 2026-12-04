# Security & Compliance Posture

This document consolidates the security architecture, automated CI invariants, and regulatory compliance mapping across all 16 repositories in `glpi-suite` (`v0.2.2`).

---

## 1. Automated Security Controls Across the Suite

### Strict Content Security Policy (CSP) & Permanent `security-and-csp` CI Gates
- Every browser-facing plugin in `glpi-suite` operates under `script-src 'self'` and `style-src 'self'` with **zero inline `<script>` tags**, **zero inline `on*=` event handlers**, **zero inline `style=` attributes** where prohibited, and **zero `eval` / `new Function`**.
- All 12 enterprise plugins (`v0.2.0`) plus `glpi-documentaliste` (`v0.1.0`), `glpi-hive` (`v0.3.1`), and `glpi-realtime` (`v0.10.0`) enforce a permanent **`security-and-csp`** CI gate that fails pull requests automatically if any inline JavaScript, unsafe sink, or raw secret pattern is introduced.

### Encrypted Secrets at Rest (`Hooks::SECURED_CONFIGS`)
- Every PHP plugin storing API tokens, webhook signing keys, or credentials registers those keys via `Glpi\Plugin\Hooks::SECURED_CONFIGS` so GLPI transparently encrypts them at rest using `GLPIKey` (`config/glpicrypt.key`).
- `glpi-vault` (`v0.2.0`) extends secret hygiene to ticket workflows using AEAD burn-after-reading ephemeral links — plaintext credentials never enter ticket descriptions, followups, databases, or logs.

### GLPI 12 `Firewall` Explicit Exemptions & Dual-Version CSRF Guards
- GLPI 12 enforces a default-authenticated `Glpi\Http\Firewall` across plugin legacy scripts.
- Public/unauthenticated endpoints (such as `glpi-wallboard` HMAC kiosk display, `glpi-csat-pulse` 1-click signed vote page, `glpi-vault` ephemeral reveal endpoint, and `glpi-onboarding` preboarding portal) explicitly register minimal `Firewall::STRATEGY_NO_CHECK` exemptions guarded by `class_exists(Firewall::class)` — never weakening authentication globally.
- Every plugin guards `Glpi\Plugin\Hooks::CSRF_COMPLIANT` registration with `if (defined(Hooks::class . '::CSRF_COMPLIANT'))`, preserving seamless compatibility across both GLPI 11 and GLPI 12.

### OWASP CSV Formula Neutralization
- All plugins exporting CSV reports (`glpi-documentaliste` DPO dashboard, `glpi-hive` FinOps reports, `glpi-siem-bridge` audit exports, `glpi-csat-pulse` survey exports) neutralize cells starting with `=`, `+`, `-`, `@`, `\t`, or `\r` per OWASP CSV Injection guidance before writing output.

### Zero-Egress Enforcement (`NoNetworkEgressTest`)
- `glpi-documentaliste` (`v0.1.0`) executes Tesseract OCR, `.eml` parsing, and Secret/RGPD Guard inspection strictly locally with **zero outbound network calls**, enforced in CI by `NoNetworkEgressTest`.
- `glpi-vault`, `glpi-wallboard`, `glpi-changeguard`, and `glpi-csat-pulse` also operate with zero external egress by design.

### Sovereign Lock Circuit Breaker & Valkey ACL Isolation (`glpi-hive`)
- `glpi-hive` (`v0.3.1`) enforces a **Sovereign Lock** circuit breaker that blocks restricted/confidential payloads from ever being routed to external cloud LLM endpoints, forcing local Ollama/vLLM execution or failing closed.
- At the message-bus layer, `glpi-hive` connects to Valkey 9.0 under a dedicated least-privilege `rt-ai` ACL (`~ai:*`, `~rt:d:*`, `~rt:dl:*`, `&ai:*`, `&rt:dc`) and is explicitly denied `rt:s:*` (user sessions) and `rt:g:*` (access grants).
- Retrieval-Augmented Generation (BM25 + RRF hybrid RAG) and the Rust ACL-scoped cache enforce GLPI entity, group, and profile ACLs **before** any chunk enters an LLM prompt.

### Memory-Safe Rust Daemons & Hardened Containers
- `glpi-realtime` (`v0.10.0`), `glpi-hive` (`v0.3.1`), and `glpi-agent-rs` (`v0.4.0`) all compile with `#![forbid(unsafe_code)]`.
- `glpi-agent-rs` (`v0.4.0`) supports mutual TLS (mTLS), dual-mode GLPI + native `ferrum-itsm` HMAC telemetry, ships a PEM certificate expiry watchdog, exposes **no remote shell** (only typed read-only probes including `/sys/block` and UDP sockets), and builds into a distroless non-root container (`UID 65532`, `read_only: true`, `cap_drop: [ALL]`, `no-new-privileges:true`).
- `glpi-realtime` provides zero-PII client diagnostics/RTT telemetry and graceful drain via `/readyz`.

### Human-in-the-Loop (HITL) Gates & Unconditional Secret Scrubbing
- Mutating operations in `glpi-hive`, `glpi-runbooks`, `glpi-onboarding`, `glpi-approvalflow`, and `glpi-changeguard` require explicit human approval in GLPI before triggering HMAC-signed n8n webhooks or state transitions.
- `glpi-siem-bridge` (`v0.2.0`) routes every outbound audit event through an unconditional `SecretScrubber` before emitting JSON, CEF, RFC 5424 Syslog, or Dynatrace Grail payloads.

---

## 2. Regulatory & Framework Compliance Mapping

| Framework | Relevant Clauses / Articles | Suite Controls & Plugins |
|---|---|---|
| **NIS2 Directive (EU 2022/2555)** | Art. 21(2)(b) Incident handling; Art. 21(2)(c) Business continuity; Art. 21(2)(d) Supply-chain & vulnerability handling; Art. 21(2)(h) Cryptography; Art. 21(2)(i) Access control & asset management | `glpi-warroom` + `glpi-oncall` (24h/72h crisis response & escalation); `glpi-siem-bridge` (centralized scrubbed audit logs); `glpi-changeguard` + `glpi-approvalflow` (governed change control & emergency waivers); `glpi-cmdb-drift` + `glpi-agent-rs` (asset inventory, Shadow IT & cert watchdog); `glpi-vault` + `Hooks::SECURED_CONFIGS` (AEAD & `GLPIKey` encryption) |
| **ISO/IEC 27001:2022** | A.5.15 Access control; A.5.24–A.5.28 Incident management; A.8.9 Configuration management; A.8.15 Logging; A.8.24 Use of cryptography; A.8.32 Change management | GLPI-first ACL enforcement & Valkey `rt-ai` isolation; `glpi-warroom` & `glpi-runbooks` (repeatable incident response); `glpi-cmdb-drift` (configuration drift detection); `glpi-siem-bridge` (tamper-evident SIEM forwarding); `glpi-vault` & mTLS in `glpi-agent-rs`; `glpi-changeguard` + `glpi-approvalflow` (CAB dossiers & DAG approvals) |
| **SOC 2 (Trust Services Criteria)** | CC6.1 Logical access; CC6.6–CC6.7 Transmission & secret protection; CC7.2–CC7.4 System monitoring & incident response; CC8.1 Change management | Strict CSP + `security-and-csp` CI gates + GLPI 12 `Firewall` exemptions; `glpi-vault` zero-plaintext sharing + `glpi-chatbridge` private-never-leaks-to-public invariant; `glpi-realtime` + `glpi-wallboard` + `glpi-siem-bridge` monitoring; `glpi-changeguard` + `glpi-approvalflow` + `glpi-runbooks` audited change lifecycle |
| **RGPD / GDPR (EU 2016/679)** | Art. 5(1)(c) Data minimization; Art. 25 Privacy by design & default; Art. 32 Security of processing; Art. 33 Breach readiness | `glpi-documentaliste` (zero-egress local OCR, Secret/RGPD Guard with 1-click Redact & Submit, DPO compliance dashboard); `glpi-hive` (Sovereign Lock circuit breaker, ACL-before-LLM RAG, local Ollama/vLLM routing); `glpi-vault` (burn-after-reading credentials); `glpi-onboarding` (governed HR joiner/mover/leaver access revocation); `glpi-csat-pulse` (offline FR/EN sentiment with zero third-party egress) |
