#!/usr/bin/env bash
# Run this entry point from an episode directory under runs/huss-town/.
set -euo pipefail
WORKFLOW="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$WORKFLOW/../.." && pwd)"
KIT="${KIT_DIR:-$ROOT/tools/claude-animation-skills/kit}"
VOICE_PY="$KIT/.venv/bin/python"
VIS_PY="${VIS_PY:-$ROOT/tools/OpenMontage/.venv/bin/python}"
TTS="$KIT/../skills/stick-figure/engine/tools/tts_kokoro.py"
BLENDER="${BLENDER:-$(command -v blender || true)}"
if [[ -z "$BLENDER" ]]; then
    for app in /Applications/Blender.app /Volumes/Blender*/Blender.app /tmp/cutroom-huss-blender/Blender.app; do
        if [[ -x "$app/Contents/MacOS/Blender" ]]; then
            BLENDER="$app/Contents/MacOS/Blender"
            break
        fi
    done
fi

voice() (
    "$VOICE_PY" "$WORKFLOW/timing.py" script
    if [[ -s audio/vo_kokoro.wav && -s audio/lines.json ]] &&
        "$VOICE_PY" - <<'PY'
import json
from pathlib import Path

lines = json.loads(Path("audio/lines.json").read_text())
script = json.loads(Path("script.json").read_text())
raise SystemExit(not (script == [row["text"] for row in lines] and
                      all(Path(f"audio/line_{i:02d}.wav").is_file() for i in range(len(lines)))))
PY
    then
        return
    fi
    scratch="$(mktemp -d /tmp/cutroom-huss.XXXXXX)"
    trap 'rm -rf "$scratch"' EXIT
    (
     cp script.json "$scratch/"
     cd "$scratch"
     TMPDIR="$scratch" "$VOICE_PY" "$TTS" am_michael 1.04)
    mkdir -p audio
    cp "$scratch"/audio/*.wav "$scratch"/audio/lines.json audio/
    rm -f audio/vo_kokoro.words.json
)

align() {
    "$VOICE_PY" "$WORKFLOW/timing.py" script
    if [[ ! -s audio/vo_kokoro.words.json || audio/vo_kokoro.wav -nt audio/vo_kokoro.words.json ]]; then
        "$VOICE_PY" "$KIT/words.py" audio/vo_kokoro.wav script.json
    fi
    "$VOICE_PY" "$WORKFLOW/timing.py" align
}

blender_stage() {
    if [[ -z "$BLENDER" ]] || ! command -v "$BLENDER" > /dev/null; then
        echo "Blender is unavailable. Set BLENDER to its executable." >&2
        return 1
    fi
    BLENDER_USER_CONFIG="${BLENDER_USER_CONFIG:-$PWD/blender-config}" \
        "$BLENDER" -b -t "${HUSS_THREADS:-8}" --python-exit-code 1 --python "$WORKFLOW/scene.py" -- "$@"
}

picture() {
    local width samples key
    width="${HUSS_WIDTH:-540}"
    samples="${HUSS_SAMPLES:-5}"
    key="$(shasum -a 256 "$WORKFLOW/scene.py" timing.json | cut -d ' ' -f 1 | tr '\n' ':')$width:$samples"
    # Isolate each render configuration so a retry only fills missing frames.
    "$VIS_PY" "$WORKFLOW/render.py" cache "$key"
    if [[ ! -f frames/.complete ]]; then
        blender_stage picture --width "$width" --samples "$samples"
        touch frames/.complete
    fi
    "$VIS_PY" "$WORKFLOW/render.py" picture
}

mix() {
    "$VIS_PY" "$WORKFLOW/render.py" check
    "$VOICE_PY" "$WORKFLOW/sound.py"
    ffmpeg -v error -y -i picture.mp4 -i audio/mix.wav \
        -filter:a 'loudnorm=I=-14:TP=-1.5:LRA=7,aresample=48000' \
        -c:v copy -c:a aac -b:a 192k -movflags +faststart final.tmp.mp4
    mv final.tmp.mp4 final.mp4
}

case "${1:-all}" in
    voice) voice ;;
    align) align ;;
    stills) blender_stage stills --width "${HUSS_WIDTH:-540}" --samples "${HUSS_SAMPLES:-5}" ;;
    picture) picture ;;
    mix) mix ;;
    verify) "$VIS_PY" "$WORKFLOW/verify.py" ;;
    all) voice; align; picture; mix; "$VIS_PY" "$WORKFLOW/verify.py" ;;
    *) echo "Usage: bash build.sh [all|voice|align|stills|picture|mix|verify]" >&2; exit 1 ;;
esac
