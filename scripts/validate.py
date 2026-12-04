#!/usr/bin/env python3
"""Validate glpi-suite catalog, version sync across README/docs/scripts/compose, and safety."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlparse

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
EXPECTED_PROJECT_COUNT = 16
EXPECTED_PHP_PLUGIN_COUNT = 15

# Pre-1.0 semver policy: every suite version is 0.x.y and every project tag is v0.x.y.
SUITE_VERSION_RE = re.compile(r"^0\.\d+\.\d+$")
PROJECT_TAG_RE = re.compile(r"^v0\.\d+\.\d+$")

REQUIRED_PROJECT_FIELDS = {
    "name",
    "plugin_key",
    "plugin_subdir",
    "repo_url",
    "latest_tag",
    "license",
    "stack",
    "glpi_compatibility",
    "has_server",
    "summary",
    "integrations",
    "screenshots",
    "security",
}

REQUIRED_SECURITY_FIELDS = {
    "strict_csp",
    "secured_configs",
    "csrf_compliant_guarded",
    "zero_egress",
    "hitl_gates",
    "compliance",
}

SENSITIVE_ENV_KEYWORDS = ("PASSWORD", "SECRET", "TOKEN", "API_KEY", "PRIVATE_KEY")

PLUGIN_SPEC_RE = re.compile(r'"([a-z0-9_-]+)\|([a-z0-9_-]+)\|([^"|]+)\|([^"|]+)"')


def fail(errors: list[str], msg: str) -> None:
    errors.append(msg)


def validate_catalog(errors: list[str]) -> list[dict]:
    catalog_path = REPO_ROOT / "catalog.json"
    if not catalog_path.is_file():
        fail(errors, "catalog.json is missing")
        return []

    try:
        data = json.loads(catalog_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        fail(errors, f"catalog.json is not valid JSON: {exc}")
        return []

    suite_version = data.get("version", "")
    if not isinstance(suite_version, str) or not SUITE_VERSION_RE.match(suite_version):
        fail(
            errors,
            f"catalog.json: suite version '{suite_version}' must match 0.x.y (no 1.0.0 pre-prod tags)",
        )

    projects = data.get("projects")
    if not isinstance(projects, list):
        fail(errors, "catalog.json: 'projects' must be a list")
        return []

    if len(projects) != EXPECTED_PROJECT_COUNT:
        fail(
            errors,
            f"catalog.json: expected {EXPECTED_PROJECT_COUNT} projects, found {len(projects)}",
        )

    seen_names: set[str] = set()
    seen_keys: set[str] = set()
    all_names = {p.get("name") for p in projects if isinstance(p, dict)}

    for idx, proj in enumerate(projects):
        if not isinstance(proj, dict):
            fail(errors, f"catalog.json: project[{idx}] must be an object")
            continue

        missing = REQUIRED_PROJECT_FIELDS - set(proj.keys())
        if missing:
            fail(errors, f"catalog.json: project[{idx}] missing fields: {sorted(missing)}")

        name = proj.get("name", "")
        if not isinstance(name, str) or not name.startswith("glpi-"):
            fail(errors, f"catalog.json: invalid project name '{name}'")
        elif name in seen_names:
            fail(errors, f"catalog.json: duplicate project name '{name}'")
        else:
            seen_names.add(name)

        tag = proj.get("latest_tag", "")
        if not isinstance(tag, str) or not PROJECT_TAG_RE.match(tag):
            fail(
                errors,
                f"catalog.json: {name} latest_tag '{tag}' must match v0.x.y (no 1.0.0 or floating branch)",
            )

        pkey = proj.get("plugin_key")
        if pkey is not None:
            if not isinstance(pkey, str) or not pkey:
                fail(errors, f"catalog.json: {name} has invalid plugin_key '{pkey}'")
            elif pkey in seen_keys:
                fail(errors, f"catalog.json: duplicate plugin_key '{pkey}'")
            else:
                seen_keys.add(pkey)

        url = proj.get("repo_url", "")
        parsed = urlparse(url) if isinstance(url, str) else None
        if not parsed or parsed.scheme != "https" or parsed.netloc != "github.com":
            fail(errors, f"catalog.json: {name} has invalid repo_url '{url}'")
        elif not parsed.path.startswith("/0xNath/"):
            fail(errors, f"catalog.json: {name} repo_url must be under /0xNath/: '{url}'")

        stack = proj.get("stack")
        if not isinstance(stack, list) or not stack:
            fail(errors, f"catalog.json: {name} must have a non-empty stack list")

        compat = proj.get("glpi_compatibility")
        if compat != ["11", "12"]:
            fail(errors, f"catalog.json: {name} must support GLPI ['11', '12'], got {compat}")

        integrations = proj.get("integrations", [])
        if not isinstance(integrations, list):
            fail(errors, f"catalog.json: {name} integrations must be a list")
        else:
            for target in integrations:
                if target not in all_names:
                    fail(
                        errors,
                        f"catalog.json: {name} references unknown integration '{target}'",
                    )

        screenshots = proj.get("screenshots")
        if not isinstance(screenshots, list):
            fail(errors, f"catalog.json: {name} screenshots must be a list")

        sec = proj.get("security")
        if not isinstance(sec, dict):
            fail(errors, f"catalog.json: {name} missing security object")
        else:
            sec_missing = REQUIRED_SECURITY_FIELDS - set(sec.keys())
            if sec_missing:
                fail(
                    errors,
                    f"catalog.json: {name} security missing fields: {sorted(sec_missing)}",
                )

    return projects


def validate_readme(projects: list[dict], errors: list[str]) -> None:
    readme_path = REPO_ROOT / "README.md"
    if not readme_path.is_file():
        fail(errors, "README.md is missing")
        return

    content = readme_path.read_text(encoding="utf-8")
    for proj in projects:
        name = proj.get("name", "")
        url = proj.get("repo_url", "")
        tag = proj.get("latest_tag", "")
        if name and name not in content:
            fail(errors, f"README.md does not mention project '{name}'")
        if url and url not in content:
            fail(errors, f"README.md does not link to '{url}'")
        # Verify the catalog table row in README.md matches the exact latest_tag.
        row_pattern = re.compile(
            rf"\|\s*\[{re.escape(name)}\]\({re.escape(url)}\)\s*\|\s*`{re.escape(tag)}`\s*\|"
        )
        if not row_pattern.search(content):
            fail(
                errors,
                f"README.md catalog table for '{name}' is out of sync with catalog.json latest_tag '{tag}'",
            )


def validate_docs(projects: list[dict], errors: list[str]) -> None:
    compat_path = REPO_ROOT / "docs" / "compatibility-matrix.md"
    if not compat_path.is_file():
        fail(errors, "docs/compatibility-matrix.md is missing")
    else:
        compat_text = compat_path.read_text(encoding="utf-8")
        for proj in projects:
            name = proj.get("name", "")
            tag = proj.get("latest_tag", "")
            row_re = re.compile(
                rf"\|\s*`{re.escape(name)}`[^|\n]*\|[^|\n]*\|[^|\n]*\|\s*`{re.escape(tag)}`\s*\|"
            )
            if not row_re.search(compat_text):
                fail(
                    errors,
                    f"docs/compatibility-matrix.md for '{name}' is out of sync with latest_tag '{tag}'",
                )

    gallery_path = REPO_ROOT / "docs" / "screenshots-gallery.md"
    if not gallery_path.is_file():
        fail(errors, "docs/screenshots-gallery.md is missing")
    else:
        gallery_text = gallery_path.read_text(encoding="utf-8")
        for proj in projects:
            name = proj.get("name", "")
            tag = proj.get("latest_tag", "")
            for shot in proj.get("screenshots", []) or []:
                expected_url = f"https://github.com/0xNath/{name}/blob/{tag}/{shot}"
                if expected_url not in gallery_text:
                    fail(
                        errors,
                        f"docs/screenshots-gallery.md missing screenshot link '{expected_url}'",
                    )

    posture_path = REPO_ROOT / "docs" / "security-posture.md"
    if not posture_path.is_file() or not posture_path.read_text(encoding="utf-8").strip():
        fail(errors, "docs/security-posture.md is missing or empty")


def extract_host_port(port_entry: object) -> int | None:
    """Extract numeric host port from a Docker/Podman Compose port entry."""
    if isinstance(port_entry, dict):
        pub = port_entry.get("published")
        return int(pub) if pub is not None and str(pub).isdigit() else None

    if not isinstance(port_entry, str):
        return None

    # Resolve ${VAR:-DEFAULT} expressions to their default value for port inspection.
    resolved = re.sub(r"\$\{[^:}]+:-([0-9]+)\}", r"\1", port_entry)
    parts = resolved.split(":")
    if len(parts) == 3:
        host_part = parts[1]
    elif len(parts) == 2:
        host_part = parts[0]
    else:
        return None

    if host_part.isdigit():
        return int(host_part)
    return None


def validate_compose(projects: list[dict], errors: list[str]) -> None:
    compose_path = REPO_ROOT / "compose.yaml"
    if not compose_path.is_file():
        fail(errors, "compose.yaml is missing")
        return

    try:
        data = yaml.safe_load(compose_path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        fail(errors, f"compose.yaml is not valid YAML: {exc}")
        return

    if not isinstance(data, dict) or not isinstance(data.get("services"), dict):
        fail(errors, "compose.yaml must define a top-level 'services' mapping")
        return

    services = data["services"]
    required_services = {"db", "valkey", "glpi", "glpi-realtime", "glpi-hive"}
    missing_services = required_services - set(services.keys())
    if missing_services:
        fail(errors, f"compose.yaml missing required services: {sorted(missing_services)}")

    tags_by_name = {p["name"]: p["latest_tag"] for p in projects if "name" in p and "latest_tag" in p}
    for daemon_svc in ("glpi-realtime", "glpi-hive", "glpi-agent-rs"):
        svc_cfg = services.get(daemon_svc)
        expected_tag = tags_by_name.get(daemon_svc)
        if isinstance(svc_cfg, dict) and expected_tag:
            image = str(svc_cfg.get("image", ""))
            if f":{expected_tag}" not in image:
                fail(
                    errors,
                    f"compose.yaml: service '{daemon_svc}' image '{image}' does not match catalog.json tag '{expected_tag}'",
                )

    for svc_name, svc in services.items():
        if not isinstance(svc, dict):
            continue

        # Verify all published host ports are >= 1024 (rootless Podman safe).
        for port_entry in svc.get("ports", []) or []:
            host_port = extract_host_port(port_entry)
            if host_port is None:
                fail(
                    errors,
                    f"compose.yaml: service '{svc_name}' has unparseable port '{port_entry}'",
                )
            elif host_port < 1024:
                fail(
                    errors,
                    f"compose.yaml: service '{svc_name}' publishes privileged port {host_port} (< 1024)",
                )

        # Verify no hardcoded secrets in environment variables.
        env = svc.get("environment") or {}
        if isinstance(env, dict):
            env_items = list(env.items())
        elif isinstance(env, list):
            env_items = [tuple(item.split("=", 1)) for item in env if "=" in item]
        else:
            env_items = []

        for key, val in env_items:
            key_upper = str(key).upper()
            if any(tok in key_upper for tok in SENSITIVE_ENV_KEYWORDS):
                val_str = str(val or "").strip()
                if not val_str.startswith("${") or not val_str.endswith("}"):
                    fail(
                        errors,
                        f"compose.yaml: service '{svc_name}' env '{key}' must reference an env variable (no hardcoded secret)",
                    )


def validate_shell_scripts(projects: list[dict], errors: list[str]) -> None:
    script_path = REPO_ROOT / "scripts" / "fetch-plugins.sh"
    if not script_path.is_file():
        fail(errors, "scripts/fetch-plugins.sh is missing")
        return

    res = subprocess.run(
        ["bash", "-n", str(script_path)],
        capture_output=True,
        text=True,
        check=False,
    )
    if res.returncode != 0:
        fail(errors, f"bash -n scripts/fetch-plugins.sh failed: {res.stderr.strip()}")

    script_text = script_path.read_text(encoding="utf-8")
    specs = {
        key: (repo, ref, subdir)
        for key, repo, ref, subdir in PLUGIN_SPEC_RE.findall(script_text)
    }

    expected_plugins = [p for p in projects if p.get("plugin_key")]
    if len(specs) != EXPECTED_PHP_PLUGIN_COUNT or len(specs) != len(expected_plugins):
        fail(
            errors,
            f"scripts/fetch-plugins.sh defines {len(specs)} plugins, expected {len(expected_plugins)}",
        )

    for proj in expected_plugins:
        pkey = proj["plugin_key"]
        name = proj["name"]
        tag = proj["latest_tag"]
        subdir = proj["plugin_subdir"]
        if pkey not in specs:
            fail(errors, f"scripts/fetch-plugins.sh missing plugin_key '{pkey}' ({name})")
            continue
        repo, ref, spec_subdir = specs[pkey]
        if (repo, ref, spec_subdir) != (name, tag, subdir):
            fail(
                errors,
                f"scripts/fetch-plugins.sh entry for '{pkey}' is ({repo}, {ref}, {spec_subdir}), "
                f"expected ({name}, {tag}, {subdir}) from catalog.json",
            )


def main() -> int:
    errors: list[str] = []
    projects = validate_catalog(errors)
    validate_readme(projects, errors)
    validate_docs(projects, errors)
    validate_compose(projects, errors)
    validate_shell_scripts(projects, errors)

    if errors:
        print("VALIDATION FAILED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    total_shots = sum(len(p.get("screenshots", [])) for p in projects)
    print(
        f"OK: catalog.json ({len(projects)} projects, all v0.x.y), README.md & compatibility-matrix.md sync, "
        f"screenshots-gallery.md ({total_shots} live screenshots), security-posture.md, "
        "compose.yaml (rootless ports >= 1024, zero secrets, daemon tags synced), "
        "and scripts/fetch-plugins.sh (syntax + 15 pinned tags synced) all passed."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
