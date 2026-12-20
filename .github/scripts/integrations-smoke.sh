#!/usr/bin/env bash
# Integrations smoke test: everything the website advertises must be switched on in production.
#
# Every page frontend/open-planning-poker-website/pages/planning-poker-for-<slug>.html needs a check_<slug>
# function below (dashes become underscores), so a new integration page cannot go out without a check.
# Run from the repository root:  bash .github/scripts/integrations-smoke.sh
# Needs curl and python3 (or python). Exit code 1 when a check fails.
set -u

GATEWAY="${OPP_GATEWAY:-https://gateway.openplanningpoker.com/graphql}"
GAME_ENGINE="${OPP_GAME_ENGINE:-https://ge.openplanningpoker.com}"
APP="${OPP_APP:-https://app.openplanningpoker.com}"
TEAMS_ZIP="${OPP_TEAMS_ZIP:-https://github.com/bokunda/open-planning-poker/releases/latest/download/open-planning-poker-teams.zip}"
PAGES="frontend/open-planning-poker-website/pages"

PY=; for c in python3 python; do if "$c" -c "" 2>/dev/null; then PY=$c; break; fi; done
[ -n "$PY" ] || { echo "python3 is needed"; exit 2; }

failures=()
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

ok()   { echo "OK   $1"; }
fail() { echo "FAIL $1"; failures+=("$1"); }

# curl with retries: prints the HTTP status, the body goes to $1.
fetch() {
  local out="$1"; shift
  local status
  for attempt in 1 2 3; do
    status=$(curl -sS -o "$out" -w "%{http_code}" --max-time 20 "$@" || echo "000")
    [ "${status:0:1}" = "2" ] || [ "${status:0:1}" = "3" ] && break
    sleep 5
  done
  echo "$status"
}

# ---- What the server has switched on (anonymous GraphQL; no sign-in needed) ----
status=$(fetch "$tmp/graphql.json" -X POST -H "Content-Type: application/json" \
  --data '{"query":"{ jiraConnection { enabled } trackers { provider enabled } }"}' "$GATEWAY")
if [ "$status" != "200" ]; then
  fail "GraphQL gateway: HTTP $status"
fi

# enabled <jira|github|linear|azure-devops>: prints true, false or missing
enabled() {
  "$PY" - "$tmp/graphql.json" "$1" <<'PY'
import json, sys
try:
    data = json.load(open(sys.argv[1], encoding="utf-8"))["data"]
except Exception:
    print("missing"); sys.exit()
name = sys.argv[2]
if name == "jira":
    print(str((data.get("jiraConnection") or {}).get("enabled", "missing")).lower()); sys.exit()
match = [t for t in data.get("trackers") or [] if t.get("provider") == name]
print(str(match[0]["enabled"]).lower() if match else "missing")
PY
}

check_tracker() {
  local provider="$1" label="$2" state
  state=$(enabled "$provider")
  if [ "$state" = "true" ]; then ok "$label is enabled"
  else fail "$label is advertised on the website but not enabled ($state): set its secrets and run Deploy OPP"; fi
}

check_jira()         { check_tracker jira "Jira"; }
check_github()       { check_tracker github "GitHub"; }
check_linear()       { check_tracker linear "Linear"; }
check_azure_devops() { check_tracker azure-devops "Azure DevOps"; }

# ---- Slack: the install link must send people to Slack's consent page with our app ----
check_slack() {
  local location
  location=$(curl -sS -o /dev/null -w "%{http_code} %{redirect_url}" --max-time 20 "$GAME_ENGINE/integrations/slack/install" || echo "000")
  case "$location" in
    "302 https://slack.com/oauth/v2/authorize?client_id="*) ok "Slack install link redirects to Slack" ;;
    "404 "*) fail "Slack install link answers 404: the SLACK_* secrets are not set on the Game Engine" ;;
    *) fail "Slack install link: unexpected answer '$location'" ;;
  esac
}

# ---- Microsoft Teams: the package download, its version, the tab page and framing ----
check_microsoft_teams() {
  local status
  status=$(fetch "$tmp/teams.zip" -L "$TEAMS_ZIP")
  if [ "$status" != "200" ]; then
    fail "Teams package download ($TEAMS_ZIP): HTTP $status. The release workflow attaches it to every release"
  else
    local result
    result=$("$PY" - "$tmp/teams.zip" integrations/teams/manifest.json <<'PY'
import json, sys, zipfile
try:
    z = zipfile.ZipFile(sys.argv[1])
except zipfile.BadZipFile:
    print("not a zip"); sys.exit()
missing = {"manifest.json", "color.png", "outline.png"} - set(z.namelist())
if missing:
    print("missing " + ", ".join(sorted(missing))); sys.exit()
released = json.loads(z.read("manifest.json").decode("utf-8-sig"))["version"]
repo = json.load(open(sys.argv[2], encoding="utf-8-sig"))["version"]
print("ok" if released == repo else f"released manifest {released}, repository has {repo}")
PY
)
    if [ "$result" = "ok" ]; then ok "Teams package downloads and matches the repository manifest"
    else fail "Teams package: $result"; fi
  fi

  status=$(fetch "$tmp/teams-config.html" -D "$tmp/teams-config.headers" "$APP/teams/config")
  if [ "$status" != "200" ]; then
    fail "Teams tab configuration page: HTTP $status"
  elif ! grep -qi "frame-ancestors[^;]*teams.microsoft.com" "$tmp/teams-config.headers"; then
    fail "Teams tab: $APP does not let Teams frame it (Content-Security-Policy frame-ancestors)"
  else
    ok "Teams tab page loads and can be framed by Teams"
  fi
}

# ---- Run one check per advertised integration ----
pages=("$PAGES"/planning-poker-for-*.html)
if [ ! -e "${pages[0]}" ]; then
  echo "No integration pages under $PAGES: run from the repository root."; exit 2
fi
for page in "${pages[@]}"; do
  slug=$(basename "$page" .html); slug=${slug#planning-poker-for-}
  fn="check_${slug//-/_}"
  if declare -F "$fn" >/dev/null; then
    "$fn"
  else
    fail "The website advertises '$slug' ($page) but this script has no $fn"
  fi
done

if [ ${#failures[@]} -gt 0 ]; then
  printf '%s\n' "${failures[@]}" > "${SMOKE_FAILURES_FILE:-/dev/null}"
  echo; echo "${#failures[@]} check(s) failed."
  exit 1
fi
echo; echo "All advertised integrations work."
