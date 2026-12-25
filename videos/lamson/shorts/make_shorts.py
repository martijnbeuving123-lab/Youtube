"""Writes short1-3.json for Dr Lamson. Run from repo root."""
import json
A = "videos/lamson/assets/img/"
def img(t0, t1, n, x=.5, y=.5): return {"t0": t0, "t1": t1, "src": A+n+".jpg", "mode": "fill", "zoom": [1.0, 1.12], "center": [x, y], "to": [x, y], "sepia": True}
def card(t0, t1, f, box=(6, 7, 60, 50)): return {"t0": t0, "t1": t1, "src": f"frame:{f}", "mode": "card", "box": list(box), "zoom": [1.0, 1.05]}
base = {"video": "videos/lamson/out/lamson.mp4", "captions": "deliveries/lamson/captions.srt", "end_label": "FULL CASE: DR LAMSON, 1881"}
S = {
1: dict(start=812.7, end=850.2, hook=["HOW DO YOU PROVE", "A POISON IN 1881…"], hook_red=["WHEN THERE IS", "NO TEST?"], end_card=["ONE POISON", "TASTES", "LIKE THIS."], end_at=33.6,
  shots=[img(0, 4.6, "stevenson_tall"), card(4.6, 9.4, 820.8), img(9.4, 13.0, "stevenson_bench", .35), card(13.0, 16.6, 828.6), card(16.6, 20.6, 831.0, (14, 32, 72, 36)), img(20.6, 25.6, "stevenson_tall", .55, .6), card(25.6, 29.6, 841.5), img(29.6, 33.6, "aconite_col", .5, .35)]),
2: dict(start=1.0, end=50.2, hook=["1 CAPSULE.", "1 WITNESS. 4 HOURS…"], hook_red=["WHAT DID", "HE MISS?"], end_card=["THE SUGAR", "WAS", "PURE."], end_at=44.8,
  shots=[img(0, 4.6, "midnight", .75), card(4.6, 9.4, 8.6), img(9.4, 13.6, "lamson_tall"), img(13.6, 17.2, "chair", .5, .72), img(17.2, 22.4, "lamson", .4, .3), card(22.4, 27.6, 27.0), img(27.6, 34.2, "witnesses", .42), card(34.2, 40.0, 37.0), img(40.0, 44.8, "bell_window", .4)]),
3: dict(start=649.6, end=684.7, hook=["WHY DID THE DOCTOR", "ASK FOR SUGAR…"], hook_red=["IN HIS", "SHERRY?"], end_card=["DID HE WANT", "A WITNESS,", "NOT SUGAR?"], end_at=31.2,
  shots=[img(0, 4.0, "lamson_tall"), card(4.0, 9.6, 653.4, (6, 7, 70, 52)), img(9.6, 12.8, "paris1_w", .45), card(12.8, 16.6, 664.3), img(16.6, 21.6, "lounge_men", .7), img(21.6, 26.6, "lamson", .4, .3), card(26.6, 31.2, 684.3)]),
}
for k, v in S.items(): json.dump({**base, **v}, open(f"videos/lamson/shorts/short{k}.json", "w"), indent=1, ensure_ascii=False)
