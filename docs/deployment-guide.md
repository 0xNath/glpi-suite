# Deployment & Hardening Guide

The [`compose.yaml`](../compose.yaml) in this repository is designed for **local evaluation and demos** (rootless Podman Compose or Docker Compose, loopback-only non-privileged ports). Before deploying `glpi-suite` to production, apply the hardening steps below.

## 1. TLS Reverse Proxy & Origin Enforcement

- Terminate HTTPS at a reverse proxy (Caddy, Nginx, HAProxy, or Traefik) and proxy `/ws` to `glpi-realtime:8090` and `/` to GLPI.
- Set `GLPI_RT_SECURITY__ALLOWED_ORIGINS` strictly to your production HTTPS origin(s), e.g. `["https://glpi.example.org"]`.
- Never publish `glpi-realtime` (`8090`), `glpi-hive` (`8082`), `valkey` (`6379`), or `db` (`3306`) directly to public interfaces.

## 2. Valkey ACL Isolation

In production, configure a Valkey ACL file and disable the `default` user:

- **GLPI PHP + `glpi-realtime` user**: permitted on `~rt:*` and `&rt:*`.
- **`glpi-hive` (`rt-ai`) user**: restricted strictly to `~ai:*`, `~rt:d:*`, `~rt:dl:*`, `&ai:*`, and `&rt:dc`. Explicitly deny `rt:s:*` and `rt:g:*` so a compromised AI worker can never forge GLPI sessions or access grants.

See `glpi-hive/deploy/examples/valkey-rt-ai.acl` for the reference ACL definition.

## 3. Container Hardening

- Run rootless containers where possible (`read_only: true`, `cap_drop: [ALL]`, `security_opt: ["no-new-privileges:true"]`).
- On rootless Podman, keep all published host ports `>= 1024` and Unix socket paths under 108 bytes.
- Pin container images to explicit release tags or digests rather than `:latest`.

## 4. Secret Management & Backups

- Never commit `.env` files or plaintext tokens. Inject secrets via your orchestrator's secret store (systemd `LoadCredential`, Podman secrets, Kubernetes Secrets, or Vault).
- Back up:
  1. MariaDB (`glpi` database).
  2. GLPI `/var/glpi` volume (especially `config/glpicrypt.key` — losing this key makes `Hooks::SECURED_CONFIGS` values and `glpi-documentaliste` encrypted records unreadable).
  3. Valkey RDB/AOF snapshots if preserving queued `ai:jobs` across restores.

## 5. Observability & Auditing

- Scrape `glpi-realtime`'s `/metrics` endpoint from Prometheus or Dynatrace (on an internal network only).
- Enable `glpi-siem-bridge` to forward scrubbed NIS2/ISO-27001 audit events to your central SIEM or Dynatrace Grail.
