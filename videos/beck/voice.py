"""Voiceover in four single-core processes (P112). python voice.py <k>  /  python voice.py merge. Same voice settings as tools/voiceover.py."""
import sys, os, json, numpy as np
V = "videos/beck"; T = "/tmp/vo_beck"; os.makedirs(T, exist_ok=True); SR = 24000
beats = json.load(open(f"{V}/beats.json"))
if sys.argv[1] != "merge":
    from kokoro_onnx import Kokoro
    c = os.path.expanduser("~/.cache/kokoro"); tts = Kokoro(f"{c}/kokoro-v1.0.onnx", f"{c}/voices-v1.0.bin")
    for i, b in enumerate(beats):
        if i % 4 == int(sys.argv[1]):
            w, sr = tts.create(b["text"].strip(), voice="bm_george", speed=0.95, lang="en-gb"); assert sr == SR and len(w)
            np.save(f"{T}/{b['id']}.npy", np.asarray(w, "float32")); print(b["id"], round(len(w) / SR, 1), flush=True)
else:
    import soundfile as sf
    ch, st, t = [], [], 0.0
    for b in beats:
        w = np.concatenate([np.load(f"{T}/{b['id']}.npy"), np.zeros(int(.35 * SR), "float32")]); st.append(round(t, 6)); ch.append(w); t += len(w) / SR
    f = np.concatenate(ch); os.makedirs(f"{V}/assets/audio", exist_ok=True); sf.write(f"{V}/assets/audio/vo.wav", f / np.abs(f).max() * .89, SR)
    p = f"{V}/audio.json"; o = json.load(open(p)) if os.path.exists(p) else {}
    r = {"voice": "Kokoro bm_george (speed 0.95)", "parts": [{"file": "vo.wav", "beats": f"{beats[0]['id']}-{beats[-1]['id']}", "starts": st, "end": round(t, 6)}]}
    if "music" in o: r["music"] = o["music"]
    json.dump(r, open(p, "w"), indent=1); print(round(t / 60, 2), "min", len(beats))
