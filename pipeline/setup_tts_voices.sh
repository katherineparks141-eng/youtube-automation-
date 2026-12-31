#!/usr/bin/env bash
# Free, offline TTS setup — Piper. Run once per environment.
# No API key, no per-generation cost.
set -euo pipefail

pip install --break-system-packages piper-tts

# Cloud routines can't reach huggingface.co, so use the copy in the private media repo
# when it is checked out next to this repo.
MEDIA_VOICES="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)/youtube-automation-media/voices"

mkdir -p piper_voices
cd piper_voices

if [ -z "${VOICES:-}" ] && [ -f "$MEDIA_VOICES/en_US-lessac-medium.onnx" ] && [ -f "$MEDIA_VOICES/en_US-amy-medium.onnx" ]; then
  cp "$MEDIA_VOICES"/en_US-*-medium.onnx "$MEDIA_VOICES"/en_US-*-medium.onnx.json .
  echo "Voices ready in piper_voices/ (from the media repo)."
  exit 0
fi

BASE="https://huggingface.co/rhasspy/piper-voices/resolve/main"

# lessac = Forgotten & Found, amy = Sleepy Meadow. To fetch others: VOICES="norman joe john kristin" setup_tts_voices.sh
for v in ${VOICES:-lessac amy}; do
  for ext in onnx onnx.json; do
    curl -fsSL --retry 3 -o "en_US-$v-medium.$ext" "$BASE/en/en_US/$v/medium/en_US-$v-medium.$ext"
  done
done

echo "Voices ready in piper_voices/. Generate narration with pipeline/generate_narration.py"
