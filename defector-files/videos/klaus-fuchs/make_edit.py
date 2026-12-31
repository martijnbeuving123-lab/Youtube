"""Writes edit.json for the Fuchs video (run from anywhere)."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
I, C = "assets/img/", "assets/cards/"
E = {
"01": (C+"noevidence.png", "still", None, {"visual2": I+"harwell_gate.jpg", "motion2": "in"}),
"02": (I+"fuchs_badge.jpg", "in", "Klaus Fuchs, Los Alamos identification photograph (Los Alamos National Laboratory)", {}),
"03": (C+"interviewer.png", "still", None, {"visual2": I+"harwell_1957.jpg", "motion2": "left"}),
"04": (I+"trinity_16ms.jpg", "in", "Trinity test, 16 milliseconds after detonation, July 16, 1945", {"visual2": C+"ninety.png", "motion2": "still"}),
"05": (C+"chain.png", "in", None, {}),
"06": (C+"wascase.png", "still", None, {"visual2": I+"x_badge_face.jpg", "motion2": "in"}),
"07": (C+"title.png", "still", None, {}),
"08": (C+"map_europe.png", "in", "I  ·  The red fox", {"pause_before": 1.2, "visual2": I+"fuchs_police.jpg", "motion2": "in"}),
"09": (C+"kiel.png", "still", None, {}),
"10": (C+"reichstag.png", "still", None, {"visual2": C+"map_europe.png", "motion2": "left"}),
"11": (C+"england.png", "still", None, {"visual2": I+"fuchs_police.jpg", "motion2": "out"}),
"12": (I+"poynting.jpg", "left", "Poynting Physics Building, University of Birmingham (modern view)", {"fallback": C+"map_europe.png"}),
"13": (C+"subject.png", "still", None, {"visual2": I+"fuchs_police.jpg", "motion2": "in"}),
"14": (C+"report1934.png", "in", "II  ·  The 1934 warning", {"pause_before": 1.2}),
"15": (C+"reasonable.png", "still", None, {"visual2": I+"x_badge_face.jpg", "motion2": "out"}),
"16": (C+"sonya.png", "still", None, {"visual2": C+"map_europe.png", "motion2": "in"}),
"17": (C+"why.png", "still", None, {}),
"18": (C+"nyc.png", "still", "III  ·  Raymond", {"pause_before": 1.2}),
"19": (I+"gold_exhibit.jpg", "in", "Harry Gold: Government Exhibit 5, US v. Rosenberg (National Archives)", {"visual2": I+"x_gold_face.jpg", "motion2": "in"}),
"20": (C+"signal.png", "in", None, {}),
"21": (I+"x_badge_face.jpg", "in", "IV  ·  Los Alamos", {"pause_before": 1.2, "visual2": C+"map_nm.png", "motion2": "in"}),
"22": (I+"gadget_readied.jpg", "in", "The Trinity device in its tower, July 1945", {"fallback": I+"trinity_tower.jpg", "visual2": I+"greenglass_sketch.jpg", "motion2": "in"}),
"23": (C+"bradbury.png", "still", None, {"visual2": I+"fuchs_badge.jpg", "motion2": "out"}),
"24": (C+"santafe.png", "in", None, {"visual2": C+"map_nm.png", "motion2": "right"}),
"25": (C+"albuquerque.png", "still", None, {"visual2": I+"x_jello_top.jpg", "motion2": "in"}),
"26": (I+"trinity_tower.jpg", "in", "The Trinity tower, New Mexico, 1945", {}),
"27": (I+"trinity_color.jpg", "in", "Trinity, July 16, 1945 (photograph by Jack Aeby)", {"visual2": I+"trinity_15s.jpg", "motion2": "out"}),
"28": (I+"fatman_tinian.jpg", "in", "A Fat Man bomb, the implosion design, on Tinian, 1945", {"fallback": I+"trinity_15s.jpg"}),
"29": (I+"harwell_1957.jpg", "left", "V  ·  Harwell", {"pause_before": 1.2, "visual2": I+"harwell_gate.jpg", "motion2": "in"}),
"30": (C+"feklisov.png", "still", None, {}),
"31": (I+"joe1_pred.jpg", "in", "US Weather Bureau map of the probable source of the debris, 1949", {"visual2": I+"x_joe1_contours.jpg", "motion2": "in"}),
"32": (C+"years.png", "still", None, {"visual2": I+"trinity_15s.jpg", "motion2": "in"}),
"33": (I+"gardner.jpg", "left", "VI  ·  Venona: codebreakers at Arlington Hall (NSA)", {"pause_before": 1.2}),
"34": (C+"charles.png", "in", None, {}),
"35": (C+"problem.png", "still", None, {"visual2": I+"gardner.jpg", "motion2": "right"}),
"36": (C+"nothing.png", "still", None, {}),
"37": (C+"opening.png", "still", None, {"visual2": I+"harwell_gate.jpg", "motion2": "in"}),
"38": (C+"skardon.png", "still", "VII  ·  The interviews", {"pause_before": 1.2}),
"39": (C+"dec21.png", "still", None, {"visual2": I+"harwell_1957.jpg", "motion2": "right"}),
"40": (I+"harwell_gate.jpg", "in", "AERE Harwell, main gate (modern view)", {"visual2": I+"fuchs_police.jpg", "motion2": "in"}),
"41": (C+"jan24.png", "still", None, {}),
"42": (C+"stay.png", "still", None, {}),
"43": (C+"promise.png", "still", None, {"visual2": I+"x_badge_face.jpg", "motion2": "in"}),
"44": (C+"untested.png", "still", None, {}),
"45": (C+"arrested.png", "still", "VIII  ·  Ninety minutes", {"pause_before": 1.2, "visual2": I+"fuchs_badge.jpg", "motion2": "out"}),
"46": (C+"oldbailey.png", "still", None, {}),
"47": (C+"ninety.png", "still", None, {"visual2": I+"gardner.jpg", "motion2": "in"}),
"48": (C+"scrubs.png", "still", "IX  ·  The chain", {"pause_before": 1.2}),
"49": (I+"x_gold_face.jpg", "in", "Harry Gold (National Archives, trial exhibit)", {}),
"50": (I+"jello.jpg", "in", "The Jell-O box exhibit, US v. Rosenberg (National Archives)", {"visual2": I+"x_jello_top.jpg", "motion2": "in"}),
"51": (I+"greenglass_mug.jpg", "left", "David Greenglass, 1950 (US Department of Justice)", {"visual2": I+"x_greenglass_front.jpg", "motion2": "in"}),
"52": (I+"julius_arrest.jpg", "in", "Julius Rosenberg, arrest photograph, 1950 (National Archives)", {"visual2": C+"chain.png", "motion2": "still"}),
"53": (C+"howmuch.png", "still", "X  ·  What it cost", {"pause_before": 1.2, "visual2": I+"x_sketch_core.jpg", "motion2": "in"}),
"54": (C+"bethe.png", "still", None, {}),
"55": (C+"check.png", "still", None, {"visual2": I+"trinity_color.jpg", "motion2": "in"}),
"56": (C+"citizenship.png", "still", None, {"visual2": I+"fuchs_police.jpg", "motion2": "out"}),
"57": (C+"eastberlin.png", "still", None, {}),
"58": (I+"grave.jpg", "in", "Grave of Klaus Fuchs, Friedrichsfelde Cemetery, Berlin", {}),
"59": (C+"verdict.png", "still", "XI  ·  The verdict of the file", {"pause_before": 1.2, "visual2": I+"harwell_1957.jpg", "motion2": "right"}),
"60": (C+"stillclosed.png", "still", None, {}),
"61": (I+"fuchs_badge.jpg", "out", None, {}),
"62": (C+"signoff.png", "still", None, {}),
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
