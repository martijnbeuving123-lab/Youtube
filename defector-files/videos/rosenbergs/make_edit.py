"""Writes edit.json for the Rosenberg video (run from anywhere)."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
I, C = "assets/img/", "assets/cards/"
P = {"pause_before": 1.2}
NARA = "(U.S. National Archives)"
E = {
"01": (C+"never.png", "still", None, {"visual2": I+"x_ethel_face.jpg", "motion2": "in"}),
"02": (C+"march51.png", "still", None, {"visual2": I+"foley.jpg", "motion2": "left"}),
"03": (I+"ethel_arrest.jpg", "in", "Ethel Rosenberg, arrest photograph, August 1950 "+NARA, {"visual2": I+"x_ethel_face.jpg", "motion2": "in"}),
"04": (C+"cables.png", "still", None, {"visual2": I+"x_julius_face.jpg", "motion2": "in"}),
"05": (I+"wirescreen.jpg", "in", "Julius and Ethel Rosenberg leave the U.S. Court House after the verdict, 1951 (World-Telegram, Library of Congress)", {"visual2": I+"julius_arrest.jpg", "motion2": "in"}),
"06": (C+"title.png", "still", None, {}),
"07": (I+"orchard.jpg", "left", "II  ·  The Lower East Side — Orchard and Rivington Streets, 1915 (Library of Congress)", dict(P, visual2=I+"x_petition.jpg", motion2="in")),
"08": (C+"julius.png", "still", None, {"visual2": I+"ccny.jpg", "motion2": "in"}),
"09": (I+"dr_greenglass.jpg", "in", "David and Ruth Greenglass", {"visual2": I+"ruth.jpg", "motion2": "in"}),
"10": (C+"hero.png", "still", None, {"visual2": I+"dr_greenglass.jpg", "motion2": "out"}),
"11": (C+"monmouth.png", "still", "III  ·  Antenna", dict(P, visual2=I+"x_julius_face.jpg", motion2="in")),
"12": (C+"laborday.png", "still", None, {"visual2": C+"antenna.png", "motion2": "still"}),
"13": (C+"radar.png", "still", None, {"visual2": I+"julius_arrest.jpg", "motion2": "in"}),
"14": (C+"map_project.png", "in", None, {"visual2": I+"albuquerque.jpg", "motion2": "left"}),
"15": (I+"fuller_lodge.jpg", "in", "IV  ·  The brother — Fuller Lodge, Los Alamos (Historic American Buildings Survey, Library of Congress)", dict(P, visual2=I+"lensmold.jpg", motion2="in")),
"16": (C+"feklisov.png", "still", None, {"visual2": I+"dr_greenglass.jpg", "motion2": "in"}),
"17": (C+"v_ruth.png", "still", None, {"visual2": I+"ruth.jpg", "motion2": "in"}),
"18": (C+"community.png", "still", None, {"visual2": I+"albuquerque.jpg", "motion2": "right"}),
"19": (C+"kalibr.png", "still", None, {"visual2": I+"x_lensmold.jpg", "motion2": "in"}),
"20": (I+"lensmold.jpg", "in", "Lens-mold sketch by David Greenglass, dated January 1945, a trial exhibit "+NARA, {"visual2": I+"x_lensmold.jpg", "motion2": "out"}),
"21": (C+"v_ethel.png", "still", "V  ·  Knows about her husband's work", dict(P, visual2=I+"x_ethel_face.jpg", motion2="in")),
"22": (C+"v_knows.png", "still", None, {}),
"23": (C+"reading.png", "still", None, {"visual2": I+"ethel_arrest.jpg", "motion2": "in"}),
"24": (I+"arlington_hall.jpg", "in", "Arlington Hall Station, Virginia, home of the Army codebreakers who broke the Venona messages: main building plan (HABS, Library of Congress)", {"visual2": C+"venona.png", "motion2": "still"}),
"25": (I+"orchard.jpg", "right", "VI  ·  The arrests", dict(P, visual2=I+"x_julius_face.jpg", motion2="in")),
"26": (C+"feb50.png", "still", None, {"visual2": I+"hoover.jpg", "motion2": "in"}),
"27": (I+"wrapper.jpg", "in", "Government Exhibit 10: the brown paper wrapper "+NARA, {"visual2": I+"dr_greenglass.jpg", "motion2": "in"}),
"28": (C+"arrests.png", "still", None, {"visual2": I+"julius_arrest.jpg", "motion2": "in"}),
"29": (C+"never.png", "still", "VII  ·  The grand jury", dict(P, visual2=I+"foley.jpg", motion2="right")),
"30": (C+"ruth_gj.png", "still", None, {"visual2": I+"ruth.jpg", "motion2": "in"}),
"31": (I+"x_ethel_face.jpg", "in", "Ethel Rosenberg, August 1950 "+NARA, {"visual2": I+"ethel_arrest.jpg", "motion2": "out"}),
"32": (C+"lever.png", "still", None, {"visual2": I+"hoover.jpg", "motion2": "in"}),
"33": (C+"lane.png", "still", None, {"visual2": I+"x_ethel_face.jpg", "motion2": "out"}),
"34": (C+"leverana.png", "still", None, {"visual2": I+"ethel_arrest.jpg", "motion2": "right"}),
"35": (C+"second.png", "still", "VIII  ·  Ten days before the trial", dict(P, visual2=I+"dr_greenglass.jpg", motion2="in")),
"36": (C+"ruth_feb.png", "still", None, {"visual2": C+"indicted.png", "motion2": "still"}),
"37": (C+"twoversions.png", "in", None, {"visual2": I+"ruth.jpg", "motion2": "in"}),
"38": (I+"foley.jpg", "in", "IX  ·  Foley Square — the U.S. Court House and the New York County Courthouse, 1954 (Library of Congress)", dict(P, visual2=C+"map_ny.png", motion2="in")),
"39": (I+"implode.jpg", "in", "Government Exhibit 7: a sketch by David Greenglass, dated June 1945 "+NARA, {"fallback": I+"x_lensmold.jpg", "visual2": I+"x_lensmold.jpg", "motion2": "left"}),
"40": (I+"console.jpg", "in", "Government Exhibit 28: pictures of a console table "+NARA, {"visual2": I+"yakovlev.jpg", "motion2": "in"}),
"41": (I+"studio.jpg", "left", "Government Exhibit 32: the photographer's studio "+NARA, {"visual2": I+"x_passport.jpg", "motion2": "in"}),
"42": (C+"fifth.png", "still", None, {"visual2": I+"x_ethel_face.jpg", "motion2": "in"}),
"43": (C+"saypol.png", "still", None, {"visual2": I+"foley.jpg", "motion2": "left"}),
"44": (I+"wirescreen.jpg", "in", "After the verdict, March 1951 (World-Telegram, Library of Congress)", {"visual2": C+"kaufman.png", "motion2": "still"}),
"45": (C+"coerced.png", "still", "X  ·  The bluff", dict(P, visual2=I+"x_julius_face.jpg", motion2="in")),
"46": (C+"bluff.png", "still", None, {"visual2": I+"x_ethel_face.jpg", "motion2": "in"}),
"47": (C+"shadow.png", "still", None, {"visual2": I+"dr_greenglass.jpg", "motion2": "out"}),
"48": (I+"eisenhower.jpg", "in", "Statement by the President on the Rosenberg case, February 11, 1953 (Eisenhower Library, National Archives)", {"visual2": C+"ike.png", "motion2": "still"}),
"49": (C+"twopictures.png", "in", None, {"visual2": I+"x_ethel_face.jpg", "motion2": "in"}),
"50": (I+"singsing.jpg", "left", "Sing Sing Prison, Ossining, New York, about 1915 (Library of Congress)", {"visual2": I+"singsing_offices.jpg", "motion2": "right"}),
"51": (C+"hk1.png", "still", "XI  ·  What the cables proved", dict(P, visual2=I+"arlington_hall.jpg", motion2="in")),
"52": (C+"hk2.png", "still", None, {"visual2": I+"ethel_arrest.jpg", "motion2": "in"}),
"53": (C+"middle.png", "still", None, {"visual2": I+"julius_arrest.jpg", "motion2": "in"}),
"54": (C+"gardner.png", "still", None, {"visual2": I+"x_ethel_face.jpg", "motion2": "out"}),
"55": (I+"greenglass_mug.jpg", "in", "XII  ·  The brother's last word — David Greenglass, 1950 "+NARA, dict(P, fallback=I+"dr_greenglass.jpg", visual2=C+"dontremember.png", motion2="still")),
"56": (C+"wife.png", "still", None, {"visual2": C+"deaths.png", "motion2": "still"}),
"57": (C+"verdict_j.png", "still", "XIII  ·  The verdict of the file", dict(P, visual2=I+"julius_arrest.jpg", motion2="in")),
"58": (C+"verdict_e.png", "still", None, {"visual2": I+"ethel_arrest.jpg", "motion2": "in"}),
"59": (C+"never.png", "in", None, {"visual2": I+"x_ethel_face.jpg", "motion2": "out"}),
"60": (C+"memory.png", "still", None, {"visual2": I+"wirescreen.jpg", "motion2": "out"}),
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
