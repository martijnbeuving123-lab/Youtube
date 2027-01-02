"""Qwen3-TTS engine for tools/voiceover.py (free, Apache 2.0, runs on the CPU). Runs in ~/qvenv.

    ~/qvenv/bin/python tools/voiceover_qwen.py jobs.json cache_dir

jobs.json: [{"id", "text", "file"}]. Writes one 24 kHz wav per job into cache_dir and skips files that exist,
so an interrupted run resumes. The voice is channel/voice/narrator.wav (a designed voice, not a real person).
"""
import json
import os
import sys
import time

import numpy as np
import soundfile as sf
import torch
from qwen_tts import Qwen3TTSModel

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REF = f"{ROOT}/channel/voice/narrator"
BATCH = int(os.environ.get("QWEN_BATCH", 4))
TRIES = 3


def plausible(wav, sr, text):
    """Catch dropped words and runaway speech: seconds per word far outside normal narration."""
    words = max(1, len(text.split()))
    s = len(wav) / sr
    return 0.2 * words <= s <= 0.75 * words + 2.5


def level(wav, target=0.08):
    """Give every beat the same speech loudness, so the narrator never jumps in volume between beats."""
    loud = wav[np.abs(wav) > 0.01]
    gain = target / max(1e-4, float(np.sqrt(np.mean(loud ** 2)))) if len(loud) else 1.0
    return wav * min(gain, 0.95 / max(1e-4, float(np.max(np.abs(wav)))))


def trim(wav, sr):
    """Cut leading and trailing near-silence, keeping a short breath on both sides."""
    loud = np.flatnonzero(np.abs(wav) > 0.01)
    if not len(loud):
        return wav
    pad = int(0.08 * sr)
    return wav[max(0, loud[0] - pad):loud[-1] + pad]


def local_model(name):
    """The copy on disk when it is complete: loading by name asks Hugging Face first, which can refuse (429) even with the model here."""
    import glob, os
    for d in glob.glob(os.path.expanduser(f"~/.cache/huggingface/hub/models--{name.replace('/', '--')}/snapshots/*")):
        if os.path.exists(f"{d}/model.safetensors") and os.path.exists(f"{d}/speech_tokenizer/model.safetensors"): return d
    return name


def main():
    jobs, cache = json.load(open(sys.argv[1])), sys.argv[2]
    todo = [j for j in jobs if not os.path.exists(f"{cache}/{j['file']}")]
    print(f"qwen: {len(jobs)} beats, {len(jobs) - len(todo)} already done", flush=True)
    if not todo:
        return
    torch.set_num_threads(os.cpu_count())
    model = Qwen3TTSModel.from_pretrained(local_model("Qwen/Qwen3-TTS-12Hz-0.6B-Base"), device_map="cpu", dtype=torch.float32)
    prompt = model.create_voice_clone_prompt(ref_audio=f"{REF}.wav", ref_text=open(f"{REF}.txt").read().strip())
    t0, audio = time.time(), 0.0
    for attempt in range(1, TRIES + 1):
        todo.sort(key=lambda j: len(j["text"]))  # beats of similar length share a batch: less wasted work
        failed = []
        for i in range(0, len(todo), BATCH):
            part = todo[i:i + BATCH]
            torch.manual_seed(1000 * attempt + i)
            wavs, sr = model.generate_voice_clone(text=[j["text"] for j in part], language=["English"] * len(part),
                                                  voice_clone_prompt=prompt)
            for j, w in zip(part, wavs):
                w = trim(np.asarray(w, dtype=np.float32), sr)
                if not plausible(w, sr, j["text"]):
                    print(f"beat {j['id']}: odd length {len(w) / sr:.1f}s (try {attempt})", flush=True)
                    failed.append(j)
                    continue
                tmp = f"{cache}/{j['file']}.part"
                sf.write(tmp, level(w), sr, format="WAV")
                os.replace(tmp, f"{cache}/{j['file']}")
                audio += len(w) / sr
                print(f"beat {j['id']}: {len(w) / sr:.1f}s", flush=True)
            print(f"  {audio / 60:.1f} min of speech in {(time.time() - t0) / 60:.1f} min", flush=True)
        todo = failed
        if not todo:
            return
    sys.exit("qwen: these beats keep failing: " + ", ".join(j["id"] for j in todo))


if __name__ == "__main__":
    main()
