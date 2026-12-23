#!/usr/bin/env bash
# Creates a ready-to-run edit project from the skill's template.
#   bash scripts/new_project.sh <new folder> [display font] [text font]
# A font is a file path, or the name of a bundled one: shadhinata, tatsama, unbangla.
# Without names: Shadhinata + Alinur Tatsama (the original look), or UN Bangla when those two are not installed.
set -euo pipefail
HERE="$(cd "$(dirname "$0")/.." && pwd)"; DST="${1:?usage: new_project.sh <folder> [display font] [text font]}"
FT="$HERE/assets/fonts"
font(){ case "$(echo "$1" | tr 'A-Z' 'a-z')" in
  shadhinata) f="$FT/lipighor/Shadhinata.ttf";; tatsama|alinurtatsama) f="$FT/lipighor/AlinurTatsama.ttf";; unbangla|un-bangla|"un bangla") f="$FT/UNBangla-Bold.ttf";; *) f="$1";; esac
  [ -f "$f" ] || { echo "font not found: $1 (Shadhinata and Alinur Tatsama are not bundled, see assets/fonts/lipighor/README.md)" >&2; exit 1; }; realpath "$f"; }
if [ -f "$FT/lipighor/Shadhinata.ttf" ]; then D1=shadhinata; D2=tatsama; else D1=unbangla; D2=unbangla; fi
[ -n "${2:-}" ] && D1="$2" && case "$2" in [Uu][Nn]*[Bb]angla) D2=unbangla;; esac
FS="$(font "$D1")"; FX="$(font "${3:-$D2}")"
[ -e "$DST/scenes.py" ] && { echo "$DST already holds a project"; exit 1; }
mkdir -p "$DST"; cp -r "$HERE/assets/template/." "$DST/"; cp -r "$HERE/assets/sfx" "$DST/sfx"; mkdir -p "$DST"/{fonts,work,clips/raw,photos/raw,logos,models,ui}
cp "$FT"/BebasNeue-Regular.ttf "$DST/fonts/"; cp "$FS" "$DST/fonts/display-bangla.ttf"; cp "$FX" "$DST/fonts/text-bangla.ttf"; echo "fonts: $(basename "$FS") for headlines, $(basename "$FX") for small lines"; cd "$DST"
if ! ls fast.so >/dev/null 2>&1; then gcc -O3 -march=native -ffast-math -shared -fPIC -o fast.so fast.c -lm; fi
miss=""; for m in numpy cv2 PIL scipy regex onnxruntime; do python3 -c "import $m" 2>/dev/null || miss="$miss $m"; done
[ -n "$miss" ] && echo "install first: pip install$(echo "$miss" | sed 's/cv2/opencv-python-headless/;s/PIL/pillow/')   (add --break-system-packages if pip asks)"
python3 - <<'P' || echo "Pillow has no RAQM layout engine: Bangla conjuncts will break. Reinstall pillow from PyPI."
from PIL import features; import sys; sys.exit(0 if features.check('raqm') else 1)
P
for m in faster_whisper torchaudio uroman; do python3 -c "import $m" 2>/dev/null || echo "needed for word timing: pip install faster-whisper torch torchaudio uroman --extra-index-url https://download.pytorch.org/whl/cpu"; done | sort -u
M=models/rvm_resnet50_fp32.onnx
[ -s $M ] || curl -fL --progress-bar -o $M https://github.com/PeterL1n/RobustVideoMatting/releases/download/v1.0.0/rvm_resnet50_fp32.onnx || echo "matting model not downloaded: put rvm_resnet50_fp32.onnx into models/ yourself"
echo "project ready: $PWD   next: fill config.py, then python3 prep/1_listen.py"
