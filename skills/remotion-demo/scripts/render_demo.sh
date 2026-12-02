#!/usr/bin/env bash
# Render one edited demo video with Remotion from the props plan_edit.py wrote.
#
#   render_demo.sh <props.json> <take.mp4> <out.mp4> [--stills <dir>] [--crf N]
#
# The Remotion project is this skill's template/, copied to a work folder outside any repository
# ($REMOTION_DEMO_HOME, default ~/.cache/remotion-demo) and installed there once. The take is
# re-encoded to a constant 30 fps into its public/ folder. --stills writes one PNG per callout and
# zoom, at the frames beat_frames.py names, for checking the result before attaching it.
# One render at a time per $REMOTION_DEMO_HOME: renders share its project folder.
set -euo pipefail

usage() { sed -n '2,9p' "$0" | sed 's/^# \{0,1\}//'; exit 2; }
[ $# -ge 3 ] || usage
PROPS=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
TAKE=$(cd "$(dirname "$2")" && pwd)/$(basename "$2")
OUT=$(mkdir -p "$(dirname "$3")" && cd "$(dirname "$3")" && pwd)/$(basename "$3")
shift 3
STILLS="" CRF=23
while [ $# -gt 0 ]; do
  case "$1" in
    --stills) STILLS=$2; shift 2 ;;
    --crf) CRF=$2; shift 2 ;;
    *) usage ;;
  esac
done

[ -z "$STILLS" ] || STILLS=$(mkdir -p "$STILLS" && cd "$STILLS" && pwd)
HERE=$(cd "$(dirname "$0")" && pwd)
HOME_DIR=${REMOTION_DEMO_HOME:-$HOME/.cache/remotion-demo}
WORK=$HOME_DIR/project
mkdir -p "$WORK/public"
rsync -a --delete --exclude node_modules --exclude public --exclude package-lock.json "$HERE/../template/" "$WORK/"
rm -f "$WORK/public/"*.mp4
if ! cmp -s "$WORK/package.json" "$WORK/node_modules/.installed-package.json" 2>/dev/null; then
  (cd "$WORK" && npm install --no-audit --no-fund --loglevel=error)
  cp "$WORK/package.json" "$WORK/node_modules/.installed-package.json"
fi

VIDEO=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["video"])' "$PROPS")
ffmpeg -v error -y -i "$TAKE" -vf fps=30 -an -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p "$WORK/public/$VIDEO"

cd "$WORK"
start=$(date +%s)
npx remotion render src/index.ts Demo "$OUT" --props="$PROPS" --codec=h264 --crf="$CRF" --log=error
echo "rendered $OUT in $(( $(date +%s) - start )) s, $(du -h "$OUT" | cut -f1)"

if [ -n "$STILLS" ]; then
  mkdir -p "$STILLS"
  python3 "$HERE/beat_frames.py" "$PROPS" | while read -r frame name; do
    npx remotion still src/index.ts Demo "$STILLS/$name.png" --props="$PROPS" --frame="$frame" --log=error </dev/null
    echo "$STILLS/$name.png (frame $frame)"
  done
fi
