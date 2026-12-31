"""edit.json: every picture of every beat, chosen for the sentence that is spoken."""
import difflib, json, math, os, re
D = os.path.dirname(os.path.abspath(__file__)); BE = json.load(open(D + "/beats.json"))
def f(n):
    if isinstance(n, dict): return n
    if n[:2] == "c:": return f"assets/cards/{n[2:]}.mp4"
    if n[:2] == "v:": return f"assets/footage/{n[2:]}.mp4"
    return f"assets/img/c_{n}.jpg"
big = lambda t, s="": {"anim": {"kind": "big", "text": t, "sub": s}}
WT = "Washington Times, "
CAP = {"n_street": "Long Island City, 1927 · darkened, illustrative", "stair2": "A staircase, 1913 · illustrative · Library of Congress", "stair": "A New York hall, 1923 · illustrative · Library of Congress", "o_sash": "A sash weight · our drawing", "v:diamond": "An express train, 1900 · illustrative · Library of Congress", "p_yard": "Railway yards, New York, 1907 · Library of Congress", "p_house": "The Snyder house, Queens Village · " + WT + "22 March 1927", "o_gloves": "Objects from a Sears catalogue, 1928 · illustrative", "p_ruth_wide": "Ruth Snyder", "p_albert": "Albert Snyder · " + WT + "22 March 1927",
 "p_gray_c": "Judd Gray · " + WT + "24 March 1927", "p_harriet": "Harriet Mulhauser, the neighbour · " + WT + "29 April 1927", "rec_loose": "The trial record, 1927: Mrs Mulhauser", "p_judd_studio": "Henry Judd Gray", "p_hanson": "Dr Harry Hanson examined Ruth Snyder that day and found no marks",
 "rec_dead": "The trial record: Louis Mulhauser", "rec_noneatall": "The trial record: Mrs Mulhauser", "rec_tears": "The trial record: Commissioner McLaughlin", "p_ruth_cell": "Ruth Snyder on her way to her cell, March 1927", "p_haddon_sit": "Haddon Gray · " + WT + "28 April 1927",
 "c:door1": "Our drawing", "rec_disturb": "The trial record: Haddon Gray", "rec_hello": "People's Exhibit 69, the letter from Syracuse", "v:empire1": "The Empire State Express, 1896 · Library of Congress", "v:el1": "New York, elevated railway, 1899 · Library of Congress",
 "v:tunnel1": "New York subway, 1905 · Library of Congress", "rec_note": "People's Exhibit 71, the note in room 743", "p_albert_fish": "Albert Snyder · " + WT + "22 March 1927", "p_mrs_gray": "Mrs Gray · " + WT + "23 March 1927", "l_foyer": "The Waldorf-Astoria, New York, 1902 · Library of Congress",
 "rec_blank": "The trial record: the insurance agent", "rec_ex90": "People's Exhibit 90, in Ruth Snyder's handwriting (as printed)", "o_heater": "A gas heater, Sears catalogue, 1928 · illustrative", "rec_hiccough": "The trial record: Judd Gray", "l_palm": "A New York dining room, 1902 · illustrative · Library of Congress",
 "p_bagman": "The county detective with the exhibits, April 1927", "p_fidgeon": "Mr and Mrs Fidgeon, who gave the party · " + WT + "27 April 1927", "rec_try": "The trial record: Judd Gray", "rec_dear": "The trial record: Judd Gray", "rec_mommie": "The trial record: Judd Gray", "rec_nohand": "The trial record: Ruth Snyder",
 "o_boiler": "A house boiler, Sears catalogue, 1928 · illustrative", "rec_years": "The trial record: Judd Gray", "p_willis": "Nathaniel Willis, who waited for the same bus · " + WT + "29 April 1927", "rec_hell": "The trial record: Nathaniel Willis", "p_mathis": "Paul Mathis, taxi driver · " + WT + "29 April 1927", "rec_tip": "The trial record: Paul Mathis",
 "rec_remember": "The trial record: the conductor", "v:empire2": "The Empire State Express, 1905 · Library of Congress", "p_haddon_det": "Haddon Gray with a detective, May 1927", "p_ruth_crowd": "Ruth Snyder at the courthouse, March 1927", "rec_policeman": "The trial record: Commissioner McLaughlin", "rec_party": "The trial record: Commissioner McLaughlin",
 "p_gray_sig": "Judd Gray is shown his own signature, March 1927", "p_gray_det": "Under arrest · " + WT + "22 March 1927", "l_diner": "A dining car, 1905 · illustrative · Library of Congress", "rec_basket": "The trial record: Lieutenant McDermott", "rec_pullman": "The trial record: Lieutenant McDermott", "rec_athouse": "The trial record: Lieutenant McDermott",
 "p_crowd_cam": "Outside the courthouse, Long Island City, April 1927", "rec_serpent": "The trial record: Gray's lawyer", "rec_sand": "The trial record: Snyder's lawyer", "rec_notone": "The trial record: Lorraine Snyder's evidence", "rec_idid": "The trial record: Haddon Gray", "p_ruth_table": "Ruth Snyder with her lawyers, April 1927", "p_hazelton": "Her lawyers, Dana Wallace and Edgar Hazelton",
 "rec_jg": "The trial record: Ruth Snyder", "rec_finest": "The trial record: Ruth Snyder", "p_newcombe": "District Attorney Richard Newcombe", "rec_slip": "The trial record: Commissioner McLaughlin", "p_jurors_walk": "The jury · " + WT + "30 April 1927", "p_scudder": "Justice Townsend Scudder", "l_singsing": "Sing Sing · Library of Congress", "p_crowd_night": "Outside Sing Sing, 12 January 1928",
 "p_albert_boat": "Albert Snyder on his boat · " + WT + "12 January 1928", "rec_boat": "The trial record: Ruth Snyder", "p_schneider": "Warren Schneider, Albert's brother (right), with a detective", "p_verdict3": "Judd Gray and his lawyers, waiting for the verdict, 9 May 1927", "p_penn": "Pennsylvania Station, New York, 1911 · Library of Congress", "n_stair": "A New York staircase, 1923 · illustrative · Library of Congress", "p_clinton": "Syracuse, 1905 · Library of Congress", "p_exhibit": "The county detective with the exhibits, April 1927"}
have = lambda n: os.path.exists(f"{D}/assets/img/{n}.jpg")
def alt(a, b): return a if have(a) else b
ST = alt("stair", "o_lamp"); ST2 = alt("stair2", "n_roof")
E = {  # id: (shots, options)
"01": (["n_house", "o_gloves", "n_win", "c:plan1"], dict(mood="tension", amb="night")),
"02": (["o_pillow", "o_plier", "o_bottle", "o_sash"], {}),
"03": (["o_chloro", "n_stair", "c:plan2", "n_cars", "n_porch", "n_rail"], dict(fx=[{"at": 3.6, "kind": "step"}, {"at": 4.2, "kind": "step"}, {"at": 9.9, "kind": "step"}, {"at": 10.3, "kind": "step"}, {"at": 10.7, "kind": "step"}])),
"04": (["o_glove", "n_stair2", "n_cars", "c:plan3", "n_porch"], dict(fx=[{"at": 6.0, "kind": "step"}, {"at": 6.6, "kind": "step"}, {"at": 9.0, "kind": "step"}, {"at": 9.6, "kind": "step"}])),
"05": (["n_roof", "o_watch", "o_wristw", "c:plan4", "n_rail"], dict(fx=[{"at": 6.3, "kind": "step"}, {"at": 6.9, "kind": "step"}, {"at": 9.6, "kind": "step"}, {"at": 10.3, "kind": "step"}, {"at": 12.2, "kind": "door"}])),
"06": (["o_gloves", "n_gable", "p_ruth_eyes", "p_ruth_wide"], dict(mood="silence", breathe=2.2, fx=[{"at": 0.3, "kind": "door"}])),
"07": (["p_house", "stair2", "o_mattress", "p_albert", "p_house_cars", "o_hats"], dict(mood="dread", amb="room", pause_before=1.2)),
"08": (["p_gray_c", "p_harriet", "rec_loose"], {}),
"09": (["p_ruth_glare2", big("J. G."), "p_judd_studio", "f0322", "p_ruth_table2", "p_pair", "p_house_roof"], dict(mood="calm")),
"10": (["n_house", "o_phone", "o_wallphone", "p_house_cars", "p_neighbours"], dict(mood="tension", amb="street", pause_before=1.4, **{"break": "low"})),
"11": (["p_house_door", "stair", "n_win", "o_mattress", "p_neighbours", "p_albert_smile", "rec_dead"], dict(breathe=2.4, amb="room")),
"12": (["p_house", "o_boiler", "p_house_roof", "p_hanson", "rec_noneatall"], dict(mood="calm")),
"13": (["p_ruth_seated2", "f0322", "p_ruth_finger", "o_pillow", "p_albert_smile", "rec_tears"], dict(mood="dread")),
"14": (["o_wristw", "o_ring", "o_mattress", "p_ruth_profile"], dict(mood="reveal", breathe=1.8)),
"15": (["p_ruth_cell", "p_ruth_cell2", "c:map5", "p_gray_a"], dict(mood="tension", amb="street")),
"16": (["p_clinton", "p_haddon_sit", "p_haddon_face", "p_gray_b", "o_corset"], dict(mood="calm", amb="crowd", amb_gain=.5, pause_before=1.4, **{"break": "none"})),
"17": (["p_judd_studio", "o_phone", "p_mrs_gray2", "p_haddon_face"], {}),
"18": (["c:door1", "p_haddon_stand", "rec_disturb", "o_phone", "rec_hello"], dict(mood="tension", amb="room", fx=[{"at": 1.6, "kind": "door"}, {"at": 12.6, "kind": "paper"}, {"at": 14.4, "kind": "paper"}])),
"19": (["rec_hello", "o_paper", "v:empire1", "o_chloro"], dict(fx=[{"at": 0.6, "kind": "paper"}])),
"20": (["c:map1", "p_penn", "n_street", "o_hats", "v:tunnel1", "n_street2", "c:map2", "v:tunnel2"], dict(mood="chase", amb="rain")),
"21": (["c:door2", "p_haddon_stand", "p_haddon_face", "o_pillow", "o_paper", "rec_note"], dict(mood="reveal", amb="room", breathe=2.6, fx=[{"at": 1.0, "kind": "door"}, {"at": 12.6, "kind": "paper"}])),
"22": (["p_albert_fish2", "p_haddon_sit"], dict(mood="sorrow")),
"23": (["p_albert_fish", "p_albert_boat2", "p_ruth_pony", "p_ruth_hat", "p_mrs_gray", "l_foyer"], dict(amb="water", amb_gain=.6, pause_before=1.4, **{"break": "low"})),
"24": (["p_house_door", "p_ruth_leaves2", "rec_hello", "p_ruth_profile"], dict(mood="calm", amb="street")),
"25": (["p_albert_fish2", "rec_blank"], dict(mood="dread", amb="none")),
"26": (["p_ruth_read2", "p_ruth_seated2", "rec_ex90"], dict(fx=[{"at": 11.4, "kind": "paper"}])),
"27": (["p_gray_star2", "f0427", "o_heater", "p_house_door", "p_ruth_glare", "o_radio"], dict(mood="tension", pause_before=1.2, **{"break": "none"})),
"28": (["p_albert_boat", "o_bottle", "p_ruth_seated2", "rec_hiccough"], dict(mood="dread")),
"29": (["l_palm", "o_sash", "p_ruth_crowd", "l_waldorf"], dict(mood="calm", amb="crowd", amb_gain=.5, fx=[{"at": 11.0, "kind": "paper"}, {"at": 16.5, "kind": "paper"}])),
"30": (["n_street2", "o_hats", "n_house", "p_gray_a", "n_gable", "o_window"], dict(mood="tension", amb="night", pause_before=1.4, **{"break": "riser"})),
"31": (["n_win", "n_door", "o_boiler2", "o_axe"], {}),
"32": (["o_watch", "n_street", "p_yard", "o_watch2", "o_window", "p_ruth_hat", "o_bottle", "p_ruth_pony2"], dict(mood="chase")),
"33": (["p_judd_eyes", "v:diamond", "p_ruth_read2", "o_axe", "p_albert_fish2"], dict(mood="reveal", breathe=2.0)),
"34": (["p_albert", big("J. G."), "p_judd_studio"], dict(mood="sorrow", amb="none")),
"35": (["p_fidgeon", "p_fidgeon2", "p_ruth_profile"], dict(mood="dread", amb="crowd", amb_gain=.6, pause_before=1.4, **{"break": "low"})),
"36": (["n_house", "n_door", "o_stove", "p_gray_walk", "o_table", "p_gray_big", "o_gloves"], dict(mood="tension", amb="night", fx=[{"at": 3.1, "kind": "door"}])),
"37": (["p_sig2", "o_table", "o_watch2", "n_stair"], {}),
"38": (["c:plan5", "p_ruth_chin2", "rec_dear", "p_albert_smile", "n_stair2", "p_ruth_eyes"], dict(mood="dread", amb="room", fx=[{"at": 13.6, "kind": "step"}, {"at": 14.2, "kind": "step"}])),
"39": (["p_ruth_glare2", "p_gray_c", "rec_try"], {}),
"40": (["c:plan6"], dict(mood="silence", amb="none", breathe=1.8)),
"41": (["n_roof", "p_albert", "p_eyes_judd", "p_gray_big", "p_judd_eyes", "rec_mommie"], dict(breathe=3.0)),
"42": (["p_pair_judd", "p_pair_ruth", "rec_nohand", "p_ruth_hand"], dict(mood="sorrow")),
"43": (["o_boiler", "o_boiler2", "o_sash", "p_house_roof", "p_bag"], dict(mood="tension", amb="fire", amb_gain=.8)),
"44": (["p_ruth_profile", "p_gray_star2", "o_ring", "p_ruth_hand", "o_mattress", "p_gray_specs", "n_gable", "rec_years"], dict(mood="dread", amb="room", breathe=2.0)),
"45": (["p_house_cars", "p_bagman", "p_willis", "o_hats"], dict(mood="chase", amb="street", pause_before=1.4, **{"break": "hit"})),
"46": (["o_bottle", "p_willis", "o_chloro", "p_gray_c", "p_crowd_street", "p_gray_b", "p_eyes_judd", "rec_hell"], {}),
"47": (["v:el1", "p_gray_a", "p_crowd_street", "p_mathis", "o_case", "p_gray_star", "p_mathis", "rec_tip"], {}),
"48": (["v:empire2", "rec_remember", "p_gray_c", alt("century", "l_observation"), "c:map3", "v:rails"], dict(mood="chase", amb="train", breathe=2.6)),
"49": (["c:door3", "p_clinton", "o_pillow", "rec_note"], dict(mood="calm", amb="room", pause_before=1.2, **{"break": "none"})),
"50": (["p_haddon_det", "p_gray_star", "o_corset", "p_gray_specs", "p_haddon_sit", "p_haddon_stand"], {}),
"51": (["p_ruth_crowd", "f0418", "p_ruth_seated", "p_ruth_read"], dict(mood="tension", pause_before=1.4, **{"break": "low"})),
"52": (["p_ruth_glare2", "p_ruth_leaves", "p_ruth_finger", "p_ruth_hat", "p_ruth_leaves2"], {}),
"53": (["rec_policeman", "p_ruth_leaves2", "p_ruth_table2", "o_watch", "p_ruth_seated", "p_ruth_cell", "p_ruth_chin"], dict(mood="chase", fx=[{"at": 9.6, "kind": "door"}, {"at": 13.8, "kind": "door"}])),
"54": (["p_ruth_hide" if have("p_ruth_hide") else "p_hide2", "p_ruth_hand", "p_ruth_chin", "p_ruth_wide", "rec_party"], dict(mood="silence", breathe=2.8, fx=[{"at": 7.9, "kind": "paper"}])),
"55": (["c:door2", "p_gray_det", "p_gray_sig", "p_haddon_face", "v:tunnel2"], dict(mood="reveal", amb="none", pause_before=1.4, fx=[{"at": 5.4, "kind": "door"}], **{"break": "none"})),
"56": (["v:empire1", "l_diner", "f0322", "p_gray_big", "p_gray_star"], dict(mood="tension", amb="train", amb_gain=.8)),
"57": (["p_sig2", "p_gray_walk", "p_judd_eyes", "o_watch2", "rec_basket", "p_verdict_gray", "o_paper"], {}),
"58": (["c:map4", "l_diner", "p_gray_sig", "v:rails", "p_eyes_judd", "v:tunnel1", "rec_pullman"], dict(mood="chase")),
"59": (["p_gray_specs", "p_judd_eyes"], dict(mood="silence", amb="train", amb_gain=.4, breathe=1.5)),
"60": (["p_judd_studio", "rec_athouse"], dict(breathe=3.0)),
"61": (["f0418", "p_crowd_cam", "rec_serpent", "rec_sand", "p_scudder", "rec_notone"], dict(mood="reveal", amb="crowd", pause_before=1.4, fx=[{"at": 2.2, "kind": "shutter"}, {"at": 9.3, "kind": "shutter"}], **{"break": "hit"})),
"62": (["p_haddon_det", "p_gray_big", "rec_idid"], dict(mood="sorrow", amb="none")),
"63": (["f0502", "p_ruth_table", "p_hazelton", "rec_jg", "rec_finest", "p_ruth_chin"], dict(mood="tension", amb="room")),
"64": (["f0505", "p_albert", "p_gray_specs", "o_ring"], {}),
"65": (["p_newcombe", "p_newcombe2", "f0426", "rec_slip", "p_gray_det"], dict(mood="reveal", fx=[{"at": 2.0, "kind": "paper"}])),
"66": (["rec_jg", "rec_slip", "p_jurors_a", "rec_loose", "rec_pullman"], dict(mood="calm")),
"67": (["p_jurors_walk", "p_verdict3", "f0513", "l_singsing", "p_crowd_night", "p_gates"], dict(mood="dread", amb="night", fx=[{"at": 11.5, "kind": "shutter"}])),
"68": (["p_albert_boat", "rec_boat", "p_albert_fish", "p_albert_smile"], dict(mood="sorrow", amb="water", breathe=3.5, pause_before=1.0, **{"break": "none"})),
"69": (["p_eyes_judd", "p_eyes_ruth", "p_pair", "p_ruth_wide"], dict(mood="tension", amb="none")),
}
exec(open(D + "/cues.py").read()); n_ = lambda s: re.sub(r"[^a-z0-9]", "", s.lower()); Q = D + "/assets/audio/qwen/"
JB = {j["id"]: j for j in json.load(open(Q + "jobs.json"))} if os.path.exists(Q + "jobs.json") else {}; WD = json.load(open(Q + "words.json")) if os.path.exists(Q + "words.json") else {}
PT = json.load(open(D + "/audio.json"))["parts"] if os.path.exists(D + "/audio.json") else []; SP = [z - a for p in PT for a, z in zip(p["starts"], p["starts"][1:] + [p["end"]])]
TL = {b["id"]: {"vis": SP[i] + (.45 if i < len(BE) - 1 else 4) + E[b["id"]][1].get("breathe", 0) + (E[BE[i + 1]["id"]][1].get("pause_before", 0) if i < len(BE) - 1 else 0)} for i, b in enumerate(BE)} if len(SP) == len(BE) else {}
def when(b):
    """second at which every word of the script starts (faster-whisper; between known words: by letters)"""
    T = [m.start() for m in re.finditer(r"\S+", b["text"])]; A = [n_(x) for x in b["text"].split()]; w = WD.get(JB.get(b["id"], {}).get("file"), []); K = {}
    end = w[-1][2] if w else len(b["text"]) / 17.5
    for o, i1, i2, j1, j2 in difflib.SequenceMatcher(None, A, [n_(x[0]) for x in w], autojunk=False).get_opcodes():
        if o == "equal" or i2 - i1 == j2 - j1: K.update({T[i1 + k]: w[j1 + k][1] for k in range(i2 - i1)})
    K.setdefault(0, 0.0); K[len(b["text"])] = end; ks = sorted(K)
    def f(c):
        a = max(k for k in ks if k <= c); z = min(k for k in ks if k >= c); return K[a] if a == z else K[a] + (K[z] - K[a]) * (c - a) / (z - a)
    return f
BIG = {"BIG": big("J. G."), "BIG2": big("NOT A PIN")}; seen, out = set(), []
for b in BE:
    _, o = E[b["id"]]; at = when(b); S, T, pos = [], [], 0
    for c in CUES[b["id"]].split("|"):
        s, _, p = c.strip().partition("@"); q = b["text"].index(p, pos) if p else 0; pos = q; t = round(max(0, at(q) - .12), 2) if p else 0.0; s = BIG.get(s, s)
        if T and t - T[-1] < .85: t = round(T[-1] + .85, 2)
        S.append(s); T.append(t)
    fast = b.get("scene") == "action" or b["id"] in ("07", "08", "09"); lim = 3.0 if fast else 7.5; dur = TL.get(b["id"], {}).get("vis", at(len(b["text"])) + .45); e = {"id": b["id"]}; S2, T2 = [], []
    for k, (s, t) in enumerate(zip(S, T)):                       # a long hold becomes a second framing of the same picture
        z = T[k + 1] if k + 1 < len(T) else dur; m = 1 if isinstance(s, dict) or s[:2] in ("c:", "v:") else max(1, math.ceil((z - t) / (7.5 if s[:4] == "rec_" else lim) - .12))
        if k + 1 == len(T) and o.get("breathe") and m > 1: m = max(1, m - 1)
        for q in range(m): S2.append(s); T2.append(round(t + (z - t) * q / m, 2))
    caps = {}
    for s in S:
        if isinstance(s, str) and s in CAP and s not in seen: caps[f(s)] = CAP[s]; seen.add(s)
    e.update(visual=f([s for s in S if isinstance(s, str)][0]), shots=[f(s) for s in S2], at=T2, captions=caps, **o)
    if fast: e["pace"] = "fast"
    out.append(e)
J = {"tone": "silver", "paper": "printed", "music_db": -17, "outro_img": "", "cta": [{"beat": "09"}], "beats": out,
     "chapters": {"01": "The man in the dark", "10": "The wife who was tied up", "16": "The alibi in room 743", "23": "Ruth Snyder, Judd Gray and Albert", "30": "The first attempt", "35": "The night of the murder", "45": "The policeman at the bus stop", "51": "Has he confessed?", "55": "The train to Poughkeepsie", "61": "The trial and the pin", "68": "The boat called Jessie G."}}
if __name__ == "__main__":
    json.dump(J, open(D + "/edit.json", "w"), indent=1, ensure_ascii=False); miss = [s for e in out for s in e["shots"] if isinstance(s, str) and not os.path.exists(D + "/" + s)]
    from PIL import ImageFont; F = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf", 44)
    print(sum(len(e["shots"]) for e in out), "shots;", "missing", sorted(set(miss)), "; long captions", [c for c in CAP.values() if F.getlength(c) > 1600])
