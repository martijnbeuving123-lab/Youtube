"""Writes edit.json for the Mata Hari video (run from anywhere)."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
I, C = "assets/img/", "assets/cards/"
P = {"pause_before": 1.2}
E = {
"01": (C+"h21.png", "in", None, {"visual2": C+"map_europe.png", "motion2": "in"}),
"02": (I+"eiffel_wireless.jpg", "in", "Guard at the Eiffel Tower wireless station, Paris, 1914 (Bain Collection, Library of Congress)", {"visual2": I+"x_eiffel_station.jpg", "motion2": "in"}),
"03": (I+"mh_lady_macleod.jpg", "in", "Mata Hari, press photograph, about 1915 (Bain Collection, Library of Congress)", {"visual2": I+"mh_1910.jpg", "motion2": "left"}),
"04": (C+"legend.png", "still", None, {"visual2": I+"x_mug_front.jpg", "motion2": "in"}),
"05": (I+"mh_arrest.jpg", "out", "Said to be taken on the day of her arrest, February 13, 1917", {"visual2": C+"h21.png", "motion2": "in"}),
"06": (C+"title.png", "still", None, {}),
"07": (C+"map_europe.png", "in", "II  ·  Margaretha Zelle", dict(P, visual2=I+"x_scrapbook_page.jpg", motion2="in")),
"08": (C+"bankrupt.png", "still", None, {"visual2": I+"hague_street.jpg", "motion2": "left"}),
"09": (I+"mh_family.jpg", "in", "Rudolf MacLeod with their son, Norman-John", {"visual2": C+"norman.png", "motion2": "still"}),
"10": (C+"norman.png", "still", None, {"visual2": I+"mh_family.jpg", "motion2": "out"}),
"11": (C+"divorce.png", "still", None, {"visual2": I+"hague_street.jpg", "motion2": "right"}),
"12": (I+"champs.jpg", "left", "III  ·  The invented princess — the Champs-Élysées, Paris (Photochrom, Library of Congress)", dict(P, visual2=I+"x_champs.jpg", motion2="in")),
"13": (I+"mh_guimet.jpg", "in", "Mata Hari dancing at the Musée Guimet, Paris, 1905", {"visual2": I+"mh_15.jpg", "motion2": "in"}),
"14": (I+"mh_1910.jpg", "in", "Mata Hari in a jeweled headdress, about 1910", {"visual2": I+"mh_15.jpg", "motion2": "out"}),
"15": (I+"mh_15.jpg", "left", "Mata Hari in costume, about 1910", {"visual2": I+"mh_guimet.jpg", "motion2": "out"}),
"16": (C+"lastshow.png", "still", None, {"visual2": I+"mh_merkelbach.jpg", "motion2": "in"}),
"17": (I+"crown_prince.jpg", "in", "Crown Prince Wilhelm of Germany (Bain Collection, Library of Congress)", {"visual2": I+"mh_1910.jpg", "motion2": "right"}),
"18": (I+"hague_street.jpg", "left", "IV  ·  German money — a street car in The Hague, about 1915 (Bain Collection, Library of Congress)", dict(P, visual2=I+"mh_merkelbach.jpg", motion2="in")),
"19": (C+"kroemer.png", "still", None, {"visual2": I+"mh_merkelbach.jpg", "motion2": "in"}),
"20": (C+"compensation.png", "still", None, {"visual2": I+"mh_merkelbach.jpg", "motion2": "out"}),
"21": (I+"x_hague_market.jpg", "left", "The market place, The Hague (stereograph, Library of Congress)", {"visual2": C+"interp.png", "motion2": "still"}),
"22": (I+"gare_du_nord.jpg", "in", "V  ·  Captain Ladoux — Gare du Nord, Paris, 1917 (Library of Congress)", dict(P, visual2=I+"poincare.jpg", motion2="left")),
"23": (I+"x_troops.jpg", "in", "French soldiers back from the trenches, 1917 (Keystone stereograph, Library of Congress)", {"visual2": C+"map_europe.png", "motion2": "in"}),
"24": (C+"ladoux.png", "still", None, {"visual2": I+"x_eiffel_station.jpg", "motion2": "in"}),
"25": (C+"million.png", "still", None, {"visual2": I+"crown_prince.jpg", "motion2": "in"}),
"26": (C+"money.png", "still", None, {"visual2": I+"mh_merkelbach.jpg", "motion2": "in"}),
"27": (C+"interp.png", "still", None, {"visual2": I+"x_arrest_face.jpg", "motion2": "in"}),
"28": (C+"falmouth.png", "still", "VI  ·  Falmouth and Madrid", dict(P, visual2=C+"map_europe.png", motion2="in")),
"29": (C+"thomson.png", "still", None, {"visual2": I+"mh_lady_macleod.jpg", "motion2": "out"}),
"30": (C+"kv21.png", "still", None, {"visual2": I+"mh_merkelbach.jpg", "motion2": "left"}),
"31": (I+"madrid_palace.jpg", "left", "The Royal Palace, Madrid (Bain Collection, Library of Congress)", {"visual2": C+"kalle.png", "motion2": "still"}),
"32": (C+"kalle.png", "still", None, {"visual2": I+"madrid_palace.jpg", "motion2": "right"}),
"33": (I+"x_eiffel_station.jpg", "in", "VII  ·  The intercepts — the Eiffel Tower wireless station, 1914 (detail)", dict(P, visual2=C+"h21.png", motion2="in")),
"34": (C+"match.png", "in", None, {"visual2": I+"mh_lady_macleod.jpg", "motion2": "in"}),
"35": (C+"broken.png", "still", None, {"visual2": I+"eiffel_wireless.jpg", "motion2": "left"}),
"36": (C+"tworeadings.png", "still", None, {"visual2": C+"map_europe.png", "motion2": "in"}),
"37": (C+"translations.png", "still", None, {"visual2": C+"h21.png", "motion2": "out"}),
"38": (I+"x_champs.jpg", "in", "VIII  ·  The arrest — the Champs-Élysées (Photochrom, detail)", dict(P, visual2=C+"legend.png", motion2="still")),
"39": (I+"mh_arrest.jpg", "in", "Said to be taken on the day of her arrest, February 13, 1917", {"visual2": I+"x_arrest_face.jpg", "motion2": "in"}),
"40": (I+"mh_execday.jpg", "in", "Police identification photograph, 1917", {"visual2": I+"x_mug_profile.jpg", "motion2": "in"}),
"41": (C+"bouchardon.png", "still", None, {"visual2": I+"x_mug_front.jpg", "motion2": "in"}),
"42": (C+"didnotspy.png", "still", None, {"visual2": I+"x_mug_profile.jpg", "motion2": "out"}),
"43": (I+"poincare.jpg", "in", "IX  ·  France in 1917 — President Poincaré at the front (Bain Collection, Library of Congress)", dict(P)),
"44": (I+"nivelle.jpg", "left", "General Robert Nivelle among officers (Bain Collection, Library of Congress)", {"visual2": I+"x_troops.jpg", "motion2": "in"}),
"45": (C+"scapegoat.png", "still", None, {"visual2": I+"x_mug_front.jpg", "motion2": "in"}),
"46": (C+"otherside.png", "still", None, {"visual2": I+"x_eiffel_station.jpg", "motion2": "out"}),
"47": (I+"degradation.jpg", "in", "X  ·  The trial — French military justice: a degradation ceremony, 1914 (Bain Collection, Library of Congress)", dict(P, visual2=C+"counsel.png", motion2="still")),
"48": (C+"counsel.png", "still", None, {"visual2": I+"degradation.jpg", "motion2": "right"}),
"49": (C+"borntobe.png", "still", None, {"visual2": I+"x_mug_profile.jpg", "motion2": "in"}),
"50": (C+"guilty.png", "still", None, {"visual2": I+"poincare.jpg", "motion2": "in"}),
"51": (I+"vincennes_1850.jpg", "left", "XI  ·  Vincennes — the Château de Vincennes (print, about 1850, Library of Congress)", dict(P, visual2=I+"x_vincennes_keep.jpg", motion2="in")),
"52": (I+"vincennes_castle.jpg", "right", "The castle at Vincennes, etching by Israël Silvestre, 17th century (Wellcome Collection)", {"visual2": I+"x_mug_front.jpg", "motion2": "out"}),
"53": (C+"unclaimed.png", "still", None, {"visual2": I+"x_vincennes_keep.jpg", "motion2": "out"}),
"54": (C+"ladoux2.png", "still", None, {"visual2": I+"degradation.jpg", "motion2": "left"}),
"55": (I+"mh_execution.jpg", "left", "XII  ·  Myth against file — FILM SCENE from a 1920 film about Mata Hari, not a photograph of her execution", dict(P, visual2=I+"mh_15.jpg", motion2="out")),
"56": (C+"mythfile.png", "in", None, {"visual2": C+"legend.png", "motion2": "still"}),
"57": (C+"wheelwright.png", "still", None, {"visual2": I+"madrid_palace.jpg", "motion2": "left"}),
"58": (C+"released.png", "still", None, {"visual2": I+"mh_scrapbook.jpg", "motion2": "in"}),
"59": (I+"mh_scrapbook.jpg", "in", "Mata Hari's scrapbook, Fries Museum, Leeuwarden", {"visual2": I+"x_scrapbook_page.jpg", "motion2": "in"}),
"60": (C+"verdict.png", "still", None, {"visual2": I+"mh_execday.jpg", "motion2": "out"}),
"61": (I+"mh_portrait.jpg", "in", "Statue of Mata Hari, Leeuwarden (photo CC BY 2.0, Wikimedia Commons)", {"visual2": I+"mh_guimet.jpg", "motion2": "out"}),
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
