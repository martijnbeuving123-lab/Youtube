"""Writes edit.json for the John Walker video (run from anywhere)."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
I, C = "assets/img/", "assets/cards/"
P = {"pause_before": 1.2}
E = {
"01": (C+"rollcall.png", "still", None, {"visual2": I+"x_face.jpg", "motion2": "in"}),
"02": (C+"alarm.png", "still", None, {"visual2": I+"fbi_hq.jpg", "motion2": "left"}),
"03": (I+"x_passport.jpg", "in", "John A. Walker Jr., passport issued December 1982 (FBI)", {"visual2": I+"x_face.jpg", "motion2": "in"}),
"04": (C+"keys.png", "still", None, {"visual2": I+"kw7.jpg", "motion2": "in", "fallback2": C+"diag_keylist.png"}),
"05": (I+"fbi2019.jpg", "left", "Walker's retired-Navy ID card, passport and Virginia driver's license (FBI)", {"visual2": I+"x_navyid.jpg", "motion2": "in"}),
"06": (C+"title.png", "still", None, {}),
"07": (I+"scranton_loc.jpg", "in", "II  ·  The radioman — Scranton, Pennsylvania: the Electric City sign, restored 2008 (Carol M. Highsmith, Library of Congress)", dict(P, fallback=C+"map_east.png", visual2=C+"map_east.png", motion2="in")),
"08": (C+"loot.png", "still", None, {"visual2": I+"scranton_loc.jpg", "motion2": "out", "fallback2": C+"map_east.png"}),
"09": (C+"radioman.png", "still", None, {"visual2": I+"chollas.jpg", "motion2": "in"}),
"10": (I+"skipjack.jpg", "in", "Aboard a U.S. nuclear submarine, 1959: USS Skipjack (U.S. News & World Report, Library of Congress)", {"visual2": C+"map_east.png", "motion2": "in"}),
"11": (I+"bolivar.jpg", "in", "USS Simon Bolivar (SSBN-641) (U.S. Navy)", {}),
"12": (C+"map_east.png", "in", None, {"visual2": I+"nimitz_norfolk.jpg", "motion2": "left"}),
"13": (I+"emb76.jpg", "in", "III  ·  The walk-in — the Soviet embassy, 1125 16th Street NW, Washington, 1976 (Library of Congress)", dict(P, visual2=C+"cipher.png", motion2="still")),
"14": (I+"emb_antennas.jpg", "in", "Antennas atop the Soviet embassy, Washington, 1975 (Library of Congress)", {"visual2": I+"emb_1920.jpg", "motion2": "in"}),
"15": (I+"kw7.jpg", "in", "KW-7 \"Orestes\" cipher machine, National Cryptologic Museum (Daderot, CC0)", {"fallback": C+"diag_keylist.png", "visual2": C+"diag_keylist.png", "motion2": "still"}),
"16": (I+"pueblo.jpg", "left", "IV  ·  The Pueblo question — USS Pueblo (AGER-2) off San Diego, 1967 (U.S. Navy)", dict(P, fallback=C+"pueblo.png", visual2=C+"pueblo.png", motion2="still")),
"17": (C+"coincidence.png", "still", None, {"visual2": C+"map_world.png", "motion2": "in"}),
"18": (C+"desk.png", "still", None, {"visual2": I+"x_license.jpg", "motion2": "in"}),
"19": (I+"ntc74.jpg", "left", "V  ·  The friend — Naval Training Center San Diego, early 1970s (U.S. Navy)", dict(P, fallback=C+"map_ca.png", visual2=C+"map_ca.png", motion2="in")),
"20": (I+"whitworth.jpg", "in", "Jerry Whitworth, USS Enterprise cruise book, 1982–83 (U.S. Navy)", {"visual2": I+"chollas.jpg", "motion2": "left"}),
"21": (C+"sailboat.png", "still", None, {}),
"22": (I+"niagara67.jpg", "left", "USS Niagara Falls (AFS-3), about 1967 (U.S. Navy)", {"fallback": I+"nimitz76.jpg", "visual2": C+"map_east.png", "motion2": "in"}),
"23": (C+"israel.png", "still", None, {"visual2": I+"whitworth.jpg", "motion2": "in"}),
"24": (I+"constellation78.jpg", "left", "USS Niagara Falls (AFS-3) supplying the carrier USS Constellation, about 1978 (U.S. Navy)", {"fallback": C+"map_world.png", "visual2": I+"diego.jpg", "motion2": "in", "fallback2": C+"map_world.png"}),
"25": (C+"price.png", "still", None, {"visual2": I+"enterprise82.jpg", "motion2": "in", "fallback2": I+"niagara67.jpg"}),
"26": (C+"retired.png", "still", "VI  ·  The family business", dict(P, visual2=I+"x_navyid.jpg", motion2="in")),
"27": (C+"pi.png", "still", None, {"visual2": I+"x_license.jpg", "motion2": "in"}),
"28": (C+"daughter.png", "still", None, {}),
"29": (C+"arthur.png", "still", None, {"visual2": I+"nimitz_norfolk.jpg", "motion2": "in"}),
"30": (C+"michael.png", "still", None, {"visual2": I+"nimitz76.jpg", "motion2": "in"}),
"31": (I+"nimitz76.jpg", "left", "USS Nimitz (CVN-68) with two cruisers, about 1976 (U.S. Navy)", {"visual2": C+"diag_ring.png", "motion2": "still"}),
"32": (C+"diag_ring.png", "still", None, {}),
"33": (C+"never.png", "still", "VII  ·  Why the Navy never noticed", dict(P, visual2=I+"kw7.jpg", motion2="out")),
"34": (C+"nohole.png", "still", None, {"visual2": I+"x_passport.jpg", "motion2": "in"}),
"35": (C+"kmart.png", "still", None, {}),
"36": (C+"onlyalarm.png", "still", None, {"visual2": I+"x_face.jpg", "motion2": "in"}),
"37": (C+"rus.png", "still", "VIII  ·  Letters from RUS", dict(P, visual2=I+"whitworth.jpg", motion2="out")),
"38": (C+"giveup.png", "still", None, {"visual2": I+"x_kw7.jpg", "motion2": "in"}),
"39": (C+"cracking.png", "still", None, {"visual2": C+"diag_ring.png", "motion2": "still"}),
"40": (C+"call.png", "still", "IX  ·  The call", dict(P, visual2=I+"fbi_hq.jpg", motion2="in")),
"41": (C+"bitter.png", "still", None, {"visual2": C+"map_east.png", "motion2": "in"}),
"42": (C+"confirms.png", "still", None, {}),
"43": (C+"polygraph.png", "still", None, {"visual2": I+"fbi_hq.jpg", "motion2": "left"}),
"44": (C+"whocaught.png", "still", None, {"visual2": I+"emb_antennas.jpg", "motion2": "in"}),
"45": (C+"map_drive.png", "in", "X  ·  Poolesville", dict(P, visual2=I+"poolesville.jpg", motion2="left")),
"46": (I+"poolesville_rd.jpg", "in", "Kilmain, Whites Ferry Road, near Poolesville, Maryland (Historic American Buildings Survey, Library of Congress)", {"visual2": I+"poolesville.jpg", "motion2": "right"}),
"47": (C+"bag.png", "still", None, {"visual2": I+"nimitz76.jpg", "motion2": "in"}),
"48": (I+"rockville.jpg", "right", "Rockville, Maryland, about 1980 (Carol M. Highsmith, Library of Congress)", {"visual2": C+"nopackage.png", "motion2": "still"}),
"49": (C+"330.png", "still", "XI  ·  The motel", dict(P, visual2=C+"map_drive.png", motion2="in")),
"50": (C+"elevator.png", "still", None, {"visual2": I+"fbi_hq.jpg", "motion2": "in"}),
"51": (I+"nimitz_norfolk.jpg", "left", "XII  ·  The ring falls — USS Nimitz at Norfolk, 1978 (U.S. Navy)", dict(P, visual2=I+"nimitz76.jpg", motion2="in")),
"52": (C+"arthur_life.png", "still", None, {"visual2": I+"nimitz_norfolk.jpg", "motion2": "right"}),
"53": (I+"whitworth.jpg", "in", "Jerry Whitworth (U.S. Navy)", {"visual2": C+"map_ca.png", "motion2": "in"}),
"54": (C+"deal.png", "still", None, {"visual2": I+"x_passport.jpg", "motion2": "out"}),
"55": (C+"365.png", "still", None, {"visual2": I+"whitworth.jpg", "motion2": "out"}),
"56": (I+"weinberger_loc.jpg", "in", "XIII  ·  What it cost — Caspar Weinberger, Secretary of Defense, 1981 (U.S. News & World Report, Library of Congress)", dict(P, fallback=C+"weinberger.png", visual2=C+"weinberger.png", motion2="still")),
"57": (C+"estimates.png", "still", None, {"visual2": C+"uncanny.png", "motion2": "still"}),
"58": (C+"money.png", "still", None, {"visual2": I+"emb_chancery.jpg", "motion2": "in"}),
"59": (C+"verdict.png", "still", "XIV  ·  The verdict of the file", dict(P, visual2=I+"kw7.jpg", motion2="in")),
"60": (C+"diag_ring_out.png", "still", None, {}),
"61": (I+"x_passport.jpg", "out", None, {"visual2": I+"x_face.jpg", "motion2": "out"}),
"62": (C+"signoff.png", "still", None, {}),
}
beats = []
for k in sorted(E):
    v, m, cap, ex = E[k]
    ex = dict(ex)
    fb2 = ex.pop("fallback2", None)
    # a Commons-only second shot that never arrived: use its card stand-in, or drop it
    if ex.get("visual2") and not os.path.exists(f"{D}/{ex['visual2']}"):
        if fb2:
            ex["visual2"] = fb2
        else:
            ex.pop("visual2"); ex.pop("motion2", None)
    # primary photo missing: switch to its fallback here and keep only the chapter title of the caption
    if not os.path.exists(f"{D}/{v}") and ex.get("fallback"):
        v = ex.pop("fallback")
        cap = cap.split(" — ")[0] if cap and "  ·  " in cap else None
    b = {"id": k, "visual": v, "motion": m}
    if cap: b["caption"] = cap
    b.update(ex); beats.append(b)
ch = json.load(open(f"{D}/chapters.json"))
json.dump({"music_db": -23, "beats": beats, "chapters": ch}, open(f"{D}/edit.json", "w"), indent=1, ensure_ascii=False)
print(len(beats), "beats")
