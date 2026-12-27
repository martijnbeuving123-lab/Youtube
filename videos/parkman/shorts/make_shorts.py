"""Writes short1-3.json for the Parkman case. Run from repo root (after make_tall.py and the render)."""
import json
A = "videos/parkman/assets/img/"
def img(t0, t1, n, x=.5, y=.5): return {"t0": t0, "t1": t1, "src": A+n+".jpg", "mode": "fill", "zoom": [1.0, 1.08], "center": [x, y], "to": [x, y], "sepia": True}
def card(t0, t1, f, box=(6, 7, 60, 50)): return {"t0": t0, "t1": t1, "src": f"frame:{f}", "mode": "card", "box": list(box), "zoom": [1.0, 1.05]}
base = {"video": "videos/parkman/out/parkman.mp4", "captions": "deliveries/parkman/captions.srt", "end_label": "FULL CASE: THE PARKMAN MURDER"}
CARDS = json.load(open("videos/parkman/shorts/cards.json"))  # seconds in the long video where each document is fully typed
S = {
1: dict(start=565.6, end=618.7, hook=["4 KNOCKS.", "5 LAYERS OF BRICK…"], hook_red=["WHAT DID THE", "JANITOR FIND?"], end_card=["THE PROFESSOR", "HAD MISSED", "THE TEETH."], end_at=48.0,
  shots=[img(0, 5.2, "tall_litt2"), card(5.2, 9.6, CARDS["fuller"]), card(9.6, 14.2, CARDS["signal"]), img(14.2, 18.6, "tall_plan"), img(18.6, 23.4, "tall_vault2"), img(23.4, 28.0, "tall_web"), img(28.0, 32.4, "tall_web2"), img(32.4, 37.4, "tall_college2"), img(37.4, 42.6, "tall_vault"), card(42.6, 48.0, CARDS["knew"])]),
2: dict(start=757.9, end=808.5, hook=["HOW DO YOU NAME", "A DEAD MAN IN 1849…"], hook_red=["WHEN THERE IS", "NO FACE?"], end_card=["A DENTIST", "KNEW HIS", "OWN WORK."], end_at=45.8,
  shots=[img(0, 4.8, "tall_skel"), img(4.8, 9.4, "tall_jaw2"), card(9.4, 13.6, CARDS["mould"]), img(13.6, 18.2, "tall_park"), img(18.2, 23.2, "tall_blocks"), img(23.2, 27.6, "tall_college2"), card(27.6, 32.0, CARDS["ground"]), img(32.0, 37.4, "tall_jaw"), img(37.4, 41.6, "tall_jaw2"), img(41.6, 45.8, "tall_park")]),
3: dict(start=1.0, end=45.4, hook=["HE GAVE HARVARD", "THE LAND…"], hook_red=["HIS TEETH WERE", "IN ITS FURNACE."], end_card=["THE TEETH", "NAMED HIM", "IN COURT."], end_at=40.4,
  shots=[img(0, 4.8, "tall_blocks"), img(4.8, 9.4, "tall_oven"), img(9.4, 13.2, "tall_jaw2"), card(13.2, 17.0, CARDS["cracked"]), img(17.0, 21.6, "tall_college"), img(21.6, 26.0, "tall_parkwalk"), card(26.0, 30.6, CARDS["terms"]), img(30.6, 35.4, "tall_jaw"), img(35.4, 40.4, "tall_lab")]),
}
for k, v in S.items(): json.dump({**base, **v}, open(f"videos/parkman/shorts/short{k}.json", "w"), indent=1, ensure_ascii=False)
