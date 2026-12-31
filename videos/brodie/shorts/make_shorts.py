"""Writes short1-3.json for Deacon Brodie. Run from repo root."""
import json
A = "videos/brodie/assets/img/"
def img(t0, t1, n, x=.5, y=.5, x2=None, y2=None): return {"t0": t0, "t1": t1, "src": A+n+".jpg", "mode": "fill", "zoom": [1.0, 1.12], "center": [x, y], "to": [x2 or x, y2 or y], "sepia": True}
def card(t0, t1, f, w=60, h=44): return {"t0": t0, "t1": t1, "src": f"frame:{f}", "mode": "card", "box": [6, 7, w, h], "zoom": [1.0, 1.05]}
base = {"video": "videos/brodie/out/brodie.mp4", "captions": "deliveries/brodie/captions.srt", "end_label": "FULL CASE: THE REAL JEKYLL AND HYDE"}
S = {
1: dict(start=1.0, end=38.7, hook=["2 BURGLARS.", "1 CHRISTMAS HEIST…"], hook_red=["WHY DID ONLY", "1 TURN UP?"], end_card=["UNTIL ONE OF HIS", "PARTNERS", "SOLD HIM."], end_at=34.4,
  shots=[img(0, 5.2, "hyde_door", .6, .5), img(5.2, 9.2, "close_258", .5, .4), card(9.2, 13.4, 14.5), img(13.4, 18.4, "close_130", .5, .5), img(18.4, 23.0, "cockfight", .5, .6), img(23.0, 27.0, "keys_close", .6, .5), card(27.0, 30.8, 30.8, 60, 48), img(30.8, 34.4, "brodie_tall", .5, .5)]),
2: dict(start=398.7, end=431.7, hook=["THE REAL JEKYLL", "SAT ON A JURY…"], hook_red=["7 MONTHS LATER:", "THE DOCK."], end_card=["AND THIS TIME", "THE VERDICT", "WAS DEATH."], end_at=30.0,
  shots=[img(0, 5.6, "brodie_tall", .5, .5), card(5.6, 11.6, 410.0), img(11.6, 17.8, "brodie_face", .5, .4), img(17.8, 21.4, "braxfield", .5, .5), img(21.4, 25.2, "campbell", .5, .35), img(25.2, 30.0, "smith", .5, .5)]),
3: dict(start=858.3, end=891.9, hook=["HOW DO YOU PROVE", "A MAN'S NAME…"], hook_red=["WHEN HE SAYS HE'S", "SOMEONE ELSE?"], end_card=["ONE SLIP", "SENT HIM", "HOME."], end_at=30.4,
  shots=[img(0, 4.6, "amsterdam_oudeschans", .62, .5), card(4.6, 9.8, 866.0, 66, 44), img(9.8, 16.4, "brodie_tall", .5, .5), card(16.4, 22.4, 879.0), img(22.4, 26.4, "amsterdam_voorburgwal", .5, .5), img(26.4, 30.4, "brodie_face", .5, .4)]),
}
for k, v in S.items(): json.dump({**base, **v}, open(f"videos/brodie/shorts/short{k}.json", "w"), indent=1, ensure_ascii=False)
