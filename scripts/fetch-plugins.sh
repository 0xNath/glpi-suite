#!/usr/bin/env bash
# Fetch pinned GLPI plugins from the 0xNath/glpi-* suite into ./plugins/
# for mounting into the GLPI 12 demo container in compose.yaml.
#
# Usage:
#   ./scripts/fetch-plugins.sh                     # fetch all 15 GLPI plugins at pinned tags
#   ./scripts/fetch-plugins.sh realtime hive vault # fetch selected plugin keys
#   REF=master ./scripts/fetch-plugins.sh          # override all refs with master (or any branch/tag)
#   ./scripts/fetch-plugins.sh --list              # list available plugin keys & effective refs

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
PLUGINS_DIR="${PLUGINS_DIR:-${REPO_ROOT}/plugins}"
ORG_BASE_URL="${ORG_BASE_URL:-https://github.com/0xNath}"
REF_OVERRIDE="${REF:-}"

# Format: "<plugin_key>|<repo_name>|<git_ref>|<plugin_subdir>"
# Kept strictly in sync with catalog.json (enforced by scripts/validate.py).
declare -a PLUGIN_SPECS=(
  "realtime|glpi-realtime|v0.10.0|plugin"
  "documentaliste|glpi-documentaliste|v0.1.0|plugins/documentaliste"
  "hive|glpi-hive|v0.3.1|plugin"
  "approvalflow|glpi-approvalflow|v0.2.0|plugin"
  "vault|glpi-vault|v0.2.0|plugin"
  "warroom|glpi-warroom|v0.2.0|plugin"
  "chatbridge|glpi-chatbridge|v0.2.0|plugin"
  "runbooks|glpi-runbooks|v0.2.0|plugin"
  "wallboard|glpi-wallboard|v0.2.0|plugin"
  "oncall|glpi-oncall|v0.2.0|plugin"
  "siembridge|glpi-siem-bridge|v0.2.0|plugin"
  "changeguard|glpi-changeguard|v0.2.0|plugin"
  "cmdbdrift|glpi-cmdb-drift|v0.2.0|plugin"
  "onboarding|glpi-onboarding|v0.2.0|plugin"
  "csatpulse|glpi-csat-pulse|v0.2.0|plugin"
)

resolve_ref() {
  local default_ref="$1"
  if [[ -n "${REF_OVERRIDE}" ]]; then
    printf '%s' "${REF_OVERRIDE}"
  else
    printf '%s' "${default_ref}"
  fi
}

list_plugins() {
  printf '%-16s %-22s %-10s %s\n' "PLUGIN_KEY" "REPOSITORY" "REF" "SUBDIR"
  for spec in "${PLUGIN_SPECS[@]}"; do
    IFS='|' read -r key repo ref subdir <<< "${spec}"
    effective_ref="$(resolve_ref "${ref}")"
    printf '%-16s %-22s %-10s %s\n' "${key}" "${repo}" "${effective_ref}" "${subdir}"
  done
}

if [[ "${1:-}" == "--list" || "${1:-}" == "-l" ]]; then
  list_plugins
  exit 0
fi

if ! command -v git >/dev/null 2>&1; then
  echo "error: git is required to fetch plugins" >&2
  exit 1
fi

mkdir -p "${PLUGINS_DIR}"
TMP_DIR="$(mktemp -d)"
cleanup() {
  rm -rf "${TMP_DIR}"
}
trap cleanup EXIT

declare -a SELECTED=()
if [[ $# -gt 0 ]]; then
  SELECTED=("$@")
fi

is_selected() {
  local target="$1"
  if [[ ${#SELECTED[@]} -eq 0 ]]; then
    return 0
  fi
  local item
  for item in "${SELECTED[@]}"; do
    if [[ "${item}" == "${target}" ]]; then
      return 0
    fi
  done
  return 1
}

fetched=0
for spec in "${PLUGIN_SPECS[@]}"; do
  IFS='|' read -r key repo ref subdir <<< "${spec}"
  if ! is_selected "${key}"; then
    continue
  fi

  effective_ref="$(resolve_ref "${ref}")"
  dest="${PLUGINS_DIR}/${key}"
  url="${ORG_BASE_URL}/${repo}.git"
  clone_dir="${TMP_DIR}/${repo}"

  echo "==> Fetching ${repo} (${effective_ref}) -> plugins/${key}"
  git clone --depth 1 --branch "${effective_ref}" --quiet "${url}" "${clone_dir}"

  src="${clone_dir}/${subdir}"
  if [[ ! -d "${src}" ]]; then
    echo "error: expected plugin directory '${subdir}' not found in ${repo}" >&2
    exit 1
  fi

  rm -rf "${dest}"
  cp -a "${src}" "${dest}"
  fetched=$((fetched + 1))
done

if [[ "${fetched}" -eq 0 ]]; then
  echo "error: no matching plugin keys found; run '$0 --list' to see valid keys" >&2
  exit 1
fi

echo "Done: ${fetched} plugin(s) installed into ${PLUGINS_DIR}"
