"""Exact start of every cue phrase, from faster-whisper word times (falls back to the estimate). Writes cues.json."""
import json, re, sys, difflib; sys.path.insert(0, "videos/pexton")
from faster_whisper import WhisperModel; import soundfile as sf; from scipy.signal import resample_poly
from concurrent.futures import ThreadPoolExecutor
import comps as c; from plan import PLAN
V = "videos/pexton"; B = json.load(open(V + "/beats.json")); a = json.load(open(V + "/audio.json"))["parts"][0]; st = a["starts"] + [a["end"]]; x, sr = sf.read(f"{V}/assets/audio/{a['file']}", dtype="float32"); m = WhisperModel("base.en", compute_type="int8", cpu_threads=2, num_workers=2)
import os
RF = V + "/assets/audio/words.json"; RAW = json.load(open(RF)) if os.path.exists(RF) else {}
SAY = {}
def one(k):
    b = B[k]; w = resample_poly(x[int(st[k] * sr):int(st[k + 1] * sr)], 2, 3).astype("float32"); W = RAW.get(b["id"]) or [(c.nrm(q.word), float(q.start)) for s in m.transcribe(w, beam_size=1, word_timestamps=True)[0] for q in s.words]; RAW[b["id"]] = W; T = [c.nrm(t) for t in b["text"].split()]
    mp = {}
    for o, i1, i2, j1, j2 in difflib.SequenceMatcher(None, T, [q[0] for q in W], autojunk=False).get_opcodes():
        if o == "equal" or i2 - i1 == j2 - j1: mp.update({i1 + n: W[j1 + n][1] for n in range(i2 - i1)})
    ph = [s[0] for s in PLAN[b["id"]]]; est = c.cues(b["text"], ph, st[k + 1] - st[k]); out = []
    for p, e in zip(ph, est):
        n = len(b["text"][:b["text"].lower().find(p.lower())].split()) if p else 0; t = 0.0 if p == "" else mp.get(n, mp[n + 1] - .25 if n + 1 in mp else e); out.append(round(max(t, out[-1] + .5) if out else t, 2))
    for n_, s in enumerate(PLAN[b["id"]]):
        for d in s:
            if isinstance(d, dict) and "say" in d:
                q = []
                for p, e in zip(d["say"], c.cues(b["text"], d["say"], st[k + 1] - st[k])): n = len(b["text"][:b["text"].lower().find(p.lower())].split()); q.append(round(float(mp.get(n, e)), 2))
                SAY[f'{b["id"]}/{n_}'] = q
    return b["id"], out, max(abs(p - q) for p, q in zip(out, est))
with ThreadPoolExecutor(2) as ex: R = list(ex.map(one, range(len(B))))
json.dump(RAW, open(RF, "w")); json.dump({**{i: o for i, o, _ in R}, **SAY}, open(V + "/cues.json", "w")); print("largest estimate errors", sorted([(round(e, 2), i) for i, _, e in R])[-8:])
