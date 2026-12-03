"""Writes edit.json for the Bentley video (run from anywhere)."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
I, C = "assets/img/", "assets/cards/"
P = {"pause_before": 1.2}
LOC_WT = "New York World-Telegram & Sun, Library of Congress"
E = {
"01": (C+"headline.png", "in", None, {"visual2": I+"x_bentley_face.jpg", "motion2": "in"}),
"02": (I+"bentley_hearing.jpg", "in", "Elizabeth Bentley during her 1948 testimony (press photos, Wikimedia Commons)", {"fallback": I+"bentley_portrait.jpg", "visual2": I+"x_bentley_face.jpg", "motion2": "in"}),
"03": (C+"tally.png", "still", None, {"visual2": I+"hoover.jpg", "motion2": "in"}),
"04": (C+"twoverdicts.png", "still", None, {}),
"05": (I+"bentley_portrait.jpg", "in", f"Elizabeth Bentley, 1948 ({LOC_WT})", {"visual2": I+"x_bentley_face.jpg", "motion2": "in"}),
"06": (C+"title.png", "still", None, {}),
"07": (I+"vassar2.jpg", "left", "II  ·  Vassar to the party — Vassar College, Poughkeepsie, New York (Library of Congress)", dict(P, visual2=I+"vassar.jpg", motion2="right")),
"08": (C+"map_warning.png", "in", None, {"visual2": I+"vassar2.jpg", "motion2": "right"}),
"09": (C+"dust.png", "still", None, {"visual2": I+"bentley_happy.jpg", "motion2": "in"}),
"10": (C+"library.png", "still", None, {"visual2": I+"x_station.jpg", "motion2": "left"}),
"11": (I+"golos.jpg", "in", "III  ·  Jacob Golos — undated photograph, widely circulated after his death (Wikimedia Commons)", dict(P, fallback=C+"golos.png", visual2=C+"golos.png", motion2="still")),
"12": (C+"realname.png", "still", None, {"visual2": I+"bentley_portrait.jpg", "motion2": "in"}),
"13": (I+"justice.jpg", "left", "In front of the Department of Justice Building, Washington, 1935 (Harris & Ewing, Library of Congress)", {"visual2": C+"fara.png", "motion2": "still"}),
"14": (C+"map_route.png", "in", "IV  ·  The knitting bag", dict(P, visual2=I+"pennstation.jpg", motion2="right")),
"15": (I+"silvermaster.jpg", "in", "Nathan Gregory Silvermaster, 1948 (Wikimedia Commons)", {"fallback": I+"x_station.jpg", "visual2": I+"x_station.jpg", "motion2": "left"}),
"16": (C+"films.png", "still", None, {"visual2": I+"wpb_seal.jpg", "motion2": "in"}),
"17": (C+"sources.png", "still", None, {"visual2": I+"x_bentley_cat.jpg", "motion2": "in"}),
"18": (I+"hdw_treasury.jpg", "in", "Harry Dexter White at the Treasury, 1939 (Harris & Ewing, Library of Congress)", {"visual2": I+"x_hdw_chart.jpg", "motion2": "left"}),
"19": (C+"nov43.png", "still", "V  ·  After Golos", dict(P, visual2=I+"x_bentley_face.jpg", motion2="in")),
"20": (C+"akhmerov.png", "still", None, {"visual2": I+"wpb_seal.jpg", "motion2": "out"}),
"21": (I+"browder_c.jpg", "in", "Earl Browder, Communist Party leader, 1939 (Wikimedia Commons)", {"fallback": C+"puppet.png", "visual2": C+"puppet.png", "motion2": "still"}),
"22": (I+"lee.jpg", "in", "Duncan Lee, 1948 (Wikimedia Commons)", {"fallback": C+"koch.png", "visual2": C+"koch.png", "motion2": "still"}),
"23": (C+"drinking.png", "still", None, {"visual2": I+"bentley_happy.jpg", "motion2": "out"}),
"24": (C+"newhaven.png", "still", "VI  ·  The walk-in", dict(P, visual2=C+"map_route.png", motion2="in")),
"25": (C+"gangsters.png", "still", None, {"visual2": I+"x_bentley_face.jpg", "motion2": "out"}),
"26": (C+"walls.png", "still", None, {"visual2": C+"map_route.png", "motion2": "in"}),
"27": (I+"hoover.jpg", "in", "J. Edgar Hoover, Director of the FBI, 1948 (Library of Congress)", {"visual2": I+"bentley_portrait.jpg", "motion2": "out"}),
"28": (C+"hoover.png", "still", None, {"visual2": I+"hdw_treasury.jpg", "motion2": "in"}),
"29": (C+"gregory.png", "still", None, {"visual2": I+"hoover.jpg", "motion2": "out"}),
"30": (C+"chain.png", "in", "VII  ·  The warning from London", dict(P, visual2=C+"map_warning.png", motion2="in")),
"31": (C+"philby.png", "still", None, {"visual2": C+"map_warning.png", "motion2": "out"}),
"32": (C+"cut.png", "still", None, {"visual2": I+"kremlin.jpg", "motion2": "in"}),
"33": (C+"agents.png", "still", None, {"visual2": I+"hoover.jpg", "motion2": "in"}),
"34": (C+"doubleagent.png", "still", None, {"visual2": I+"x_bentley_face.jpg", "motion2": "in"}),
"35": (C+"whyproof.png", "still", "VIII  ·  Why it could not be proved", dict(P, visual2=I+"bentley_portrait.jpg", motion2="out")),
"36": (I+"gardner.jpg", "in", "Meredith Gardner (far left) with Army codebreakers (NSA, Wikimedia Commons)", {"fallback": C+"venona46.png", "visual2": C+"venona46.png", "motion2": "still"}),
"37": (I+"venona_doc.jpg", "in", "A Venona decrypt — an atomic-espionage message, not about Bentley (NARA, Wikimedia Commons)", {"fallback": C+"revised.png", "visual2": C+"revised.png", "motion2": "still"}),
"38": (I+"hdw_treasury.jpg", "left", None, {"visual2": I+"x_hdw_chart.jpg", "motion2": "in"}),
"39": (C+"grandjury.png", "still", None, {"visual2": I+"justice.jpg", "motion2": "left"}),
"40": (C+"headline.png", "in", "IX  ·  The Red Spy Queen", dict(P, visual2=I+"bentley_happy.jpg", motion2="in")),
"41": (I+"bentley_hearing.jpg", "left", "Press photos of Bentley during her July 1948 testimony (Wikimedia Commons)", {"fallback": I+"bentley_portrait.jpg", "visual2": I+"x_bentley_cat.jpg", "motion2": "in"}),
"42": (I+"chambers_bust.jpg", "in", f"Whittaker Chambers, 1948 ({LOC_WT})", {"visual2": C+"backstop.png", "motion2": "still"}),
"43": (I+"dies_hearing.jpg", "left", "A House committee hearing room, 1938 (the earlier Dies Committee; Harris & Ewing, Library of Congress)", {"visual2": I+"hdw_treasury.jpg", "motion2": "out"}),
"44": (C+"mtp.png", "still", "X  ·  The trials", dict(P, visual2=I+"bentley_portrait.jpg", motion2="in")),
"45": (C+"remington.png", "still", None, {"visual2": I+"x_bentley_cat.jpg", "motion2": "in"}),
"46": (C+"may.png", "still", None, {"visual2": C+"remington.png", "motion2": "still"}),
"47": (C+"trials.png", "still", None, {"visual2": I+"bentley_happy.jpg", "motion2": "in"}),
"48": (C+"witness.png", "still", "XI  ·  The witness problem", dict(P, visual2=I+"x_bentley_face.jpg", motion2="in")),
"49": (C+"grew.png", "still", None, {"visual2": I+"wpb_seal.jpg", "motion2": "out"}),
"50": (C+"plates.png", "still", None, {"visual2": I+"hdw_treasury.jpg", "motion2": "in"}),
"51": (I+"bentley_happy.jpg", "in", f"Elizabeth Bentley, 1948 ({LOC_WT})", {"visual2": I+"bentley_portrait.jpg", "motion2": "out"}),
"52": (C+"died.png", "still", None, {"visual2": I+"x_bentley_cat.jpg", "motion2": "out"}),
"53": (C+"release95.png", "still", "XII  ·  The second witness", dict(P, visual2=C+"covernames.png", motion2="in")),
"54": (C+"covernames.png", "in", None, {"visual2": I+"hdw_treasury.jpg", "motion2": "in"}),
"55": (C+"notproves.png", "still", None, {"visual2": I+"currie_1939.jpg", "motion2": "in"}),
"56": (C+"critics.png", "still", None, {"visual2": I+"x_hdw_chart.jpg", "motion2": "left"}),
"57": (C+"mainpoints.png", "still", None, {"visual2": I+"bentley_portrait.jpg", "motion2": "in"}),
"58": (C+"verdict.png", "still", "XIII  ·  The verdict of the file", dict(P, visual2=I+"x_bentley_face.jpg", motion2="in")),
"59": (C+"cost.png", "still", None, {"visual2": I+"x_hearing_table.jpg", "motion2": "right"}),
"60": (I+"bentley_portrait.jpg", "out", None, {"visual2": C+"map_warning.png", "motion2": "in"}),
"61": (C+"signoff.png", "still", None, {}),
}
beats = []
for k in sorted(E):
    v, m, cap, ex = E[k]
    b = {"id": k, "visual": v, "motion": m}
    if cap: b["caption"] = cap
    b.update(ex); beats.append(b)
ch = json.load(open(f"{D}/chapters.json"))
json.dump({"music_db": -23, "beats": beats, "chapters": ch}, open(f"{D}/edit.json", "w"), indent=1, ensure_ascii=False)
print(len(beats), "beats")
