"""Listens to every spoken beat with faster-whisper and prints the words that differ from the script. Keeps word times in words.json."""
import json, os, re, sys, difflib
from faster_whisper import WhisperModel; import soundfile as sf, numpy as np
from scipy.signal import resample_poly
def au(f): x, r = sf.read(f, dtype="float32"); return resample_poly(x, 2, 3).astype("float32") if r == 24000 else resample_poly(x, 16000, r).astype("float32")
V = sys.argv[1] if len(sys.argv) > 1 else "videos/snyder"; Q = V + "/assets/audio/qwen/"; W = Q + "words.json"; R = json.load(open(W)) if os.path.exists(W) else {}
m = WhisperModel("base.en", device="cpu", compute_type="int8", cpu_threads=int(os.environ.get("T", 1)))
n = lambda s: re.sub(r"[^a-z0-9]", "", s.lower()); import time; t0 = time.time()
for b in json.load(open(Q + "jobs.json")):
    f = Q + b["file"]
    if not os.path.exists(f): continue
    if b["file"] not in R:
        if time.time() - t0 > float(os.environ.get("MAX", 1e9)): break
        R[b["file"]] = [(w.word.strip(), round(w.start, 2), round(w.end, 2)) for s in m.transcribe(au(f), language="en", beam_size=1, word_timestamps=True)[0] for w in s.words]; json.dump(R, open(W, "w"))
    A, B = [n(x) for x in b["text"].split() if n(x)], [n(x[0]) for x in R[b["file"]] if n(x[0])]; d = [(" ".join(A[i:j]), " ".join(B[k:l])) for o, i, j, k, l in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes() if o != "equal"]
    print(b["id"], round(sf.info(f).duration, 1), d)
