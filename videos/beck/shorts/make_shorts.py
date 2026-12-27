"""Writes short1-3.json for Adolf Beck. Run from repo root (after make_tall.py and the render)."""
import json
A = "videos/beck/assets/img/"
def img(t0, t1, n, x=.5, y=.5): return {"t0": t0, "t1": t1, "src": A+n+".jpg", "mode": "fill", "zoom": [1.0, 1.08], "center": [x, y], "to": [x, y], "sepia": True}
def card(t0, t1, f, box=(6, 7, 60, 50)): return {"t0": t0, "t1": t1, "src": f"frame:{f}", "mode": "card", "box": list(box), "zoom": [1.0, 1.05]}
base = {"video": "videos/beck/out/beck.mp4", "captions": "deliveries/beck/captions.srt", "end_label": "FULL CASE: ADOLF BECK, 1896"}
S = {
1: dict(start=1.0, end=45.8, hook=["2 MEN. 1 FACE.", "16 WITNESSES…"], hook_red=["WHICH ONE", "DID IT?"], end_card=["THE PROOF", "WAS IN", "HIS FILE."], end_at=40.4,
  shots=[img(0, 5.4, "tall_pair"), img(5.4, 9.2, "tall_beck"), img(9.2, 13.0, "tall_smith"), img(13.0, 17.1, "tall_side"), card(17.1, 21.0, 21.3), img(21.0, 25.6, "fenchurch", .45), img(25.6, 30.6, "tall_pair"), img(30.6, 34.4, "prison_corridor", .4), img(34.4, 38.0, "cell_man", .6), card(38.0, 40.4, 42.4)]),
2: dict(start=576.4, end=609.9, hook=["HOW DO YOU PROVE", "YOU ARE NOT"], hook_red=["ANOTHER MAN…", "IN 1896?"], end_card=["BROWN EYES", "DO NOT TURN", "BLUE."], end_at=29.2,
  shots=[img(0, 4.6, "tall_smith81"), card(4.6, 8.6, 583.6), card(8.6, 12.4, 587.4), img(12.4, 17.2, "tall_eyes"), img(17.2, 20.6, "smith77", .5, .3), img(20.6, 24.2, "tall_smith"), card(24.2, 29.2, 604.8)]),
3: dict(start=873.4, end=911.7, hook=["HE ASKED FOR", "A TIP…"], hook_red=["IT COST HIM", "5 YEARS."], end_card=["HALF A CROWN", "FREED AN", "INNOCENT MAN."], end_at=33.4,
  shots=[img(0, 4.8, "tall_hat"), img(4.8, 9.2, "lounge", .55), card(9.2, 13.2, 882.4), img(13.2, 16.6, "drawingroom", .35), img(16.6, 19.9, "tall_smith"), card(19.9, 24.4, 897.0), img(24.4, 28.2, "hansom", .45), img(28.2, 33.4, "pawn", .6, .7)]),
}
for k, v in S.items(): json.dump({**base, **v}, open(f"videos/beck/shorts/short{k}.json", "w"), indent=1, ensure_ascii=False)
