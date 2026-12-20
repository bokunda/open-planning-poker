#!/usr/bin/env sh
# Builds the Microsoft Teams app package (OPP-23): the manifest and the two icons in one zip, at the root of
# the archive as Teams expects. Usage: integrations/teams/build-package.sh [output.zip]
#
# With TEAMS_ENTRA_APP_ID set to the application (client) ID of a Microsoft Entra app registered in the tenant that
# uploads the package, the manifest also gets webApplicationInfo and the delegated RSC permissions that let the tab
# share the game to the meeting stage (MeetingStage.Write.Chat, ChannelMeetingStage.Write.Group). Teams requires
# that ID to belong to the same organisation as the custom app, so the release package goes without it.
# webApplicationInfo.resource is only used for single sign-on, which the tab does not use; the schema still asks
# for a value on a domain you control: TEAMS_WEBAPP_RESOURCE, by default https://app.openplanningpoker.com.
set -e
cd "$(dirname "$0")"
out="${1:-open-planning-poker-teams.zip}"
case "$out" in /*) ;; *) out="$PWD/$out" ;; esac
rm -f "$out"
PY_BIN=; for c in python3 python; do if "$c" -c "" 2>/dev/null; then PY_BIN=$c; break; fi; done
"$PY_BIN" - "$out" "${TEAMS_ENTRA_APP_ID:-}" "${TEAMS_WEBAPP_RESOURCE:-https://app.openplanningpoker.com}" <<'PY'
import json, re, sys, zipfile
out, entra_id, resource = sys.argv[1], sys.argv[2].strip(), sys.argv[3].strip()
with open('manifest.json', encoding='utf-8-sig') as f:
    manifest = f.read()
if entra_id:
    if not re.fullmatch(r'[0-9a-fA-F]{8}-([0-9a-fA-F]{4}-){3}[0-9a-fA-F]{12}', entra_id):
        sys.exit('TEAMS_ENTRA_APP_ID must be a GUID (the Entra application (client) ID)')
    data = json.loads(manifest)
    if not re.fullmatch(r'(https://|api://)[^*\s]+', resource):
        sys.exit('TEAMS_WEBAPP_RESOURCE must be an https:// or api:// URL without wildcards')
    data['webApplicationInfo'] = {'id': entra_id, 'resource': resource}
    data['authorization'] = {'permissions': {'resourceSpecific': [
        {'name': 'MeetingStage.Write.Chat', 'type': 'Delegated'},
        {'name': 'ChannelMeetingStage.Write.Group', 'type': 'Delegated'},
    ]}}
    manifest = json.dumps(data, indent=2, ensure_ascii=False) + '\n'
    print('Stage sharing on: webApplicationInfo.id = ' + entra_id)
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    z.writestr('manifest.json', manifest)
    for name in ('color.png', 'outline.png'):
        z.write(name, name)
PY
echo "Teams app package: $out"
