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
PROJECT="$(dirname "$OUT")/$(basename "${OUT%.*}").project" STILLS="" CRF=23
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

if ! hf check --json >"$PROJECT/check.json" 2>"$PROJECT/check.log"; then
  python3 "$HERE/build_project.py" --check-errors "$PROJECT/check.json" >&2 ||
    echo "check failed; see $PROJECT/check.json and $PROJECT/check.log" >&2
  exit 1
fi

start=$(date +%s)
hf render --output "$OUT" --crf "$CRF" --quiet >/dev/null
echo "rendered $OUT in $(( $(date +%s) - start )) s, $(du -h "$OUT" | cut -f1)"

[ -n "$STILLS" ] || exit 0
python3 "$HERE/build_project.py" --beats "$PROPS" >"$PROJECT/beats.txt"
if [ ! -s "$PROJECT/beats.txt" ]; then
  echo "no callout or zoom to take a still of"
  exit 0
fi
mkdir -p "$STILLS"
rm -f "$STILLS"/callout*.png "$STILLS"/zoom*.png "$STILLS"/at-*.png
hf snapshot --at "$(cut -d' ' -f1 "$PROJECT/beats.txt" | paste -sd, -)" --no-end --keep --output "$STILLS" >/dev/null
missing=0
while read -r sec name; do
  if [ -f "$STILLS/at-${sec}s.png" ]; then
    mv "$STILLS/at-${sec}s.png" "$STILLS/$name.png"
    echo "$STILLS/$name.png ($sec s)"
  else
    echo "missing still: $name at $sec s" >&2
    missing=1
  fi
done <"$PROJECT/beats.txt"
exit "$missing"
