"""Adolf Beck edit plan (v2 live style). Run: python3 videos/beck/make_edit.py"""
import json, os, importlib.util
I = lambda n: f"assets/img/{n}.jpg"
F = lambda n: f"assets/footage/{n}.mp4"
K = lambda n: f"assets/comp/{n}.mp4"
OB = "our typed transcription · Old Bailey Proceedings, 1896"
O4 = "our typed transcription · Old Bailey Proceedings, 1904"
NB = "our typed transcription · Trial of Adolf Beck, NBT, 1924"
CO = "our card · from the trial volume, 1924"
AN = "our analysis · interpretation"
def D(head, lines, hi="", circle="", foot=CO): return {"anim": {"kind": "doc", "head": head, "lines": lines, "hi": hi, "circle": circle, "foot": foot}}
def B(text, sub=""): return {"anim": {"kind": "big", "text": text, "sub": sub}}
def T(text, sub): return {"anim": {"kind": "title", "text": text, "sub": sub}}
LL = " · Living London, 1902"; TV = " · trial volume"
P = [("beck04", "Adolf Beck · police photograph, July 1904"), ("beck", "Adolf Beck, signed portrait"+TV), ("wyatt", "\"John Smith\" · police photograph, 1904"), ("smith81", "\"John Smith\", convict D 523 · 1881"), ("smith77", "\"John Smith\" · police photograph, 1877"), ("ear_beck", "the ear of Adolf Beck · police photograph"), ("ear_wyatt", "the ear of John Smith · police photograph"),
 ("river", "the Thames at night"+LL), ("hansom_night", "a night cab"+LL), ("late_early", "late and early, drawing"+LL), ("gent_hat", "a gentleman, drawing"+LL), ("bankhall", "in the Bank of England"+LL), ("bank", "by the Mansion House"+LL), ("bond", "Bond Street, four o'clock"+LL),
 ("smoking_club", "a club smoking room"+LL), ("club", "the hall of a London club"+LL), ("station_pass", "Paddington Station, drawing"+LL), ("van", "the prison van, Old Bailey"+LL), ("bailey_van", "the prison van, Old Bailey"+LL), ("bailey_trial", "a trial at the Old Bailey"+LL), ("trial", "a trial at the Old Bailey"+LL), ("bailey_out", "outside the Old Bailey"+LL),
 ("witnesses", "witnesses waiting, Old Bailey"+LL), ("judge", "on the bench, drawing"+LL), ("midnight", "London at night, drawing"+LL), ("coffee", "a coffee stall by night"+LL), ("embankment", "the Embankment by night"+LL), ("court_cross", "a London court, drawing"+LL), ("cross", "a London court, drawing"+LL), ("station", "a London station"+LL),
 ("omnibus", "a City omnibus"+LL), ("kingscross", "outside King's Cross"+LL), ("kxcorner", "King's Cross corner"+LL), ("prison_corridor", "a corridor, Holloway Prison"+LL), ("corridor", "a corridor, Holloway Prison"+LL), ("cell_man", "a remand cell, Holloway Prison"+LL), ("cell_sack", "a prison cell, Holloway"+LL), ("exercise", "a prison exercise yard"+LL),
 ("policeman", "London constables"+LL), ("coroner", "signing papers"+LL), ("oxford", "Oxford Street"+LL), ("cheapside", "Cheapside"+LL), ("strand", "the Strand"+LL), ("yard", "New Scotland Yard, drawing"+LL), ("blackmuseum", "inside Scotland Yard"+LL), ("sorting", "sorting the post"+LL), ("tubes", "the General Post Office"+LL), ("cable", "the cable room, G.P.O."+LL),
 ("hydepark", "Hyde Park Corner"+LL), ("tcr", "Tottenham Court Road corner"+LL), ("hansom", "a hansom cab"+LL), ("fenchurch", "a London crowd"+LL), ("exchange", "outside the Royal Exchange"+LL), ("cafe", "a London café, drawing"+LL), ("policecourt", "a police court, drawing"+LL), ("hospital", "outside a London hospital"+LL), ("tape", "a newspaper telegraph room"+LL),
 ("press", "printing a newspaper"+LL), ("papers", "newspapers going out"+LL), ("subeditors", "the Daily Mail newsroom"+LL), ("lobby", "guests at the Hotel Victoria"+LL), ("arrival", "an arrival at a grand hotel"+LL), ("palmcourt", "a hotel palm court"+LL), ("smoking_grand", "the smoking room of the Grand Hotel"+LL), ("writing", "letter-writers in a hotel"+LL),
 ("drawing", "a hotel drawing room"+LL), ("lounge", "a hotel lounge"+LL), ("pawnshop2", "a pawnbroker's warehouse"+LL), ("pawn", "a pawnbroker's shop"+LL), ("couple", "a gentleman and two ladies"+LL), ("museumcouple", "a gentleman and two ladies"+LL), ("guard", "outside the Bank of England"+LL)]
cap = lambda n: next(v for k, v in P if n.startswith(k))
FCAP = {F("carriage"): "a carriage, London, 1910 · illustrative · Library of Congress", F("train_arrive"): "a station, 1897 · illustrative · Library of Congress", F("crowd"): "London, 1910 · illustrative · Library of Congress", F("sea"): "at sea, 1897 · illustrative · Library of Congress", F("steamer"): "a steamship, 1897 · illustrative · Library of Congress",
 K("pair04"): "two police photographs, 1904"+TV, K("pair_side"): "two police photographs, 1904"+TV, K("hw_1877"): "from the exhibits, 1877"+TV, K("hw_1894"): "from the exhibits, 1896"+TV, K("hw_1904"): "from the exhibits, 1904"+TV, K("ticket"): "his pass to the Old Bailey"+LL, K("griffiths"): "Major Arthur Griffiths"+LL}
S = {
"01": [K("pair04"), I("beck04_eyes"), I("wyatt04_eyes"), K("pair_side")],
"02": [D("ASKED TO PICK HIM OUT", ["1896 · eleven women", "1904 · five women"], hi="eleven"), I("fenchurch_near"), I("drawing_ladies"), B("16", "sixteen women, one wrong man")],
"03": [I("prison_corridor_w"), I("cell_man"), D("HOME OFFICE · THE FILE", ["proof of innocence", "received 1898", "result · nil"], circle="nil"), I("river_night_w")],
"04": [I("beck_hat_w"), I("wyatt_hat_side"), T("PRECINCT ARCHIVE", "Adolf Beck · 1895 to 1909")],
"05": [I("midnight_w"), D("VICTORIA STREET", ["16 December 1895", "about 4.40 p.m."], hi="4.40"), I("hansom_night_w"), I("midnight_lamp")],
"06": [I("beck_top"), D("OTTILIE MEISSONIER", ["\"Sir, I know you.\"", "\"I want my two watches", "and my rings.\""], hi="I know you", foot=OB)],
"07": [I("omnibus_near"), F("carriage"), I("strand_near"), I("policeman_w")],
"08": [I("policeman_w"), D("ROCHESTER ROW · THE CHARGE", ["her complaint · accepted", "his complaint · refused"], circle="refused"), I("beck_face")],
"09": [I("beck_full"), D("ADOLF BECK", ["born 1841 · Norway", "singer · ship broker's clerk", "South America, 1868 to 1884"], hi="Norway"), F("sea"), I("beck_top")],
"10": [I("bank_w"), D("WHAT HE OWED", ["one hotel · £600", "pawned · an umbrella, a watch"], circle="£600"), I("pawnshop2_w"), I("beck_hat_w")],
"11": [I("bond_w"), I("gent_hat"), D("A MISTAKE IN THE STREET", ["\"Oh, pardon; are you", "Lady Everton?\""], hi="Lady Everton", foot=OB), I("lobby_hat")],
"12": [I("smoking_grand_w"), I("writing_near"), K("hw_1894"), D("GRAND HOTEL · LONDON", ["\"Please expect me to-morrow,", "Tuesday, between one and", "two o'clock\""], hi="Please expect me", foot=OB), I("hansom_w")],
"13": [I("lobby_w"), D("WHO HE SAID HE WAS", ["Lord Wilton · Lord Willoughby", "estates in Lincolnshire", "a yacht for the Riviera"], hi="a yacht"), I("arrival_w"), I("couple_top")],
"14": [I("writing_mail_w"), D("A LIST OF DRESSES", ["Redfern · a tailor-made dress", "Cobb, Baker Street · a habit"], hi="Redfern"), D("A CHEQUE FOR £40", ["Union Bank", "no such branch"], circle="no such branch"), I("bankhall_w")],
"15": [I("drawingroom_w"), D("AND ONE RING, FOR THE SIZE", ["to be returned that evening", "by a messenger with one arm"], circle="one arm"), I("smoking_club_w"), I("gent_hat")],
"16": [I("bond_cab"), D("FANNY NUTT · AGED 21", ["\"it was a most heartless", "thing to do\""], hi="heartless", foot=OB), I("drawing_ladies"), I("pawn_man")],
"17": [I("papers_w"), I("kingscross_w"), D("ADOLF BECK · IN THE ROW", ["\"I am perfectly satisfied.\""], hi="satisfied", foot=NB), I("witnesses_w")],
"18": [D("THE WOMEN SAID", ["\"I believe he is the man.\"", "\"I feel almost sure ...\"", "\"I can swear to him.\""], hi="almost sure", foot=NB), I("beck04_side"), D("FANNY NUTT", ["\"I should know him", "among a thousand\""], circle="a thousand", foot=OB), I("cross_gallery")],
"19": [B("ANALYSIS", "what they were asked"), I("fenchurch_w"), D("BETWEEN CRIME AND PARADE", ["a year · for most of them", "the arrest · in the newspapers"], hi="a year", foot=AN), I("beck04"), I("subeditors_w")],
"20": [D("WHO DID NOT PICK HIM", ["Beck said · twelve", "the police said · five or six"], circle="five or six"), I("van_near"), I("tape_man"), D("MRS CAWSTON", ["\"positively\"", "not the man"], hi="not the man", foot=NB)],
"21": [I("yard_w"), I("sorting_near"), D("A LETTER FROM A STRANGER", ["1877 · John Smith", "the same lord", "the same rings"], circle="John Smith"), I("smith77")],
"22": [I("smith77_face"), D("THE RETIRED CONSTABLE", ["\"There is no doubt whatever.\"", "\"I know quite well what is", "at stake on my answer.\""], hi="no doubt", foot=OB.replace("Old Bailey Proceedings", "police court evidence")), I("beck_face"), I("blackmuseum_w")],
"23": [I("smith77_w"), D("SPRING 1877", ["John Smith · London, in prison", "Adolf Beck · Lima, Peru"], circle="Lima, Peru"), F("steamer"), I("beck_top")],
"24": [I("bailey_out_w"), D("THE JUDGE · FORREST FULTON", ["1877 · prosecuted John Smith", "1896 · tried Adolf Beck"], hi="prosecuted"), I("judge_w"), I("bailey_trial_w")],
"25": [I("cross_witness"), I("cross_gallery"), I("trial_dock"), I("witnesses_w")],
"26": [I("trial_bench"), K("hw_1894"), D("THOMAS GURRIN · HANDWRITING", ["the notes and the cheques", "Adolf Beck, in disguise"], hi="in disguise"), I("coroner_w")],
"27": [K("hw_1877"), D("ALSO IN THE COURTROOM", ["the papers of 1877", "John Smith's own notes"], circle="1877"), I("trial_dock"), K("hw_1894")],
"28": [B("ANALYSIS", "one hand, one man"), D("IF ONE MAN WROTE BOTH", ["1877 · he was in London", "1877 · Beck was in Peru", "he was not Beck"], circle="not Beck", foot=AN), I("beck_top"), I("trial_bench")],
"29": [I("court_cross_w"), D("HORACE AVORY · OBJECTION", ["no old conviction", "before the verdict"], hi="before the verdict"), I("cross_witness")],
"30": [I("judge_w"), D("THE RULING", ["\"another and distinct issue ...", "calculated to mislead", "the jury\""], hi="mislead", foot=OB), I("corridor_men"), B("STOPPED")],
"31": [I("bailey_trial_w"), I("beck04_face"), D("BECK TO THE JURY", ["\"I have had nothing to do", "with them. I am absolutely", "innocent.\""], circle="innocent", foot=NB)],
"32": [D("5 MARCH 1896 · GUILTY", ["\"absolutely overwhelming\"", "seven years"], circle="seven years", foot=NB), I("van_near"), I("papers_near"), D("MR GILL, TO THE PRESS", ["\"a grave miscarriage", "of justice\""], hi="miscarriage", foot=NB)],
"33": [I("tcr_w"), D("ROSEBERY AVENUE · 1896", ["Dr Marsh · jewellery"], circle="Dr Marsh"), I("wyatt_hat"), I("exchange_near")],
"34": [I("exercise_w"), I("smith81"), D("CONVICT NUMBERS", ["John Smith · D 523", "Adolf Beck · DW 523"], circle="DW 523"), I("exercise_near"), I("smith81_face")],
"35": [I("cell_man"), D("TEN PETITIONS · 1896 TO 1898", ["the governor's note ·", "convicted as Smith, 1877"], hi="Smith"), I("coroner_w"), D("HOME OFFICE · THE FIRST ONE", ["\"nil\""], circle="nil", foot=NB)],
"36": [I("yard_w"), D("SINCE BECK WAS LOCKED UP", ["this class of crime", "\"had entirely ceased\""], hi="entirely ceased", foot=NB), I("wyatt_hat_face")],
"37": [I("tubes_near"), D("JOHN SMITH · PRISON RECORD", ["hair · brown", "eyes: brown"], circle="eyes: brown"), D("ADOLF BECK · JANUARY 1896", ["hair · grey", "eyes: blue"], circle="eyes: blue"), K("pair_eyes")],
"38": [K("trio"), I("beck04_eyes"), D("THE FILE WAS REFUSED", ["What was confidential in it?", "\"I do not know.\""], circle="do not know", foot=NB), I("cable_w")],
"39": [I("smith81_face"), I("prison_corridor_w"), D("PORTLAND · 19 MAY 1898", ["\"Beck has not been", "circumcised\""], hi="has not", foot=NB)],
"40": [B("TWO MEN"), K("pair_names"), I("hydepark_w"), D("THE HOME OFFICE NOW KNEW", ["Smith was not Beck"], circle="not Beck")],
"41": [I("judge_w"), D("THE JUDGE REPLIES · 1898", ["on Peru · \"I should be", "inclined to regard it with", "great suspicion\""], hi="suspicion", foot=NB), I("trial_bench")],
"42": [B("ANALYSIS", "read it slowly"), D("THE REASONING", ["guilty, because he was Smith", "not Smith, and still guilty"], hi="still guilty", foot=AN), K("hw_beck"), I("sorting_w"), D("DID ANYONE COMPARE THEM?", ["\"No, my lord.\""], circle="No", foot=NB)],
"43": [I("corridor_men"), D("WHAT THEY CHANGED", ["his number"], circle="number"), I("exercise_near"), I("cell_sack_w")],
"44": [I("river_night_w"), I("beck04"), D("THE OLD CONSTABLE, AGAIN", ["clean-shaven · a stranger", "with a beard · John Smith"], hi="John Smith"), I("hansom_night_w")],
"45": [I("strand_w"), K("ticket"), I("oxford_w"), I("subeditors_near"), I("bailey_out_w")],
"46": [I("prison_corridor_w"), K("griffiths"), I("beck_face")],
"47": [I("press_w"), D("MAY 1903", ["\"Where is John Smith?\""], hi="John Smith", foot=NB), I("oxford_w"), I("lobby_hat")],
"48": [I("sorting_near"), D("AN UNSIGNED LETTER · 1904", ["\"the same thing will be", "coming up against you", "again\""], hi="against you", foot=NB), I("coffee_w")],
"49": [I("tcr_near"), D("PAULINE SCOTT · MARCH 1904", ["a watch · a ring · £1"], hi="a ring"), I("policeman_w"), I("cafe_w")],
"50": [I("cafe_man"), D("DE MARIA'S RESTAURANT", ["an hour and a half", "she did not recognise him"], circle="did not"), I("tcr_w"), I("beck04_side")],
"51": [I("beck04"), D("15 APRIL 1904", ["four more women", "\"out of a thousand\""], hi="four more"), F("crowd"), I("cheapside_near")],
"52": [I("policecourt_bench"), D("BECK · THE POLICE COURT", ["\"Before God, my Maker,", "I am absolutely innocent\""], hi="innocent", foot=O4), I("tape_w"), I("bailey_van_w")],
"53": [I("trial_dock"), D("27 JUNE 1904 · GUILTY", ["the judge has doubts", "sentence · postponed"], circle="postponed"), I("judge_w"), I("bailey_out_w")],
"54": [I("cell_sack_w"), I("beck04_eyes"), I("wyatt_hat"), B("TEN DAYS")],
"55": [I("kxcorner_w"), D("7 JULY 1904", ["Violet and Beulah Turner", "one ring from each"], hi="one ring"), I("wyatt04_side"), I("lounge_w")],
"56": [D("AT THE DOOR", ["\"will you give the servant", "a half-crown?\""], circle="half-crown", foot=NB), I("fenchurch_near"), I("hansom_near"), I("pawn_w"), I("pawn_man")],
"57": [I("tcr_near"), D("INSPECTOR JOHN KANE", ["both trials · he was there", "7 July · he went to look"], hi="he went to look"), I("wyatt04"), I("wyatt04_eyes")],
"58": [K("hw_1877"), K("hw_1894"), K("hw_1904"), K("hw_three")],
"59": [D("THOMAS GURRIN · 1904", ["\"beyond any doubt\"", "the same handwriting"], circle="beyond any doubt", foot=NB), I("beck04_face"), D("MRS CAWSTON", ["1896 · not Beck", "1904 · this man"], hi="this man"), F("train_arrive"), I("exchange_w")],
"60": [I("wyatt04"), D("JOHN SMITH WAS ALSO", ["Captain Weiss · Dr Marsh", "Dr Wyatt · Dr Meyer"], hi="Dr Meyer"), F("sea"), I("wyatt04_face")],
"61": [I("trial_dock"), D("15 SEPTEMBER 1904", ["\"I am exceedingly sorry.\""], hi="sorry", foot=NB), D("THE JUDGE", ["\"allowing an innocent man", "to suffer in your stead\""], circle="innocent man", foot=NB), I("van_near")],
"62": [I("press_w"), D("THE OFFER", ["£2,000 · refused", "£5,000 · and an inquiry"], circle="£5,000"), I("subeditors_w"), I("lounge_w")],
"63": [B("ANALYSIS", "who was wrong?"), K("pair_hat"), K("pair_ears"), D("THE INQUIRY ON EYEWITNESSES", ["\"perhaps of all classes of", "evidence the least to be", "relied upon\""], hi="the least", foot=NB)],
"64": [I("beck_top"), D("THE CASE AGAINST BECK", ["white spats · pawn tickets", "debts · and he ran"], hi="he ran"), I("pawnshop2_w"), I("beck_hat_w")],
"65": [B("THE PAPER"), K("pair_eyes"), K("hw_three"), I("tubes_w")],
"66": [I("bailey_out_w"), D("CRIMINAL APPEAL ACT 1907", ["a court to hear appeals", "opened 1908"], circle="1908", foot="our card"), I("court_cross_w"), I("bailey_trial_w")],
"67": [I("hospital_w"), D("ADOLF BECK", ["Middlesex Hospital", "7 December 1909"], hi="7 December"), I("embankment_w"), I("beck_full")],
"68": [K("pair_names"), I("beck04_eyes"), I("wyatt04_eyes"), I("beck_top"), T("PRECINCT ARCHIVE", "this case file is closed")],
}
FB = {F("carriage"): F("train_arrive"), F("crowd"): F("platform"), F("steamer"): F("sea")}  # loc.gov was down on 26 Dec: clips from the two films already cached
FCAP[F("platform")] = FCAP[F("train_arrive")]
for k, sh in S.items(): S[k] = [FB[v] if isinstance(v, str) and v in FB and not os.path.exists(f"{os.path.dirname(os.path.abspath(__file__))}/{v}") else v for v in sh]
CH = {}
vdir = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location("ms", f"{vdir}/make_script.py"); ms = importlib.util.module_from_spec(sp); sp.loader.exec_module(ms)
n = 1
for t, bs in ms.C: CH[f"{n:02d}"] = t; n += len(bs)
FOG = {"05", "33", "48"}
beats = []; used = {}
for b in json.load(open(f"{vdir}/beats.json")):
    i = b["id"]; shots = S[i]
    for v in shots:
        if isinstance(v, str):
            used[v] = used.get(v, 0) + 1
            if not os.path.exists(f"{vdir}/{v}"): print("MISSING", i, v)
        elif v["anim"]["kind"] == "doc":
            a = v["anim"]
            for l in a["lines"] + [a["head"]]:
                if len(l) > 32: print("long line", i, len(l), l)
            for k in ("hi", "circle"):
                if a[k] and sum(l.count(a[k]) for l in [a["head"]] + a["lines"]) != 1: print("mark count", i, k, a[k])
        elif v["anim"]["kind"] == "big" and len(v["anim"]["text"]) > 12: print("big too long", i)
    caps = {v: cap(os.path.basename(v)[:-4]) for v in shots if isinstance(v, str) and "/img/" in v}
    caps.update({k: v for k, v in FCAP.items() if k in shots})
    if i == "01": caps = {v: "a police photograph, 1904" for v in caps}  # the opening does not say who is who
    for x in caps.values():
        if len(x) > 66: print("long caption", i, len(x), x)
    first = next((v for v in shots if isinstance(v, str) and "/img/" in v), I("midnight_w"))
    e = {"id": i, "visual": first, "motion": ["in", "left", "out", "right"][int(i) % 4], "fallback": I("midnight_w"), "shots": shots, "captions": caps}
    if i in CH and i != "01": e["pause_before"] = 1.4
    if i in FOG: e["fog"] = 0.5
    if any(isinstance(v, str) and "fenchurch" in v for v in shots): e["mode"] = "depth"  # the cut-out smears a crowd
    beats.append(e)
assert len(beats) == len(S), (len(beats), len(S))
json.dump({"music_db": -23, "chapters": CH, "beats": beats}, open(f"{vdir}/edit.json", "w"), indent=1, ensure_ascii=False)
print(len(beats), "beats;", sum(len(b["shots"]) for b in beats), "shots;", sum(isinstance(v, dict) and v["anim"]["kind"] == "doc" for b in beats for v in b["shots"]), "docs;", sum(isinstance(v, str) and "footage" in v for b in beats for v in b["shots"]), "footage;", len({v for v in used if "/img/" in v}), "images", [k for k, v in used.items() if v > 5])
