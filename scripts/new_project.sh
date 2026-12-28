#!/usr/bin/env bash
# Creates a ready-to-run edit project from the skill's template.
#   bash scripts/new_project.sh <new folder> [headline font] [small-line font] [Latin font]
# Without fonts: UN Bangla for Bangla and Bebas Neue for English, both bundled (SIL Open Font License).
# A font is a file path, or unbangla / bebas for a bundled one. With only a headline font, the small lines use the same one.
set -euo pipefail
HERE="$(cd "$(dirname "$0")/.." && pwd)"; DST="${1:?usage: new_project.sh <folder> [headline font] [small-line font] [Latin font]}"
FT="$HERE/assets/fonts"
font(){ case "$(echo "$1" | tr 'A-Z' 'a-z' | tr -d ' _-')" in
  unbangla) f="$FT/UNBangla-Bold.ttf";; bebas|bebasneue) f="$FT/BebasNeue-Regular.ttf";; *) f="$1";; esac
  [ -f "$f" ] || { echo "font not found: $1" >&2; exit 1; }; realpath "$f"; }
FS="$(font "${2:-unbangla}")"; FX="$(font "${3:-${2:-unbangla}}")"; FL="$(font "${4:-bebas}")"
[ -e "$DST/scenes.py" ] && { echo "$DST already holds a project"; exit 1; }
mkdir -p "$DST"; cp -r "$HERE/assets/template/." "$DST/"; cp -r "$HERE/assets/sfx" "$DST/sfx"; mkdir -p "$DST"/{fonts,work,clips/raw,photos/raw,logos,models,ui}
cp "$FS" "$DST/fonts/display-bangla.ttf"; cp "$FX" "$DST/fonts/text-bangla.ttf"; cp "$FL" "$DST/fonts/latin.ttf"; echo "fonts: $(basename "$FS") for headlines, $(basename "$FX") for small lines, $(basename "$FL") for English"; cd "$DST"
if ! ls fast.so >/dev/null 2>&1; then gcc -O3 -march=native -ffast-math -shared -fPIC -o fast.so fast.c -lm; fi
miss=""; for m in numpy cv2 PIL fontTools scipy regex onnxruntime mediapipe; do python3 -c "import $m" 2>/dev/null || miss="$miss $m"; done
[ -n "$miss" ] && echo "install first: pip install$(echo "$miss" | sed 's/cv2/opencv-python-headless/;s/PIL/pillow/;s/fontTools/fonttools/')   (add --break-system-packages if pip asks)"
python3 - <<'P' || echo "Pillow has no RAQM layout engine: Bangla conjuncts will break. Reinstall pillow from PyPI."
from PIL import features; import sys; sys.exit(0 if features.check('raqm') else 1)
P
for m in faster_whisper torchaudio uroman; do python3 -c "import $m" 2>/dev/null || echo "needed for word timing: pip install faster-whisper torch torchaudio uroman --extra-index-url https://download.pytorch.org/whl/cpu"; done | sort -u
M=models/rvm_resnet50_fp32.onnx
[ -s $M ] || curl -fL --progress-bar -o $M https://github.com/PeterL1n/RobustVideoMatting/releases/download/v1.0.0/rvm_resnet50_fp32.onnx || echo "matting model not downloaded: put rvm_resnet50_fp32.onnx into models/ yourself"
echo "project ready: $PWD   next: fill config.py, then python3 prep/1_listen.py"
