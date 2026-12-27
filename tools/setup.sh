#!/bin/bash
# One-time tool setup for a production session: Kokoro TTS (ONNX), soundfile, yt-dlp.
set -e
[ -x "$HOME/kvenv/bin/python" ] || python3 -m venv "$HOME/kvenv"
"$HOME/kvenv/bin/pip" install -q --upgrade kokoro-onnx soundfile yt-dlp
mkdir -p "$HOME/.cache/kokoro"
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  [ -s "$HOME/.cache/kokoro/$f" ] || curl -sSL -o "$HOME/.cache/kokoro/$f" \
    "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f"
done
# Narrator voice (owner's decision 2026-12-26): Qwen3-TTS in its own venv, model from Hugging Face (~2.5 GB)
if ! "$HOME/qvenv/bin/python" -c "import qwen_tts" 2>/dev/null; then
  uv venv -q -p 3.12 --clear "$HOME/qvenv" && uv pip install -q -p "$HOME/qvenv/bin/python" qwen-tts soundfile \
    || echo "WARNING: Qwen3-TTS not installed; use tools/voiceover.py --engine kokoro and say so in the report"
fi
"$HOME/qvenv/bin/python" -c "from huggingface_hub import snapshot_download as s; s('Qwen/Qwen3-TTS-12Hz-0.6B-Base')" >/dev/null 2>&1 \
  || echo "WARNING: Qwen3-TTS model not downloaded; use tools/voiceover.py --engine kokoro and say so in the report"
# v2 visuals (owner's decision 2026-12-13): OpenCV + ONNX Runtime for tools/motion.py; models from GitHub releases
"$HOME/kvenv/bin/pip" install -q opencv-python-headless onnxruntime pillow numpy
mkdir -p "$(dirname "$0")/models"
M="$(dirname "$0")/models"
[ -s "$M/midas_small.onnx" ] || curl -sSL -o "$M/midas_small.onnx" https://github.com/isl-org/MiDaS/releases/download/v2_1/model-small.onnx
[ -s "$M/u2net.onnx" ] || curl -sSL -o "$M/u2net.onnx" https://github.com/danielgatis/rembg/releases/download/v0.0.0/u2net.onnx
# system python needs Pillow for the card tools (P1)
python3 -m pip install -q --ignore-installed pillow matplotlib 2>/dev/null || true
echo "tools ready: $HOME/kvenv/bin/python (render with: ~/kvenv/bin/python tools/render.py videos/<slug>)"
