"""Writes edit.json for the Alger Hiss video (run from anywhere).
Commons images arrive slowly (429): every Commons-only visual has a LoC/card fallback."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
I, C = "assets/img/", "assets/cards/"
P = {"pause_before": 1.2}
E = {
"01": (C+"release.png", "still", None, {"visual2": I+"canisters2.jpg", "motion2": "in"}),
"02": (C+"inventory.png", "still", None, {"visual2": C+"diag_evidence.png", "motion2": "still"}),
"03": (I+"canisters1.jpg", "in", "The pumpkin papers film canisters (National Archives)", {"visual2": I+"chambers_farm.jpg", "motion2": "left", "fallback2": I+"westminster_store.jpg"}),
"04": (I+"hiss_grandjury.jpg", "in", "Alger Hiss before a federal grand jury, December 1948", {"fallback": I+"hiss_1950.jpg", "visual2": I+"hiss_mug.jpg", "motion2": "in", "fallback2": I+"foley_1954.jpg"}),
"05": (C+"prop.png", "still", None, {"visual2": C+"diag_evidence.png", "motion2": "still"}),
"06": (C+"title.png", "still", None, {}),
"07": (I+"hiss_1926.jpg", "in", "II  ·  Two men — Alger Hiss, Johns Hopkins yearbook, 1926", dict(P, fallback=C+"map_case.png", visual2=I+"frankfurter_1939.jpg", motion2="left")),
"08": (I+"x_state.jpg", "in", "The State, War and Navy Building, home of the State Department (Library of Congress)", {"visual2": I+"sayre_1939.jpg", "motion2": "left"}),
"09": (I+"yalta_staff.jpg", "in", "Yalta, February 1945: Secretary of State Stettinius with US commanders (Library of Congress)", {"visual2": I+"yalta_big3b.jpg", "motion2": "in"}),
"10": (I+"chambers.jpg", "in", "Whittaker Chambers, 1948 (World-Telegram & Sun, Library of Congress)", {"visual2": C+"courier.png", "motion2": "still"}),
"11": (C+"courier.png", "still", None, {"visual2": I+"hiss_stettinius.jpg", "motion2": "in", "fallback2": I+"stettinius_fdr.jpg"}),
"12": (C+"purge.png", "still", "III  ·  The life preserver", dict(P, visual2=I+"chambers_bust.jpg", motion2="in")),
"13": (C+"preserver.png", "still", None, {"visual2": I+"canisters2.jpg", "motion2": "in"}),
"14": (C+"dumbwaiter.png", "still", None, {"visual2": C+"map_case.png", "motion2": "in"}),
"15": (I+"berle.jpg", "in", "Adolf A. Berle, Assistant Secretary of State", {"fallback": I+"sayre_1939.jpg", "visual2": I+"x_state.jpg", "motion2": "left"}),
"16": (I+"dies_gavel.jpg", "in", "IV  ·  August 1948 — the House Committee on Un-American Activities, 1938 (Harris & Ewing, LoC)", dict(P, visual2=I+"mundt_1940.jpg", motion2="in")),
"17": (C+"notprimarily.png", "still", None, {"visual2": I+"chambers.jpg", "motion2": "out"}),
"18": (I+"hiss_1950.jpg", "in", "Alger Hiss", {"fallback": I+"hiss_grandjury.jpg", "visual2": I+"dies_hearing.jpg", "motion2": "left", "fallback2": I+"dies_gavel.jpg"}),
"19": (I+"nixon_1950.jpg", "in", "Congressman Richard Nixon, about 1950", {"fallback": C+"aug7.png", "visual2": I+"mundt_1940.jpg", "motion2": "in"}),
"20": (C+"aug7.png", "still", None, {"visual2": I+"hiss_home.jpg", "motion2": "in"}),
"21": (C+"warbler.png", "still", "V  ·  The warbler and the hotel room", dict(P, visual2=I+"chambers_bust.jpg", motion2="in")),
"22": (C+"commodore.png", "still", None, {"visual2": I+"chambers.jpg", "motion2": "in"}),
"23": (C+"veryeasily.png", "still", None, {"visual2": I+"hiss_1950.jpg", "motion2": "in", "fallback2": I+"chambers_bust.jpg"}),
"24": (C+"libel.png", "still", "VI  ·  The Baltimore documents", dict(P, visual2=C+"map_case.png", motion2="in")),
"25": (C+"dumbwaiter2.png", "still", None, {"visual2": C+"map_evidence.png", "motion2": "in"}),
"26": (C+"baltimore.png", "still", None, {"visual2": I+"white_1939.jpg", "motion2": "in"}),
"27": (C+"athome.png", "still", None, {"visual2": I+"x_state.jpg", "motion2": "out"}),
"28": (C+"lied.png", "still", None, {"visual2": I+"chambers.jpg", "motion2": "in"}),
"29": (C+"diag_dates.png", "still", None, {"visual2": C+"dates.png", "motion2": "still"}),
"30": (I+"chambers_farm.jpg", "in", "VII  ·  The pumpkin — Whittaker Chambers's farm near Westminster, Maryland (HABS)", dict(P, fallback=I+"westminster_store.jpg", visual2=C+"map_evidence.png", motion2="in")),
"31": (C+"patch.png", "still", None, {"visual2": I+"canisters1.jpg", "motion2": "in"}),
"32": (C+"afterdark.png", "still", None, {"visual2": I+"canisters2.jpg", "motion2": "in"}),
"33": (I+"knap_nixon.jpg", "in", "Richard Nixon with the pumpkin-papers microfilm, 1950 (with journalist Ted Knap)", {"fallback": I+"canisters2.jpg", "visual2": I+"nixon_1950.jpg", "motion2": "in", "fallback2": I+"canisters1.jpg"}),
"34": (C+"kodak45.png", "still", "VIII  ·  Kodak", dict(P, visual2=I+"kodak_park.jpg", motion2="in")),
"35": (C+"kodak37.png", "still", None, {"visual2": I+"canisters1.jpg", "motion2": "out"}),
"36": (I+"hiss_grandjury.jpg", "in", "Alger Hiss testifies before the federal grand jury, December 15, 1948", {"fallback": C+"indicted.png", "visual2": C+"indicted.png", "motion2": "still"}),
"37": (C+"added.png", "still", None, {"visual2": C+"diag_evidence.png", "motion2": "still"}),
"38": (I+"foley_1954.jpg", "in", "IX  ·  Foley Square — the federal courthouse, New York (Library of Congress)", dict(P, visual2=C+"map_case.png", motion2="in")),
"39": (C+"witnesses.png", "still", None, {"visual2": I+"frankfurter_1939.jpg", "motion2": "in"}),
"40": (C+"woodstock.png", "still", None, {"visual2": I+"hiss_home.jpg", "motion2": "in"}),
"41": (C+"standards.png", "still", None, {"visual2": I+"fbi_chart.jpg", "motion2": "in", "fallback2": C+"baltimore.png"}),
"42": (C+"trials.png", "still", None, {"visual2": I+"foley_1954.jpg", "motion2": "in"}),
"43": (C+"guilty.png", "still", None, {"visual2": I+"hiss_mug.jpg", "motion2": "in", "fallback2": I+"hiss_1950.jpg"}),
"44": (I+"hiss_mugs14.jpg", "in", "Alger Hiss, federal prison record photographs", {"fallback": I+"hiss_mug.jpg", "visual2": I+"lewisburg.jpg", "motion2": "left", "fallback2": C+"map_case.png"}),
"45": (C+"forgery.png", "still", "X  ·  The typewriter question", dict(P, visual2=C+"baltimore.png", motion2="still")),
"46": (C+"tytell.png", "still", None, {"visual2": C+"woodstock.png", "motion2": "still"}),
"47": (C+"goddard.png", "still", None, {"visual2": I+"foley_1954.jpg", "motion2": "out"}),
"48": (C+"fbidoubt.png", "still", None, {"visual2": I+"fbi_chart.jpg", "motion2": "in", "fallback2": C+"standards.png"}),
"49": (C+"narrow.png", "still", None, {"visual2": C+"diag_evidence.png", "motion2": "still"}),
"50": (C+"whofound.png", "still", None, {"visual2": I+"hiss_home.jpg", "motion2": "out"}),
"51": (C+"notpumpkin.png", "still", None, {}),
"52": (C+"inventory2.png", "still", "XI  ·  What the film was", dict(P, visual2=I+"canisters1.jpg", motion2="in")),
"53": (C+"papers.png", "still", None, {"visual2": I+"nixon_flyer.jpg", "motion2": "in", "fallback2": I+"knap_nixon.jpg"}),
"54": (C+"wontwice.png", "still", None, {"visual2": I+"knap_nixon.jpg", "motion2": "in", "fallback2": I+"canisters2.jpg"}),
"55": (I+"venona_ales.jpg", "in", "XII  ·  Ales — Venona message 1822, March 30, 1945 (NSA)", dict(P, fallback=C+"ales.png", visual2=I+"yalta_big3.jpg", motion2="in")),
"56": (C+"ales.png", "still", None, {"visual2": I+"yalta_nara.jpg", "motion2": "in", "fallback2": I+"yalta_staff.jpg"}),
"57": (C+"archives.png", "still", None, {"visual2": I+"gardner.jpg", "motion2": "in", "fallback2": I+"stettinius_fdr.jpg"}),
"58": (C+"verdict_court.png", "still", "XIII  ·  The verdict of the file", dict(P, visual2=C+"baltimore.png", motion2="still")),
"59": (C+"verdict_doubt.png", "still", None, {"visual2": I+"chambers_bust.jpg", "motion2": "out"}),
"60": (C+"verdict_pumpkin.png", "still", None, {"visual2": I+"canisters2.jpg", "motion2": "out"}),
"61": (I+"hiss_1965.jpg", "in", None, {"fallback": I+"hiss_1950.jpg", "visual2": I+"chambers.jpg", "motion2": "out"}),
"62": (C+"signoff.png", "still", None, {}),
}
beats = []
for k in sorted(E):
    v, m, cap, ex = E[k]
    ex = dict(ex)
    fb2 = ex.pop("fallback2", None)
    # a Commons-only second shot that never arrived: use its stand-in, or drop it
    if ex.get("visual2") and not os.path.exists(f"{D}/{ex['visual2']}"):
        if fb2 and os.path.exists(f"{D}/{fb2}"):
            ex["visual2"] = fb2
        else:
            ex.pop("visual2"); ex.pop("motion2", None)
    # primary photo missing: switch to its fallback (or the fallback's fallback) and keep only the chapter title
    if not os.path.exists(f"{D}/{v}") and ex.get("fallback"):
        fb = ex.pop("fallback")
        if not os.path.exists(f"{D}/{fb}"):
            fb = ex.get("visual2") or fb
        v = fb
        m = "still" if v.startswith(C) else m
        cap = cap.split(" — ")[0] if cap and "  ·  " in cap else None
    ex.pop("fallback", None)
    if ex.get("visual2") == v:
        ex.pop("visual2"); ex.pop("motion2", None)
    b = {"id": k, "visual": v, "motion": m}
    if cap: b["caption"] = cap
    b.update(ex); beats.append(b)
missing = [x for b in beats for x in (b["visual"], b.get("visual2")) if x and not os.path.exists(f"{D}/{x}")]
assert not missing, missing
ch = json.load(open(f"{D}/chapters.json"))
json.dump({"music_db": -23, "beats": beats, "chapters": ch}, open(f"{D}/edit.json", "w"), indent=1, ensure_ascii=False)
print(len(beats), "beats")
