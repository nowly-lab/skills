#!/usr/bin/env bash
# Render one edited demo video with HyperFrames from the props plan_edit.py wrote.
#
#   render_demo.sh <props.json> <take.mp4> <out.mp4> [--project <dir>] [--stills <dir>] [--crf N]
#
# build_project.py writes a HyperFrames project (default: <out>.project next to the video, outside any
# repository) with the take re-encoded to 30 fps in its assets/. The script runs `hyperframes check`
# (it stops on errors), renders with the pinned CLI, and with --stills saves one PNG per callout and
# zoom. Telemetry and the update check are off for every command.
set -euo pipefail

HF_VERSION=0.10.8
usage() { sed -n '2,10p' "$0" | sed 's/^# \{0,1\}//'; exit 2; }
[ $# -ge 3 ] || usage
abs() { (mkdir -p "$(dirname "$1")" && cd "$(dirname "$1")" && printf '%s/%s\n' "$(pwd)" "$(basename "$1")"); }
PROPS=$(abs "$1") TAKE=$(abs "$2") OUT=$(abs "$3")
shift 3
PROJECT="${OUT%.*}.project" STILLS="" CRF=23
while [ $# -gt 0 ]; do
  case "$1" in
    --project) PROJECT=$(abs "$2"); shift 2 ;;
    --stills) STILLS=$(abs "$2"); shift 2 ;;
    --crf) CRF=$2; shift 2 ;;
    *) usage ;;
  esac
done
HERE=$(cd "$(dirname "$0")" && pwd)
export HYPERFRAMES_NO_TELEMETRY=1 HYPERFRAMES_NO_UPDATE_CHECK=1 HYPERFRAMES_SKIP_SKILLS=1
hf() { (cd "$PROJECT" && npx --yes "hyperframes@$HF_VERSION" "$@" </dev/null); }

python3 "$HERE/build_project.py" "$PROPS" "$TAKE" "$PROJECT"

if ! hf check --json >"$PROJECT/check.json" 2>/dev/null; then
  python3 - "$PROJECT/check.json" <<'EOF'
import json, sys
def walk(o):
    if isinstance(o, dict):
        for f in o.get("findings", []):
            if f.get("severity") == "error":
                print(f"check error: {f['code']}: {f.get('message', '')}", file=sys.stderr)
        for v in o.values(): walk(v)
    elif isinstance(o, list):
        for v in o: walk(v)
walk(json.load(open(sys.argv[1])))
EOF
  exit 1
fi

start=$(date +%s)
hf render --output "$OUT" --crf "$CRF" --quiet >/dev/null
echo "rendered $OUT in $(( $(date +%s) - start )) s, $(du -h "$OUT" | cut -f1)"

if [ -n "$STILLS" ]; then
  mkdir -p "$STILLS"
  python3 "$HERE/build_project.py" --beats "$PROPS" >"$PROJECT/beats.txt"
  at=$(cut -d' ' -f1 "$PROJECT/beats.txt" | paste -sd, -)
  hf snapshot --at "$at" --no-end --keep --output "$STILLS" >/dev/null
  while read -r sec name; do
    [ -f "$STILLS/at-${sec}s.png" ] && mv "$STILLS/at-${sec}s.png" "$STILLS/$name.png" && echo "$STILLS/$name.png ($sec s)"
  done <"$PROJECT/beats.txt"
fi
