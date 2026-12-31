"""Writes edit.json for the Hanssen video (run from anywhere)."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
I, C = "assets/img/", "assets/cards/"
E = {
"01": (C+"assign.png", "still", None, {"visual2": I+"fbi_bldg.jpg", "motion2": "in"}),
"02": (I+"fbi_portrait.jpg", "in", "Robert P. Hanssen (FBI photograph)", {}),
"03": (I+"x_portrait_face.jpg", "in", None, {}),
"04": (C+"names.png", "in", None, {}),
"05": (C+"wrongman.png", "still", None, {"visual2": I+"cia_aerial2.jpg", "motion2": "in"}),
"06": (C+"map_dc.png", "in", None, {"visual2": I+"foxstone.jpg", "motion2": "in"}),
"07": (C+"title.png", "still", None, {}),
"08": (I+"chicago43.jpg", "left", "I  ·  Chicago", {"pause_before": 1.2, "fallback": C+"map_usa.png", "visual2": C+"chicago.png", "motion2": "still"}),
"09": (C+"map_usa.png", "in", None, {}),
"10": (C+"chicago.png", "still", None, {"visual2": I+"chicago43.jpg", "motion2": "right"}),
"11": (C+"agent.png", "still", None, {"visual2": I+"fbi_range.jpg", "motion2": "in"}),
"12": (I+"nyc.jpg", "left", "Lower Manhattan (c. 1980 view)", {"fallback": C+"map_usa.png"}),
"13": (C+"gru.png", "still", "II  ·  The first betrayal", {"pause_before": 1.2}),
"14": (C+"polyakov.png", "in", None, {}),
"15": (C+"polyakov_fate.png", "still", None, {"visual2": C+"polyakov.png", "motion2": "out"}),
"16": (C+"stopped.png", "still", None, {"visual2": I+"x_portrait_face.jpg", "motion2": "out"}),
"17": (C+"why.png", "still", None, {}),
"18": (C+"money.png", "still", None, {"visual2": I+"lewis_cash.jpg", "motion2": "in"}),
"19": (I+"fbi_bldg.jpg", "left", "III  ·  Ramon", {"pause_before": 1.2, "visual2": I+"dc_aerial2.jpg", "motion2": "in"}),
"20": (C+"letter.png", "in", None, {}),
"21": (C+"names.png", "out", None, {"visual2": I+"aff_aliases.jpg", "motion2": "in"}),
"22": (C+"fates.png", "still", None, {}),
"23": (C+"ramon.png", "still", None, {"visual2": I+"signal_kit.jpg", "motion2": "in"}),
"24": (C+"datecode.png", "in", None, {}),
"25": (I+"footbridge.jpg", "in", "Drop site ELLIS: the footbridge in Foxstone Park (FBI photograph)", {}),
"26": (C+"money_paid.png", "still", None, {"visual2": I+"lewis_cash.jpg", "motion2": "out"}),
"27": (I+"fbi_hq2.jpg", "in", "IV  ·  Looking for himself", {"pause_before": 1.2}),
"28": (C+"himself.png", "still", None, {}),
"29": (C+"bloch.png", "still", None, {"visual2": I+"aff_damage_crop.jpg", "motion2": "in"}),
"30": (I+"soviet_emb.jpg", "in", "The old Soviet embassy on 16th Street, Washington (1976); the tunnel ran under the new compound", {}),
"31": (C+"ames.png", "still", None, {"visual2": I+"cia_aerial.jpg", "motion2": "in"}),
"32": (C+"notames.png", "still", None, {"visual2": C+"tunnel.png", "motion2": "still"}),
"33": (C+"w1990.png", "still", "V  ·  Four warnings", {"pause_before": 1.2}),
"34": (C+"w1993a.png", "still", None, {"visual2": I+"dc_aerial2.jpg", "motion2": "left"}),
"35": (C+"w1993b.png", "still", None, {}),
"36": (C+"w1997.png", "still", None, {}),
"37": (C+"four.png", "in", None, {}),
"38": (C+"polygraph.png", "still", None, {"visual2": I+"fbi_video.jpg", "motion2": "in"}),
"39": (C+"system.png", "still", None, {"visual2": I+"fbi_bldg.jpg", "motion2": "out"}),
"40": (C+"graysuit.png", "still", "VI  ·  The wrong man", {"pause_before": 1.2}),
"41": (I+"cia_aerial.jpg", "left", "CIA headquarters, Langley, Virginia (c. 1980)", {}),
"42": (C+"searched.png", "still", None, {"visual2": I+"cia_aerial2.jpg", "motion2": "in"}),
"43": (I+"fbi_hq2.jpg", "out", None, {}),
"44": (C+"fileb.png", "in", "VII  ·  The bought file", {"pause_before": 1.2}),
"45": (C+"sevenm.png", "still", None, {}),
"46": (C+"tape.png", "still", None, {}),
"47": (C+"patton.png", "still", None, {}),
"48": (I+"fbi_lab.jpg", "in", "FBI laboratory, 1975 (illustrative)", {}),
"49": (C+"detect.png", "still", None, {"visual2": I+"aff_toc_vi.jpg", "motion2": "in"}),
"50": (I+"fbi_portrait.jpg", "out", "VIII  ·  Foxstone Park", {"pause_before": 1.2}),
"51": (C+"palm.png", "still", None, {}),
"52": (C+"tiger.png", "still", None, {}),
"53": (I+"dulles.jpg", "in", "Dulles International Airport (c. 1980 view)", {"visual2": I+"signal_sign.jpg", "motion2": "in"}),
"54": (I+"footbridge.jpg", "out", "The footbridge, drop site ELLIS (FBI photograph)", {}),
"55": (I+"x_mugshot_face.jpg", "in", "FBI arrest photograph, February 18, 2001", {"visual2": I+"lewis_cash.jpg", "motion2": "in"}),
"56": (C+"indicted.png", "still", "IX  ·  Plea and sentence", {"pause_before": 1.2, "visual2": I+"aff_cover.jpg", "motion2": "in"}),
"57": (C+"shamed.png", "still", None, {}),
"58": (I+"imprisoned.jpg", "in", "Hanssen in custody (FBI photograph)", {}),
"59": (C+"oig.png", "still", "X  ·  The verdict of the file", {"pause_before": 1.2, "visual2": I+"fbi_bldg.jpg", "motion2": "in"}),
"60": (C+"webster.png", "still", None, {"visual2": I+"fbi_hq2.jpg", "motion2": "out"}),
"61": (C+"classified.png", "still", None, {"visual2": I+"aff_damage.jpg", "motion2": "in"}),
"62": (C+"memory.png", "still", None, {"visual2": C+"names.png", "motion2": "out"}),
"63": (I+"fbi_portrait.jpg", "out", None, {}),
"64": (C+"signoff.png", "still", None, {}),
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
