"""Writes edit.json for the Toebbe video (run from anywhere)."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
I, C = "assets/img/", "assets/cards/"
P = {"pause_before": 1.2}
E = {
"01": (C+"alicebob.png", "still", None, {"visual2": I+"cmpl_p1.jpg", "motion2": "in", "fallback2": I+"fbi_hq.jpg"}),
"02": (C+"alice.png", "still", None, {"visual2": I+"vc_build.jpg", "motion2": "in"}),
"03": (C+"bob.png", "still", None, {"visual2": I+"fbi_hq.jpg", "motion2": "in"}),
"04": (I+"nd_sea.jpg", "in", "A Virginia-class attack submarine, USS North Dakota, 2014 (U.S. Navy)", {"visual2": C+"map_drops.png", "motion2": "in"}),
"05": (C+"buyer.png", "still", None, {"visual2": C+"diag_control.png", "motion2": "still"}),
"06": (C+"title.png", "still", None, {}),
"07": (I+"annapolis_aerial.jpg", "in", "II  ·  The engineer — Annapolis, Maryland (Carol M. Highsmith, Library of Congress)", dict(P, visual2=I+"usna.jpg", motion2="left")),
"08": (C+"nr.png", "still", None, {"visual2": I+"pentagon.jpg", "motion2": "in"}),
"09": (I+"rickover58.jpg", "in", "Hyman G. Rickover, founder of Naval Reactors, 1958 (Library of Congress)", {"visual2": I+"shippingport.jpg", "motion2": "left"}),
"10": (C+"born.png", "still", None, {"visual2": I+"skipjack_mach.jpg", "motion2": "in"}),
"11": (C+"diag_reactor.png", "still", None, {"visual2": I+"carter_rickover.jpg", "motion2": "in"}),
"12": (I+"vermont20.jpg", "left", "USS Vermont (SSN-792), Virginia class, Groton, Connecticut, 2020 (U.S. Navy)", {"visual2": I+"virginia04.jpg", "motion2": "in", "fallback2": I+"nd_sea.jpg"}),
"13": (C+"apr1.png", "still", "III  ·  The letter", dict(P, visual2=I+"pittsburgh.jpg", motion2="in")),
"14": (C+"hoax.png", "still", None, {"visual2": I+"cmpl_p2.jpg", "motion2": "in", "fallback2": C+"offer.png"}),
"15": (C+"offer.png", "still", None, {"visual2": I+"pittsburgh.jpg", "motion2": "left"}),
"16": (C+"dec2020.png", "still", "IV  ·  The package changes hands", dict(P, visual2=I+"fbi_hq.jpg", motion2="in")),
"17": (C+"why.png", "still", None, {"visual2": C+"brazil.png", "motion2": "still"}),
"18": (C+"brazil.png", "still", None, {"visual2": I+"vc_build.jpg", "motion2": "left"}),
"19": (I+"fbi_hq.jpg", "in", "V  ·  Bob — FBI headquarters, Washington (Carol M. Highsmith, Library of Congress)", dict(P, visual2=C+"alicebob.png", motion2="still")),
"20": (C+"names.png", "still", None, {"visual2": C+"alicebob.png", "motion2": "still"}),
"21": (C+"monero.png", "still", None, {"visual2": C+"diag_control.png", "motion2": "still"}),
"22": (C+"letrun.png", "still", None, {"visual2": I+"fbi_hq.jpg", "motion2": "out"}),
"23": (C+"flag.png", "still", "VI  ·  The signal", dict(P, visual2=C+"map_home.png", motion2="in")),
"24": (I+"fbi_hq.jpg", "left", None, {"visual2": C+"proves.png", "motion2": "still"}),
"25": (C+"proves.png", "still", None, {"visual2": C+"diag_control.png", "motion2": "still"}),
"26": (C+"goodfaith.png", "still", "VII  ·  Half a sandwich", dict(P, visual2=C+"map_drops.png", motion2="in")),
"27": (I+"jefferson_farm.jpg", "in", "Farmland near Shenandoah Junction, Jefferson County, West Virginia (Highsmith, LoC)", {}),
"28": (C+"sandwich.png", "still", None, {"visual2": I+"jefferson_barn.jpg", "motion2": "in"}),
"29": (C+"key.png", "still", None, {"visual2": I+"skipjack_mach.jpg", "motion2": "left"}),
"30": (I+"vc_build.jpg", "in", "A Virginia-class submarine under construction (U.S. Navy)", {"visual2": I+"delaware19.jpg", "motion2": "in", "fallback2": I+"vermont20.jpg"}),
"31": (C+"sitter.png", "still", "VIII  ·  A Band-Aid and a packet of gum", dict(P, visual2=C+"map_drops.png", motion2="in")),
"32": (I+"franklin_field.jpg", "in", "A cornfield in Franklin Township, Pennsylvania (Highsmith, LoC); the drop site itself is not public", {"visual2": C+"bandaid.png", "motion2": "still"}),
"33": (C+"gum.png", "still", None, {"visual2": C+"map_drops.png", "motion2": "in"}),
"34": (C+"partner.png", "still", None, {}),
"35": (C+"careful.png", "still", "IX  ·  Careful in every way but one", dict(P, visual2=C+"alicebob.png", motion2="still")),
"36": (C+"diag_control.png", "still", None, {"visual2": I+"jefferson_barn.jpg", "motion2": "out"}),
"37": (C+"experts.png", "still", None, {"visual2": I+"franklin_field.jpg", "motion2": "in"}),
"38": (C+"engineer.png", "still", None, {"visual2": I+"nd_sea.jpg", "motion2": "out"}),
"39": (I+"shenandoah.jpg", "in", "X  ·  The last drop — the Shenandoah at Harpers Ferry, Jefferson County, W.Va. (Highsmith, LoC)", dict(P, visual2=C+"map_drops.png", motion2="in")),
"40": (C+"arrest.png", "still", None, {"visual2": I+"jefferson_farm.jpg", "motion2": "out"}),
"41": (C+"notkgb.png", "still", None, {"visual2": I+"annapolis_harbor.jpg", "motion2": "in"}),
"42": (I+"spa_creek.jpg", "in", "XI  ·  The house in Annapolis — Spa Creek, Annapolis (Highsmith, LoC)", dict(P, visual2=C+"gobag.png", motion2="still")),
"43": (C+"gobag.png", "still", None, {"visual2": I+"annapolis_harbor.jpg", "motion2": "left"}),
"44": (C+"defense.png", "still", None, {"visual2": I+"annapolis_aerial.jpg", "motion2": "out"}),
"45": (C+"notfound.png", "still", None, {"visual2": C+"monero.png", "motion2": "still"}),
"46": (C+"guilty1.png", "still", "XII  ·  The deal the judge refused", dict(P, visual2=I+"martinsburg.jpg", motion2="in")),
"47": (I+"houston.jpg", "in", "William J. Houston, commander of US submarine forces in 2022, Director of Naval Reactors from 2024 (U.S. Navy)", {"visual2": I+"rickover55.jpg", "motion2": "in", "fallback2": I+"rickover58.jpg"}),
"48": (C+"rejected.png", "still", None, {"visual2": I+"houston.jpg", "motion2": "out"}),
"49": (C+"binding.png", "still", None, {"visual2": C+"guilty1.png", "motion2": "still"}),
"50": (C+"guilty2.png", "still", None, {}),
"51": (I+"martinsburg.jpg", "in", "XIII  ·  Two sentences — downtown Martinsburg, West Virginia (Highsmith, LoC)", dict(P, visual2=C+"guilty2.png", motion2="still")),
"52": (C+"s232.png", "still", None, {"visual2": I+"vermont20.jpg", "motion2": "in"}),
"53": (C+"s262.png", "still", None, {"visual2": I+"spa_creek.jpg", "motion2": "out"}),
"54": (C+"letters.png", "still", None, {"visual2": I+"martinsburg.jpg", "motion2": "left"}),
"55": (C+"danger.png", "still", None, {"visual2": I+"warner.jpg", "motion2": "in", "fallback2": I+"vc_build.jpg"}),
"56": (C+"whymore.png", "still", None, {"visual2": C+"s262.png", "motion2": "still"}),
"57": (C+"fair.png", "still", None, {"visual2": I+"houston.jpg", "motion2": "in"}),
"58": (C+"verdict.png", "still", "XIV  ·  The verdict of the file", dict(P, visual2=C+"diag_control_fbi.png", motion2="still")),
"59": (C+"diag_control_fbi.png", "still", None, {"visual2": I+"rickover58.jpg", "motion2": "out"}),
"60": (I+"delaware19.jpg", "out", "USS Delaware (SSN-791), Virginia class, sea trials, 2019 (U.S. Navy)", {"fallback": I+"nd_sea.jpg", "visual2": I+"vermont20.jpg", "motion2": "out"}),
"61": (C+"signoff.png", "still", None, {}),
}
beats = []
for k in sorted(E):
    v, m, cap, ex = E[k]
    ex = dict(ex)
    fb2 = ex.pop("fallback2", None)
    # a Commons-only second shot that never arrived: use its stand-in, or drop it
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
missing = [p for b in beats for p in (b["visual"], b.get("visual2"), b.get("fallback")) if p and not os.path.exists(f"{D}/{p}")]
print(len(beats), "beats; missing:", missing)
