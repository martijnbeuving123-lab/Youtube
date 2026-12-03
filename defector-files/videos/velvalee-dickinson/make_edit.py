"""Writes edit.json for the Velvalee Dickinson video (run from anywhere)."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
I, C = "assets/img/", "assets/cards/"
P = {"pause_before": 1.2}
LOC = "(Library of Congress)"
E = {
"01": (C+"dancer.png", "still", None, {"visual2": I+"saratoga.jpg", "motion2": "in"}),
"02": (C+"carrier.png", "still", None, {"visual2": I+"x_shaw_fire.jpg", "motion2": "in"}),
"03": (I+"saratoga.jpg", "in", "USS Saratoga (CV-3), 1942 (U.S. Navy, National Archives)", {"fallback": I+"honolulu.jpg", "visual2": I+"x_window.jpg", "motion2": "in"}),
"04": (I+"mugshot.jpg", "in", "Velvalee Dickinson, FBI New York photograph, January 24, 1944 (FBI)", {"visual2": I+"x_face.jpg", "motion2": "in"}),
"05": (C+"sentenced.png", "still", None, {"visual2": I+"x_placard.jpg", "motion2": "in"}),
"06": (C+"title.png", "still", None, {}),
"07": (I+"x_sacramento.jpg", "in", "II  ·  The doll dealer — California State Capitol, Sacramento (Keystone View Co., Library of Congress)", dict(P, visual2=I+"sacramento.jpg", motion2="left")),
"08": (C+"early.png", "still", None, {"visual2": I+"x_face.jpg", "motion2": "in"}),
"09": (C+"society.png", "still", None, {"visual2": I+"x_sign.jpg", "motion2": "left"}),
"10": (C+"consulate.png", "still", None, {"visual2": I+"x_face.jpg", "motion2": "out"}),
"11": (I+"dollshop.jpg", "in", "718 Madison Avenue, New York — Velvalee Dickinson's doll shop (FBI)", {"visual2": I+"x_sign.jpg", "motion2": "left"}),
"12": (I+"antique_shop.jpg", "in", "Dolls in an antique shop window, East 51st Street, New York, 1953 — not her shop (Anthony Angel collection, Library of Congress)", {"visual2": I+"x_window.jpg", "motion2": "in"}),
"13": (C+"letters.png", "still", None, {"visual2": I+"typewriter.jpg", "motion2": "in"}),
"14": (C+"loans.png", "still", None, {"visual2": I+"x_face.jpg", "motion2": "in"}),
"15": (C+"honolulu_q.png", "still", "III  ·  Not Honolulu", dict(P, visual2=I+"x_window.jpg", motion2="out")),
"16": (C+"story.png", "still", None, {"visual2": I+"x_placard.jpg", "motion2": "in"}),
"17": (I+"shaw_ablaze.jpg", "in", "IV  ·  The trip west — Pearl Harbor and USS Shaw ablaze, December 7, 1941 "+LOC, dict(P, visual2=I+"x_shaw_fire.jpg", motion2="in")),
"18": (I+"censor.jpg", "in", "A letter from Sweden, opened by the censor, Minneapolis, 1942 (OWI, Library of Congress)", {"visual2": I+"sf_dec8.jpg", "motion2": "in"}),
"19": (C+"map_coast.png", "in", None, {"visual2": I+"sf_sentries.jpg", "motion2": "in"}),
"20": (I+"bremerton_yard.jpg", "left", "Puget Sound Navy Yard, Bremerton, 1913 — an earlier view "+LOC, {"visual2": I+"x_yard.jpg", "motion2": "in"}),
"21": (I+"typewriter.jpg", "in", "A typist, 1942 — illustrative (OWI, Library of Congress)", {"visual2": I+"ba_docks.jpg", "motion2": "in"}),
"22": (C+"map_route.png", "in", None, {"visual2": I+"ba_docks.jpg", "motion2": "left"}),
"23": (C+"opencode.png", "still", "V  ·  The doll code", dict(P, visual2=I+"typewriter.jpg", motion2="out")),
"24": (C+"code.png", "still", None, {"visual2": I+"saratoga.jpg", "motion2": "in"}),
"25": (I+"saratoga.jpg", "in", "USS Saratoga (CV-3), 1942 (U.S. Navy, National Archives)", {"fallback": I+"pacific_sq.jpg", "visual2": I+"pugetsound_yard.jpg", "motion2": "in"}),
"26": (C+"plaindoll.png", "still", None, {"visual2": I+"pacific_sq.jpg", "motion2": "right"}),
"27": (I+"honolulu.jpg", "left", "USS Honolulu (CL-48) off Mare Island, October 26, 1942 (U.S. Navy, National Archives)", {"visual2": I+"x_yard.jpg", "motion2": "in"}),
"28": (C+"worked.png", "still", None, {"visual2": I+"censor.jpg", "motion2": "in"}),
"29": (C+"return.png", "still", "VI  ·  Return to sender", dict(P, visual2=I+"grandcentral_po.jpg", motion2="in")),
"30": (I+"springfield.jpg", "in", "Street scene, Springfield, Ohio, 1938 (FSA, Library of Congress)", {"visual2": C+"letters.png", "motion2": "still"}),
"31": (I+"grandcentral_po.jpg", "in", "Grand Central Post Office Annex, Lexington Avenue, New York (HABS, Library of Congress)", {"visual2": C+"return.png", "motion2": "still"}),
"32": (I+"shaw_explodes.jpg", "in", "USS Shaw explodes at Pearl Harbor, December 7, 1941 (U.S. Navy, National Archives)", {"visual2": I+"mareisland.jpg", "motion2": "right"}),
"33": (C+"dates.png", "still", None, {"visual2": I+"mareisland.jpg", "motion2": "left"}),
"34": (I+"mareisland.jpg", "left", "Mare Island Navy Yard and harbor, Vallejo, California, 1911 "+LOC, {"visual2": I+"mareisland_habs.jpg", "motion2": "in"}),
"35": (C+"colorado.png", "still", None, {"visual2": I+"honolulu.jpg", "motion2": "right"}),
"36": (C+"map_senders.png", "in", None, {"visual2": I+"springfield.jpg", "motion2": "in"}),
"37": (I+"hoover.jpg", "in", "VII  ·  Following the typewriters — J. Edgar Hoover, director of the FBI "+LOC, dict(P, visual2=I+"typewriter.jpg", motion2="in")),
"38": (C+"knew.png", "still", None, {"visual2": I+"springfield.jpg", "motion2": "right"}),
"39": (C+"spite.png", "still", None, {"visual2": I+"x_window.jpg", "motion2": "in"}),
"40": (C+"trail.png", "still", None, {"visual2": C+"map_senders.png", "motion2": "out"}),
"41": (C+"bills.png", "still", None, {"visual2": I+"x_sign.jpg", "motion2": "right"}),
"42": (C+"chase.png", "still", None, {"visual2": C+"map_coast.png", "motion2": "out"}),
"43": (C+"box.png", "still", "VIII  ·  The safe deposit box", dict(P, visual2=I+"x_face.jpg", motion2="in")),
"44": (I+"x_placard.jpg", "in", "FBI New York, file 65-11186, January 24, 1944 (FBI)", {"visual2": I+"mugshot.jpg", "motion2": "out"}),
"45": (C+"twothirds.png", "still", None, {"visual2": I+"shaw_ablaze.jpg", "motion2": "in"}),
"46": (C+"whoread.png", "still", "IX  ·  Who read the code", dict(P, visual2=C+"dancer.png", motion2="still")),
"47": (C+"friedman.png", "still", None, {"visual2": C+"map_route.png", "motion2": "in"}),
"48": (I+"ba_docks.jpg", "in", "Docks, Buenos Aires, early 1900s (National Photo Company, Library of Congress)", {"visual2": C+"map_route.png", "motion2": "out"}),
"49": (C+"argentina.png", "still", None, {"visual2": I+"ba_docks.jpg", "motion2": "right"}),
"50": (C+"reach.png", "still", None, {"visual2": I+"shaw_explodes.jpg", "motion2": "out"}),
"51": (I+"foley.jpg", "in", "X  ·  The plea — Foley Square, New York: the federal courthouse, 1954 "+LOC, dict(P, visual2=I+"x_placard.jpg", motion2="in")),
"52": (C+"trial.png", "still", None, {"visual2": I+"foley.jpg", "motion2": "left"}),
"53": (C+"husband.png", "still", None, {"visual2": I+"x_face.jpg", "motion2": "in"}),
"54": (C+"plea.png", "still", None, {"visual2": I+"foley.jpg", "motion2": "right"}),
"55": (I+"mareisland_habs.jpg", "in", "Mare Island Navy Yard, Vallejo, California (HABS, Library of Congress)", {"visual2": I+"bremerton_yard.jpg", "motion2": "left"}),
"56": (C+"disbelief.png", "still", None, {"visual2": I+"x_face.jpg", "motion2": "out"}),
"57": (C+"sentence.png", "still", None, {"visual2": I+"mugshot.jpg", "motion2": "in"}),
"58": (C+"spyor.png", "still", "XI  ·  Spy or censorship case", dict(P, visual2=I+"x_placard.jpg", motion2="in")),
"59": (C+"before.png", "still", None, {"visual2": I+"shaw_ablaze.jpg", "motion2": "in"}),
"60": (C+"released.png", "still", None, {"visual2": I+"dollshop.jpg", "motion2": "out"}),
"61": (C+"verdict.png", "still", "XII  ·  The verdict of the file", dict(P, visual2=C+"return.png", motion2="still")),
"62": (I+"dollshop.jpg", "out", "718 Madison Avenue, New York (FBI)", {"visual2": I+"x_face.jpg", "motion2": "out"}),
"63": (C+"signoff.png", "still", None, {}),
}
beats = []
for k in sorted(E):
    v, m, cap, ex = E[k]
    b = {"id": k, "visual": v, "motion": m}
    if cap: b["caption"] = cap
    b.update(ex); beats.append(b)
ch = json.load(open(f"{D}/chapters.json"))
json.dump({"music_db": -23, "beats": beats, "chapters": ch}, open(f"{D}/edit.json", "w"), indent=1, ensure_ascii=False)
missing = sorted({p for b in beats for key in ("visual", "visual2", "fallback", "fallback2") for p in [b.get(key)] if p and not os.path.exists(f"{D}/{p}")})
print(len(beats), "beats", "missing:", missing)
