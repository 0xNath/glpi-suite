# Stack Configuration Files

This directory holds configuration templates mounted read-only into the
`glpi-suite` demo stack (`compose.yaml`).

## `valkey.conf`

Minimal Valkey 9.0 configuration used by `glpi-realtime` and `glpi-hive`:

- **`notify-keyspace-events Kgx`**: enables keyspace and expiration events so
  `glpi-realtime` immediately disconnects WebSocket clients when a GLPI session
  logs out or expires.
- **`appendonly yes` & `save 60 1`**: persists queued AI jobs (`ai:jobs`) and
  shared drafts across container restarts.
- **`maxmemory-policy noeviction`**: avoids silently dropping active session
  grants or queued jobs under memory pressure.

### Hardening Valkey for Production

In production, never run Valkey without authentication and ACL isolation:

1. Enable a Valkey ACL file separating:
   - The GLPI PHP + `glpi-realtime` user (access to `rt:*` keys/channels).
   - The dedicated `rt-ai` user for `glpi-hive`, restricted strictly to
     `~ai:*`, `~rt:d:*`, `~rt:dl:*`, `&ai:*`, and `&rt:dc` (never `rt:s:*` or
     `rt:g:*`). See `glpi-hive/deploy/examples/valkey-rt-ai.acl`.
2. Bind Valkey to a Unix domain socket or an internal-only network with TLS and
   never publish port `6379` to the host.
