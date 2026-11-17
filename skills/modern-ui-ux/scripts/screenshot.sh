#!/usr/bin/env bash
# Regenerate every screenshot in images/ from examples/*.html using headless Chrome/Chromium.
#   scripts/screenshot.sh            # all examples
#   scripts/screenshot.sh landing-page saas-dashboard   # only these
# Override the browser with CHROME=/path/to/chrome.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
EX="$ROOT/examples"
IMG="$ROOT/images"
mkdir -p "$IMG"

find_chrome() {
  if [[ -n "${CHROME:-}" ]]; then echo "$CHROME"; return; fi
  local c
  for c in \
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
    "/Applications/Chromium.app/Contents/MacOS/Chromium" \
    "/Applications/Google Chrome Canary.app/Contents/MacOS/Google Chrome Canary" \
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge" \
    "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser"; do
    [[ -x "$c" ]] && { echo "$c"; return; }
  done
  for c in google-chrome google-chrome-stable chromium chromium-browser chrome microsoft-edge; do
    command -v "$c" >/dev/null 2>&1 && { command -v "$c"; return; }
  done
  echo "error: Chrome/Chromium not found. Set CHROME=/path/to/browser" >&2
  exit 1
}
CHROME_BIN="$(find_chrome)"

# Headless Chrome will not make a window narrower than 500px, so narrower shots render the
# page inside a centred iframe of the exact width and are then centre-cropped.
crop_center() { # crop_center <png> <width> <height>
  local f="$1" w="$2" h="$3"
  if command -v sips >/dev/null 2>&1; then sips -c "$h" "$w" "$f" >/dev/null
  elif command -v magick >/dev/null 2>&1; then magick "$f" -gravity center -crop "${w}x${h}+0+0" +repage "$f"
  elif command -v convert >/dev/null 2>&1; then convert "$f" -gravity center -crop "${w}x${h}+0+0" +repage "$f"
  else python3 -c "import sys;from PIL import Image;f,w,h=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);i=Image.open(f);x=(i.width-w)//2;i.crop((x,0,x+w,h)).save(f)" "$f" "$w" "$h" \
    || echo "warning: no crop tool (sips, ImageMagick or Pillow); $f left at 500px wide" >&2
  fi
}

TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT

# shot <example-name> <output-name> <width> <height> [query]
shot() {
  local name="$1" out="$2" w="$3" h="$4" q="${5:-}"
  local url="file://$EX/$name.html$q" target winw="$w"
  target="$url"
  if (( w < 500 )); then
    winw=500
    target="file://$TMP/$out.html"
    printf '<!doctype html><html style="color-scheme:light dark"><body style="margin:0"><iframe src="%s" style="border:0;display:block;margin:0 auto;width:%spx;height:%spx"></iframe></body></html>' \
      "$url" "$w" "$h" > "$TMP/$out.html"
  fi
  "$CHROME_BIN" --headless=new --disable-gpu --hide-scrollbars --no-first-run \
    --force-device-scale-factor=1 --virtual-time-budget=4000 \
    --window-size="$winw,$h" --screenshot="$IMG/$out.png" \
    "$target" >/dev/null 2>&1
  (( w < 500 )) && crop_center "$IMG/$out.png" "$w" "$h"
  echo "  images/$out.png"
}

ALL=(saas-dashboard landing-page forms-and-validation ai-agent-workspace mobile-app
     components-showcase laws-of-ux-visual glass-spatial do-dont)
DARK=(saas-dashboard ai-agent-workspace glass-spatial landing-page)
MOBILE=(landing-page mobile-app)

TARGETS=("$@"); [[ ${#TARGETS[@]} -eq 0 ]] && TARGETS=("${ALL[@]}" index)
in_list() { local x="$1"; shift; for i in "$@"; do [[ "$i" == "$x" ]] && return 0; done; return 1; }

echo "Using: $CHROME_BIN"
for n in "${TARGETS[@]}"; do
  [[ -f "$EX/$n.html" ]] || { echo "skip $n (missing)"; continue; }
  shot "$n" "$n" 1440 1000 "?theme=light"
  if in_list "$n" "${DARK[@]}";   then shot "$n" "$n-dark"   1440 1000 "?theme=dark"; fi
  if in_list "$n" "${MOBILE[@]}"; then shot "$n" "$n-mobile" 390  844  "?theme=light"; fi
done
echo "Done."
