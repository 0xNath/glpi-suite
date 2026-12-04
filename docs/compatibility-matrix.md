# Compatibility & Security Matrix

This document summarizes runtime compatibility, plugin keys, packaging layouts, and security invariants across all 16 repositories in `glpi-suite` (`v0.2.0`).

## Runtime & Packaging Matrix

| Repository | Plugin Key | Plugin Subdir | Latest Tag | GLPI | Min PHP | Rust Daemon / CLI | License |
|---|---|---|---|---|---|---|---|
| `glpi-realtime` | `realtime` | `plugin/` | `v0.10.0` | 11 \| 12 | 8.2 | Yes (`glpi-realtime`) | GPL-3.0-or-later |
| `glpi-documentaliste` | `documentaliste` | `plugins/documentaliste/` | `v0.1.0` | 11 \| 12 | 8.2 | No (Tesseract optional) | MIT |
| `glpi-hive` | `hive` | `plugin/` | `v0.3.0` | 11 \| 12 | 8.2 | Yes (`glpi-hive`) | GPL-3.0-or-later |
| `glpi-agent-rs` | *(standalone)* | *(none)* | `v0.3.0` | 11 \| 12 | N/A | Yes (`glpi-agent-rs`) | GPL-3.0-or-later |
| `glpi-approvalflow` | `approvalflow` | `plugin/` | `v0.2.0` | 11 \| 12 | 8.2 | No | GPL-3.0-or-later |
| `glpi-vault` | `vault` | `plugin/` | `v0.2.0` | 11 \| 12 | 8.2 | No | GPL-3.0-or-later |
| `glpi-warroom` | `warroom` | `plugin/` | `v0.2.0` | 11 \| 12 | 8.2 | No | GPL-3.0-or-later |
| `glpi-chatbridge` | `chatbridge` | `plugin/` | `v0.2.0` | 11 \| 12 | 8.2 | No | GPL-3.0-or-later |
| `glpi-runbooks` | `runbooks` | `plugin/` | `v0.2.0` | 11 \| 12 | 8.2 | No | GPL-3.0-or-later |
| `glpi-wallboard` | `wallboard` | `plugin/` | `v0.2.0` | 11 \| 12 | 8.2 | No | GPL-3.0-or-later |
| `glpi-oncall` | `oncall` | `plugin/` | `v0.2.0` | 11 \| 12 | 8.2 | No | GPL-3.0-or-later |
| `glpi-siem-bridge` | `siembridge` | `plugin/` | `v0.2.0` | 11 \| 12 | 8.2 | No | GPL-3.0-or-later |
| `glpi-changeguard` | `changeguard` | `plugin/` | `v0.2.0` | 11 \| 12 | 8.2 | No | GPL-3.0-or-later |
| `glpi-cmdb-drift` | `cmdbdrift` | `plugin/` | `v0.2.0` | 11 \| 12 | 8.2 | No | GPL-3.0-or-later |
| `glpi-onboarding` | `onboarding` | `plugin/` | `v0.2.0` | 11 \| 12 | 8.2 | No | GPL-3.0-or-later |
| `glpi-csat-pulse` | `csatpulse` | `plugin/` | `v0.2.0` | 11 \| 12 | 8.2 | No | GPL-3.0-or-later |

## Security Controls Matrix

| Repository | Strict CSP & CI Gate | `SECURED_CONFIGS` | `CSRF_COMPLIANT` Guarded | Zero Egress | HITL Gate | Compliance Scope |
|---|---|---|---|---|---|---|
| `glpi-realtime` | Yes | Yes | Yes | No (WS/Valkey) | No | ISO-27001, NIS2, SOC-2 |
| `glpi-documentaliste` | Yes | Yes | Yes | **Yes** (`NoNetworkEgressTest`) | Yes | RGPD, ISO-27001, NIS2, SOC-2 |
| `glpi-hive` | Yes | Yes | Yes | Optional (Sovereign Lock / local LLM) | **Yes** | RGPD, ISO-27001, NIS2, SOC-2 |
| `glpi-agent-rs` | N/A (`#![forbid(unsafe_code)]`) | N/A (mTLS) | N/A | No (GLPI/WS) | No | ISO-27001, NIS2, SOC-2 |
| `glpi-approvalflow` | Yes | Yes | Yes | No (optional Hive) | **Yes** | ISO-27001, NIS2, SOC-2 |
| `glpi-vault` | Yes | Yes | Yes | **Yes** | No | RGPD, ISO-27001, NIS2, SOC-2 |
| `glpi-warroom` | Yes | Yes | Yes | No (optional bridges) | No | ISO-27001, NIS2, SOC-2 |
| `glpi-chatbridge` | Yes | Yes | Yes | No (chat APIs) | No | RGPD, ISO-27001, NIS2, SOC-2 |
| `glpi-runbooks` | Yes | Yes | Yes | No (n8n webhooks) | **Yes** | ISO-27001, NIS2, SOC-2 |
| `glpi-wallboard` | Yes | Yes | Yes | **Yes** | No | ISO-27001, NIS2, SOC-2 |
| `glpi-oncall` | Yes | Yes | Yes | No (escalations) | No | ISO-27001, NIS2, SOC-2 |
| `glpi-siem-bridge` | Yes | Yes | Yes | No (SIEM sinks) | No | RGPD, ISO-27001, NIS2, SOC-2 |
| `glpi-changeguard` | Yes | Yes | Yes | **Yes** | **Yes** | ISO-27001, NIS2, SOC-2 |
| `glpi-cmdb-drift` | Yes | Yes | Yes | No (Dynatrace API) | No | ISO-27001, NIS2, SOC-2 |
| `glpi-onboarding` | Yes | Yes | Yes | No (n8n webhooks) | **Yes** | RGPD, ISO-27001, NIS2, SOC-2 |
| `glpi-csat-pulse` | Yes | Yes | Yes | **Yes** | No | RGPD, ISO-27001, SOC-2 |

## GLPI 11 vs GLPI 12 Notes

- **Hook constants**: GLPI 12 introduced `Glpi\Plugin\Hooks::CSRF_COMPLIANT`. Every plugin in the suite guards registration with `if (defined(Hooks::class . '::CSRF_COMPLIANT'))` so the exact same release runs cleanly on both GLPI 11 and GLPI 12.
- **GLPI 12 Firewall**: Public/anonymous plugin endpoints (kiosk wallboard, burn-after-reading vault, 1-click CSAT survey, preboarding portal) explicitly register their strategy via `Glpi\Http\Firewall::addPluginStrategyForLegacyScripts()` when running on GLPI 12.
- **Database migrations**: Plugins use GLPI's `Migration` API (`addField`, `createTable`, `addKey`) and never execute raw destructive SQL on upgrade.
- **Valkey**: `glpi-realtime` and `glpi-hive` require Valkey `>= 9.0` (hash-field TTLs and keyspace notifications `Kgx`).

For deeper security details, see [`security-posture.md`](security-posture.md).
