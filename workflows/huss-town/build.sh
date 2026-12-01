#!/usr/bin/env bash
# Run from the copied episode directory under runs/huss-town/.
set -euo pipefail

ROOT="$(cd ../../.. && pwd)"
KIT="${KIT_DIR:-$ROOT/tools/claude-animation-skills/kit}"
VOICE_PY="$KIT/.venv/bin/python"
VIS_PY="${VIS_PY:-$ROOT/tools/OpenMontage/.venv/bin/python}"
TTS="$KIT/../skills/stick-figure/engine/tools/tts_kokoro.py"

voice() {
    "$VOICE_PY" - <<'PY'
import json
from pathlib import Path

story = json.loads(Path("story.json").read_text())
Path("script.json").write_text(json.dumps([row["voice"] for row in story]) + "\n")
PY
    if [[ -s audio/vo_kokoro.wav && -s audio/lines.json ]] &&
        "$VOICE_PY" -c 'import json; assert json.load(open("script.json")) == [row["text"] for row in json.load(open("audio/lines.json"))]'; then
        return
    fi
    scratch="$(mktemp -d /tmp/cutroom-huss.XXXXXX)"
    TMPDIR="$scratch" "$VOICE_PY" "$TTS" am_michael 1.04
}

align() {
    "$VOICE_PY" "$KIT/words.py" audio/vo_kokoro.wav script.json
    "$VOICE_PY" timing.py
}

mix() {
    "$VOICE_PY" sound.py
    ffmpeg -v error -y -i picture.mp4 -i audio/vo_kokoro.wav -i audio/bed-and-effects.wav \
        -filter_complex '[1:a]aresample=48000,apad[voice];[voice][2:a]amix=inputs=2:duration=shortest:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=7,aresample=48000[mix]' \
        -map 0:v -map '[mix]' -c:v copy -c:a aac -b:a 192k -movflags +faststart -shortest final.mp4
}

case "${1:-all}" in
    voice) voice ;;
    align) align ;;
    stills) "$VIS_PY" render.py stills ;;
    picture) "$VIS_PY" render.py picture ;;
    mix) mix ;;
    verify) "$VIS_PY" verify.py ;;
    all)
        voice
        align
        "$VIS_PY" render.py picture
        mix
        "$VIS_PY" verify.py ;;
    *) echo "Usage: bash build.sh [all|voice|align|stills|picture|mix|verify]" >&2; exit 1 ;;
esac
