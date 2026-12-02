"""Writes edit.json for the Ames video (run from anywhere)."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
I, C = "assets/img/", "assets/cards/"
P = {"pause_before": 1.2}
E = {
"01": (C+"ledger.png", "in", None, {}),
"02": (C+"cost.png", "still", None, {"visual2": I+"x_mug_face.jpg", "motion2": "in"}),
"03": (I+"mugshot.jpg", "in", "Aldrich Ames, FBI photograph, 1994", {}),
"04": (C+"cash.png", "still", None, {"visual2": I+"cia_loc.jpg", "motion2": "left"}),
"05": (I+"cia_loc.jpg", "right", "CIA headquarters, Langley, Virginia (Carol M. Highsmith, Library of Congress)", {}),
"06": (C+"title.png", "still", None, {}),
"07": (I+"yearbook.jpg", "in", "II  ·  A CIA family", dict(P, fallback=C+"family.png", visual2=I+"donovan.jpg", motion2="in")),
"08": (C+"family.png", "still", None, {"visual2": I+"donovan.jpg", "motion2": "in"}),
"09": (I+"cia_ohb.jpg", "in", "CIA Original Headquarters Building, Langley", {"fallback": I+"cia_loc.jpg", "visual2": I+"donovan.jpg", "motion2": "out"}),
"10": (C+"bicycle.png", "still", None, {"visual2": I+"polygraph.jpg", "motion2": "in"}),
"11": (C+"trainee.png", "still", None, {"visual2": C+"map_dc.png", "motion2": "in"}),
"12": (C+"map_career.png", "in", None, {"visual2": I+"x_mug_face.jpg", "motion2": "in"}),
"13": (I+"un_hq.jpg", "left", "III  ·  The field years — United Nations Headquarters, New York, 1958 (Library of Congress)", dict(P, visual2=C+"newyork.png", motion2="still")),
"14": (C+"briefcase.png", "still", None, {"visual2": I+"un_hq.jpg", "motion2": "right"}),
"15": (I+"mexico.jpg", "left", "Mexico City, general view, about 1913 (Library of Congress)", {"visual2": C+"map_career.png", "motion2": "in"}),
"16": (C+"sept83.png", "still", None, {"visual2": I+"cia_loc.jpg", "motion2": "in"}),
"17": (C+"divorce.png", "still", "IV  ·  Fifty thousand dollars", dict(P, visual2=I+"x_mug_face.jpg", motion2="out")),
"18": (C+"ownaccount.png", "still", None, {"visual2": I+"x_mug_face.jpg", "motion2": "in"}),
"19": (I+"emb_1920.jpg", "in", "The embassy building at 1119 16th Street, Washington, about 1920 (National Photo Co., Library of Congress)", {"visual2": I+"embassy.jpg", "motion2": "left"}),
"20": (C+"fifty.png", "still", None, {}),
"21": (C+"ten.png", "still", None, {"visual2": I+"kremlin.jpg", "motion2": "left"}),
"22": (I+"emb_antennas.jpg", "in", "Antennas atop the Soviet embassy, Washington, 1975 (Library of Congress)", {"visual2": I+"x_antennas.jpg", "motion2": "in"}),
"23": (I+"kremlin.jpg", "right", "V  ·  The roll-up — the Kremlin, Moscow (photochrom, Library of Congress)", dict(P)),
"24": (C+"whyfast.png", "still", None, {"visual2": I+"emb_candelabra.jpg", "motion2": "in"}),
"25": (C+"named.png", "still", None, {"visual2": I+"emb_1920.jpg", "motion2": "out"}),
"26": (C+"polyakov.png", "still", None, {"visual2": I+"kremlin.jpg", "motion2": "in"}),
"27": (C+"howard.png", "still", "VI  ·  Looking outward", dict(P, visual2=I+"kremlin.jpg", motion2="in")),
"28": (C+"three.png", "still", None, {"visual2": I+"x_antennas.jpg", "motion2": "right"}),
"29": (C+"outward.png", "still", None, {"visual2": I+"donovan.jpg", "motion2": "in"}),
"30": (C+"warrenton.png", "still", None, {"visual2": C+"map_dc.png", "motion2": "in"}),
"31": (I+"rome.jpg", "left", "Rome, about 1903 (Library of Congress)", {"visual2": C+"map_career.png", "motion2": "in"}),
"32": (I+"molehunt.jpg", "in", "VII  ·  The mole hunters", dict(P, fallback=I+"cia_loc.jpg", visual2=I+"donovan.jpg", motion2="left")),
"33": (I+"vertefeuille.jpg", "in", "Jeanne Vertefeuille (CIA)", {"fallback": I+"donovan.jpg"}),
"34": (C+"poly8691.png", "still", "VIII  ·  The polygraph", dict(P, visual2=I+"polygraph.jpg", motion2="in")),
"35": (C+"magic.png", "still", None, {"visual2": I+"polygraph.jpg", "motion2": "out"}),
"36": (C+"stress.png", "still", None, {"visual2": I+"polygraph.jpg", "motion2": "out"}),
"37": (C+"nov89.png", "still", "IX  ·  The money", dict(P, visual2=I+"cia_ohb.jpg", motion2="in")),
"38": (C+"drapes.png", "still", None, {"visual2": I+"cia_ohb.jpg", "motion2": "right"}),
"39": (C+"lifestyle.png", "still", None, {"visual2": C+"cash.png", "motion2": "still"}),
"40": (C+"nobody.png", "still", None, {"visual2": I+"cia_loc.jpg", "motion2": "left"}),
"41": (C+"record.png", "still", None, {}),
"42": (C+"ledger.png", "in", "X  ·  Lunch, then deposit", dict(P, visual2=I+"x_mug_face.jpg", motion2="in")),
"43": (C+"goddamn.png", "still", None, {"visual2": I+"x_mug_face.jpg", "motion2": "in"}),
"44": (I+"mailbox_drop.jpg", "in", "XI  ·  The chalk mark — FBI photograph, 37th and R Streets NW, October 13, 1993", dict(P, visual2=I+"x_mailbox_top.jpg", motion2="in")),
"45": (I+"mailbox.jpg", "left", "The replacement mailbox at 37th and R Streets (the original is in the International Spy Museum)", {}),
"46": (C+"moscow.png", "still", None, {"visual2": I+"kremlin.jpg", "motion2": "right"}),
"47": (C+"feb21.png", "still", "XII  ·  Presidents' Day", dict(P, visual2=C+"map_dc.png", motion2="in")),
"48": (C+"wrongman.png", "still", None, {"visual2": I+"mugshot.jpg", "motion2": "in"}),
"49": (I+"justice.jpg", "in", "Figure of Justice from the old U.S. Courthouse, Alexandria, Virginia (now in New York; Carol M. Highsmith, Library of Congress)", {"visual2": C+"map_dc.png", "motion2": "in"}),
"50": (C+"virtually.png", "still", None, {"visual2": I+"mugshot.jpg", "motion2": "out"}),
"51": (C+"howmany.png", "still", "XIII  ·  What it cost", dict(P, visual2=I+"emb_candelabra.jpg", motion2="in")),
"52": (C+"gordievsky.png", "still", None, {"visual2": C+"map_career.png", "motion2": "in"}),
"53": (C+"dissent.png", "still", None, {"visual2": I+"emb_antennas.jpg", "motion2": "in"}),
"54": (C+"feed.png", "still", None, {"visual2": I+"cia_loc.jpg", "motion2": "in"}),
"55": (C+"woolsey.png", "still", None, {"visual2": I+"cia_ohb.jpg", "motion2": "left"}),
"56": (C+"verdict.png", "still", "XIV  ·  The verdict of the file", dict(P, visual2=I+"cia_loc.jpg", motion2="right")),
"57": (C+"twocols.png", "in", None, {}),
"58": (I+"mugshot.jpg", "out", None, {"visual2": I+"x_mug_face.jpg", "motion2": "out"}),
"59": (C+"memory.png", "still", None, {"visual2": I+"kremlin.jpg", "motion2": "in"}),
"60": (C+"signoff.png", "still", None, {}),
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
