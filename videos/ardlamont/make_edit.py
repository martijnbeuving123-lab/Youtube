"""Ardlamont edit plan (v2 live style). Run: python3 videos/ardlamont/make_edit.py"""
import json, os
I = lambda n: f"assets/img/{n}.jpg"
T3 = "our typed transcription · Trial of A. J. Monson, NBT"
c = "our card"
def D(head, lines, hi="", circle="", foot=T3):
    return {"anim": {"kind": "doc", "head": head, "lines": lines, "hi": hi, "circle": circle, "foot": foot}}
def B(text, sub=""): return {"anim": {"kind": "big", "text": text, "sub": sub}}
def T(text, sub): return {"anim": {"kind": "title", "text": text, "sub": sub}}
F = "assets/footage/"
def cap(n):
    P = [("house", "Ardlamont House · Trial of A. J. Monson, 1908"), ("wood", "the scene of the death, Ardlamont · Trial of A. J. Monson, 1908"),
     ("plan_estate", "plan of the Ardlamont grounds · trial volume, 1908"), ("plan_line", "plan of the scene and the line of fire · trial volume, 1908"),
     ("bell", "Dr Joseph Bell · Wikimedia Commons / Wellcome"), ("littlejohn", "Dr Henry Littlejohn · Wellcome Collection"),
     ("hambrough", "Cecil Hambrough · Wikimedia Commons"), ("asher", "Alexander Asher, Solicitor General · trial volume, 1908"),
     ("thomson", "John Comrie Thomson, for the defence · trial volume, 1908"), ("judge", "the Lord Justice-Clerk, Lord Kingsburgh · trial volume, 1908"),
     ("doyle", "Arthur Conan Doyle · Library of Congress"), ("ss_fight", "Sherlock Holmes, by George Hutchinson · A Study in Scarlet"),
     ("ss_front", "Sherlock Holmes, by George Hutchinson · A Study in Scarlet"), ("ss_n", "A Study in Scarlet, with a note by Dr Bell · Internet Archive"), ("ss_t", "A Study in Scarlet, with a note by Dr Bell · Internet Archive"),
     ("edin", "Edinburgh, 1890s to 1908 · Library of Congress"), ("glasgow", "Glasgow, 1890s · Library of Congress"), ("george", "George Square, Glasgow, 1890s · Library of Congress"),
     ("greenock", "Prince's Pier, Greenock, 1890s · Library of Congress"), ("inveraray", "Inveraray, 1890s · Library of Congress"),
     ("rothesay", "Rothesay, on the Clyde, 1890s · Library of Congress"), ("dunoon", "Dunoon, on the Clyde, 1890s · Library of Congress"),
     ("duck", "a shooting party, 1890 · illustrative · Library of Congress")]
    return next(v for k, v in P if n.startswith(k))
FCAP = {F+"sardine.mp4": "net fishing, France, 1896 · illustrative · Library of Congress", F+"smacks.mp4": "fishing smacks, 1897 · illustrative · Library of Congress",
 F+"races.mp4": "a racecourse, 1897 · illustrative · Library of Congress", F+"races2.mp4": "a racecourse, 1897 · illustrative · Library of Congress",
 F+"coptic.mp4": "a steamer, 1897 · illustrative · Library of Congress"}
S = {
"01": [I("ss_fight"), I("bell_wide"), I("edin_castle_w")],
"02": [I("hambrough_wide"), D("TWO POLICIES · AUGUST 1893", ["insured for £20,000", "dead within a week"], circle="£20,000", foot=c), D("DR JOSEPH BELL · IN COURT", ["\"inflicted by a gun", "in the hand of another\""], hi="in the hand of another")],
"03": [I("littlejohn_face"), I("plan_line_mid"), T("PRECINCT ARCHIVE", "Ardlamont · 1893")],
"04": [I("hambrough_face"), D("WINDSOR DUDLEY CECIL HAMBROUGH", ["known as Cecil · aged 20", "lieutenant in the militia", "comes of age in May 1894"], circle="aged 20", foot=c), I("hambrough_wide")],
"05": [I("glasgow_univ_w"), D("MAJOR DUDLEY HAMBROUGH", ["family estates · mortgaged", "the lender takes them over"], hi="mortgaged", foot=c), D("1890 · THE TUTOR'S FEE", ["£300 a year"], circle="£300", foot=c)],
"06": [D("ALFRED JOHN MONSON", ["army tutor · a clergyman's son", "married, with young children"], hi="tutor", foot=c), I("house_left"), D("AUGUST 1892", ["Monson · adjudicated bankrupt"], circle="bankrupt", foot=c), I("hambrough_face")],
"07": [D("ALLOWANCE FROM LONDON", ["£5 a week"], circle="£5", foot=c), I("rothesay_castle_w"), D("MONSON TO THE MONEY-LENDER", ["\"swarms of rabbits and sea birds,", "but I have not a gun yet.", "Uncle is taking care of two.\""], hi="Uncle")],
"08": [I("house_wide"), I("dunoon_bay_w"), D("ARDLAMONT · THE SEASON OF 1893", ["house and shootings", "rent · £450"], circle="£450", foot=c), I("plan_estate_w")],
"09": [I("glasgow_bridge_w"), D("REFUSED OR NEVER COMPLETED", ["21 July 1893 · £50,000", "24 July 1893 · £50,000"], hi="", circle="24 July", foot=c), D("THE COMPANIES' QUESTION", ["what do you lose", "if this young man dies?"], hi="lose", foot="our paraphrase")],
"10": [I("george_square_w"), D("WHAT MONSON SAID · 2 AUGUST", ["\"trustee and guardian\"", "a fortune of £200,000", "a loan of £20,000 from his wife"], circle="trustee", hi="£200,000"), I("glasgow_bridge2_w")],
"11": [D("PREMIUM · 8 AUGUST 1893", ["£194 3s. 4d."], circle="£194", foot=c), I("glasgow_univ_w"), D("THE MONEY BEHIND IT", ["a cheque for £250, from London", "payment stopped"], hi="payment stopped", foot=c)],
"12": [D("MUTUAL LIFE · NEW YORK", ["policy one · £10,000", "policy two · £10,000"], circle="policy two", foot=c), I("dunoon_steamer"), D("LETTER · 7 AUGUST 1893", ["\"in the event of my death ...", "you will be the sole beneficiary", "of these policies\""], hi="sole beneficiary")],
"13": [I("greenock_ship"), F+"coptic.mp4", D("SEEN BY A FELLOW PASSENGER", ["about thirty-three", "slightly built · sallow", "from the estate office, said Monson"], hi="sallow")],
"14": [I("house_door"), D("THE GUEST", ["Edward Scott · engineer"], circle="engineer", foot=c), D("THE STEAM YACHT ALERT", ["price agreed · £1,200", "price paid · nothing"], hi="nothing", foot=c), I("rothesay_boats")],
"15": [F+"races.mp4", D("THE CROWN'S ACCOUNT", ["Edward Sweeney, alias Davis,", "alias Scott · bookmaker"], circle="bookmaker"), F+"races2.mp4", D("THE SHERIFF ASKS WHO SCOTT IS", ["\"I have no further answer", "to give.\""], hi="no further answer")],
"16": [F+"sardine.mp4", I("plan_estate_wood"), F+"smacks.mp4", I("inveraray_boat")],
"17": [I("rothesay_west_w"), D("MONSON · TO THE SHERIFF", ["the boat struck a rock", "Hambrough sat on it, laughing", "Monson swam for a second boat"], circle="laughing", foot=T3+" (summary)"), D("MONSON · TO THE SHERIFF", ["\"I consider", "that I saved it.\""], hi="saved it")],
"18": [I("inveraray_boat"), D("THE BOAT-HIRER · EVIDENCE", ["no plug hole when he let it", "a hole now, cut with a knife", "hidden by the guard board"], circle="with a knife", foot=T3+" (summary)"), I("rothesay_east_w"), D("WHO CUT IT?", ["the Crown · Monson or Scott", "Monson · Hambrough himself"], hi="Hambrough himself", foot=c)],
"19": [I("wood_dark"), D("THURSDAY 10 AUGUST 1893", ["about 6 a.m. · Mrs Monson leaves", "about 9 a.m. · three men, two guns"], circle="two guns", foot=c), I("plan_estate_wood")],
"20": [I("plan_estate_w"), D("JAMES DUNN · AT THE WINDOW", ["Hambrough · to the right, alone", "Monson and Scott · to the left"], hi="alone", foot=T3+" (summary)"), I("wood_wide"), B("ONE SHOT", "about three minutes later")],
"21": [I("house_wide"), D("THE PLOUGHMAN · EVIDENCE", ["Monson carried two guns,", "\"one in each hand\""], circle="one in each hand"), I("house_door"), D("MONSON · TO THE BUTLER", ["Mr Hambrough has shot himself"], hi="shot himself", foot=T3+" (summary)")],
"22": [I("wood_stones"), D("THE GARDENER · EVIDENCE", ["on his back, on the old dyke", "\"a good pool of blood\"", "on the clothes · a little"], hi="pool of blood"), D("BESIDE THE BODY", ["no gun"], circle="no gun", foot=c), I("house_left")],
"23": [I("wood_wide"), D("ARCHIBALD WHYTE · EVIDENCE", ["\"two small pieces of bone\"", "\"In the larger ...", "there were three pellets\""], circle="three pellets"), I("wood_stones"), D("ARCHIBALD WHYTE · EVIDENCE", ["\"buried them ...", "with a sod off the dyke\""], hi="buried them")],
"24": [I("house_door"), D("AT LUNCH", ["\"Firearms are best", "left alone.\""], hi="left alone"), I("dunoon_pier_w"), D("EDWARD SCOTT", ["leaves by the afternoon boat"], circle="afternoon", foot=c)],
"25": [I("house_left"), D("DR JOHN MACMILLAN · REPORT", ["\"a charge of small shot fired", "from a distance of", "perhaps 12 inches\""], circle="12 inches"), D("INSURANCE CERTIFICATE", ["\"accidentally shot", "by his own gun\""], hi="accidentally"), I("hambrough_wide")],
"26": [I("inveraray_w"), D("23 AUGUST 1893 · INVERARAY", ["two insurance men", "one public prosecutor", "and Monson, there to collect"], circle="to collect", foot=c), I("inveraray_s_w")],
"27": [I("house_wide"), D("THE FACTOR OF THE ESTATE", ["he believed Cecil's life", "\"had not been insured\""], hi="not been insured"), D("TWO WEEKS LATER", ["£20,000"], circle="£20,000", foot=c), I("inveraray_boat")],
"28": [D("THE GUN IN THE REPORT", ["a short boy's gun · 20-bore"], hi="20-bore", foot=c), D("THE GUN THAT FIRED", ["Monson's own · 12-bore"], circle="12-bore", foot=c), I("duck_1_w"), D("THE FISCAL TO THE DOCTOR", ["\"How do you reconcile it?\""], hi="reconcile")],
"29": [I("wood_dark"), D("DR MACMILLAN · THE TEST", ["\"in every possible position\"", "\"absolutely impossible\""], circle="impossible\"", foot=T3), D("DR MACMILLAN · HIS MISTAKE", ["\"taking moral instead", "of medical evidence\""], hi="moral instead"), I("house_door")],
"30": [D("29 AUGUST 1893", ["Alfred John Monson", "arrested"], circle="arrested", foot=c), I("inveraray_s_w"), D("THE GUNS · HIS EXPLANATION", ["exchanged that morning"], hi="exchanged", foot=c), D("EDWARD SCOTT", ["sentence of outlawry"], circle="outlawry", foot=c)],
"31": [I("littlejohn_wide"), I("edin_grass_w"), D("VENTNOR · 4 SEPTEMBER 1893", ["the grave is opened", "photographs are taken", "the skull goes to Edinburgh"], hi="the skull", foot=c), I("littlejohn_face")],
"32": [I("wood_stones"), D("DR LITTLEJOHN · 12 SEPTEMBER", ["\"a circular staining of the grass\"", "tested · blood"], circle="blood", foot=T3), D("THE DITCH", ["no blood", "no broken bracken"], hi="no broken bracken", foot=c), I("littlejohn_face")],
"33": [I("bell_face"), I("doyle_young_face"), D("CONAN DOYLE TO BELL · 4 MAY 1892", ["\"It is most certainly to you", "that I owe Sherlock Holmes.\""], hi="Sherlock Holmes", foot="letter of 4 May 1892"), I("ss_name")],
"34": [D("CROWN WITNESS NO. 30", ["Dr Patrick Heron Watson", "army surgeon in the Crimea"], circle="Watson"), I("ss_fight2"), D("CROWN WITNESS NO. 31", ["Dr Joseph Bell"], circle="Bell"), I("ss_note_w")],
"35": [I("edin_princes_w"), D("THE EXPERIMENTS", ["1 · sheets of card", "2 · card heads lined with clay", "3 · the bodies of the dead"], hi="bodies of the dead", foot=c), I("duck_1_w"), I("bell_paper")],
"36": [I("bell_wide"), D("A SHOTGUN CHARGE", ["close · like a single ball", "further off · a spreading cloud"], hi="single ball", foot="our summary of the evidence"), D("UNDER THREE FEET", ["\"something frightful\""], circle="frightful", foot="Dr Littlejohn · "+T3)],
"37": [D("HOW FAR AWAY WAS THE GUN?", ["Littlejohn · 9 feet, closest match", "Watson · something like 9 feet", "Bell · 6 to 9 feet"], hi="closest match", circle="6 to 9", foot="our summary of the evidence"), I("littlejohn_wide"), I("bell_face"), D("DIRECTION", ["from behind · nearly level"], circle="from behind", foot=c)],
"38": [I("wood_wide"), I("plan_line_mid"), D("PELLET MARKS", ["rowan · lime · beech", "6 feet above the ground"], circle="rowan", foot=c), I("plan_line_top")],
"39": [I("plan_line_head"), D("JAMES MACNAUGHTON · GUNMAKER", ["22 feet from the rowan"], circle="22 feet"), I("wood_dark"), D("JAMES MACNAUGHTON · EVIDENCE", ["\"the officer's head", "interrupted my aim\""], hi="interrupted my aim")],
"40": [I("edin_castle_w"), D("EDINBURGH · 12 DECEMBER 1893", ["H.M. Advocate against", "Alfred John Monson", "ten days"], circle="ten days", foot=c), I("edin_north_w"), I("judge_wide")],
"41": [I("thomson_face"), D("DR BELL · CROSS-EXAMINED", ["\"I have not visited", "the scene of the accident.\""], hi="not visited"), I("bell_paper"), D("DR BELL · CROSS-EXAMINED", ["\"infinite possibilities\""], circle="infinite")],
"42": [I("bell_face"), D("DR BELL · CROSS-EXAMINED", ["\"I could imagine it was", "as near as about 4 feet.\""], circle="4 feet"), I("ss_fight"), I("thomson_face")],
"43": [B("ANALYSIS", "look again at the trees"), D("TOM SPEEDY · FOR THE DEFENCE", ["\"All over the wood", "I found such marks.\""], hi="All over"), I("wood_wide"), D("THE CROWN'S SURVEYOR", ["\"I made no examination", "of the trees except those ...\""], circle="no examination")],
"44": [I("plan_line_top"), D("PROFESSOR MATTHEW HAY", ["as a measure of distance:", "\"Absolutely worthless.\""], hi="worthless"), D("PROFESSOR MATTHEW HAY", ["\"50 or 60 feet", "and 2 or 3 feet\""], circle="2 or 3"), I("plan_line_mid")],
"45": [I("wood_stones"), D("SHOT FROM BEHIND, WALKING", ["expected · on his face", "found · on his back"], hi="on his back", foot="our summary · Professor Hay"), I("plan_line_head"), D("MONSON · TO THE FACTOR", ["\"I don't know where we lifted", "him from, but we lifted him.\""], circle="lifted him.")],
"46": [B("AMBERITE", "a new smokeless powder"), I("duck_1_w"), D("TOM SPEEDY'S TEST", ["one shot, at one inch", "through his wife's hair"], circle="his wife's hair", foot="the judge's summing-up · NBT"), D("RESULT", ["\"no singeing\""], hi="no singeing", foot="the judge's summing-up · NBT")],
"47": [I("house_door"), D("DR MACMILLAN · FIRST REPORT", ["\"exactly what I would expect\"", "from small shot at 12 inches"], hi="exactly", circle="12 inches"), I("hambrough_face"), I("thomson_face")],
"48": [D("DR MACMILLAN IN AUGUST", ["an accident"], hi="an accident", foot=c), D("DR MACMILLAN IN SEPTEMBER", ["not an accident"], circle="not", foot=c), I("thomson_face"), I("wood_dark")],
"49": [I("duck_1_w"), D("COLONEL GEORGE TILLARD", ["Madras Staff Corps, retired", "a gun accident · March 1871"], circle="March 1871"), D("COLONEL TILLARD · EVIDENCE", ["\"both barrels of the gun", "had gone off\""], hi="both barrels")],
"50": [D("COLONEL TILLARD · EVIDENCE", ["\"dug a trench in behind the ear", "in a horizontal direction\""], hi="horizontal"), I("duck_face"), D("THE DIFFERENCE", ["Tillard · skin blackened", "Hambrough · no blackening"], circle="no blackening", foot=c), I("judge_face")],
"51": [I("rothesay_boats"), D("JAMES DONALD · CROWN WITNESS", ["\"the charge having gone", "close past his head\""], hi="close past his head"), I("hambrough_wide"), D("JAMES DONALD · CROWN WITNESS", ["\"holding the gun by the barrel\""], circle="by the barrel")],
"52": [B("ANALYSIS", "two sides, one wound"), D("MURDER?", ["medical men who could not", "make it happen by accident"], hi="could not", foot="our analysis · interpretation"), D("ACCIDENT?", ["a colonel with the same scar", "a victim with the same habit"], circle="same habit", foot="our analysis · interpretation"), I("bell_wide"), I("hambrough_face")],
"53": [D("SIGNED BY A MINOR", ["can he sign away £20,000?"], circle="minor", foot=c) if False else D("THE LETTER OF 7 AUGUST", ["signed at the age of 20", "worth · doubtful in law"], hi="doubtful", foot=c), I("thomson_face"), D("THE INSURANCE MANAGER", ["Monson \"seemed to know quite well\"", "a minor could not assign a policy"], circle="a minor"), D("MAY 1894", ["Cecil turns twenty-one"], hi="twenty-one", foot=c)],
"54": [I("asher_face"), D("THE CROWN'S CASE", ["penniless in August", "claiming by 21 August", "a friend's \"bluff\""], hi="penniless", circle="bluff", foot="our summary of the evidence"), I("inveraray_w")],
"55": [I("judge_face"), D("THE JUDGE · TO THE JURY", ["\"a path on which", "you have light\""], hi="light"), I("judge_wide"), D("THE JUDGE · TO THE JURY", ["\"a bad man, a liar,", "and a cheat\""], circle="a cheat")],
"56": [I("house_door"), D("THE FACTOR · ON MONSON", ["\"he was crying\""], hi="crying", foot=T3), I("judge_face"), D("THE JUDGE · TO THE JURY", ["\"you must not put too much", "upon that\""], circle="too much")],
"57": [I("edin_princes_w"), D("22 DECEMBER 1893", ["3.53 p.m. · the jury retires", "73 minutes"], circle="73 minutes", foot=c), D("THREE VERDICTS", ["guilty", "not guilty", "not proven"], hi="not proven", foot=c)],
"58": [B("NOT PROVEN", "on both charges"), I("edin_grass_w"), I("thomson_face"), I("edin_castle_w")],
"59": [D("LONDON · EARLY 1894", ["a figure of Monson, with a gun", "near the Chamber of Horrors"], hi="with a gun", foot="Monson v Tussauds [1894] 1 QB 671"), I("house_wide"), D("DAMAGES", ["one farthing"], circle="farthing", foot="Monson v Tussauds"), I("judge_wide")],
"60": [I("edin_north_w"), D("EDINBURGH · MAY 1894", ["Edward Scott, on stage", "part of a conjurer's act"], circle="conjurer", foot=c), D("HIGH COURT", ["sentence of outlawry · recalled"], hi="recalled", foot=c), I("edin_princes_w")],
"61": [D("OLD BAILEY · 25 JULY 1898", ["Honour · Monson · Metcalfe", "a policy got by false pretences"], hi="false pretences", foot="our transcription · Old Bailey Proceedings"), D("VERDICT", ["guilty"], circle="guilty", foot="Old Bailey Proceedings"), D("SENTENCE", ["\"Five Years'", "Penal Servitude\""], circle="Five Years", foot="Old Bailey Proceedings"), I("ss_fight2") if False else I("glasgow_bridge2_w")],
"62": [B("ANALYSIS", "do not read it backwards"), D("WHAT 1898 PROVES", ["he cheated an insurance company"], hi="cheated", foot="our analysis · interpretation"), D("WHAT IT DOES NOT PROVE", ["who fired a gun in 1893"], circle="who fired", foot="our analysis · interpretation"), I("wood_dark"), I("judge_face")],
"63": [I("ss_fight"), D("BEFORE THE EXPERTS ARRIVED", ["lifted · washed · dressed", "buried"], circle="buried", foot=c), I("bell_paper"), I("wood_stones"), I("bell_wide")],
"64": [I("edin_castle_w"), D("SCOTLAND · 1 JANUARY 2026", ["new trials · two verdicts", "guilty · not guilty"], circle="two verdicts", foot="Victims, Witnesses, and Justice Reform (Scotland) Act 2025"), I("judge_wide")],
"65": [I("hambrough_face"), D("THE COFFIN PLATE", ["\"Died from gun accident", "at Ardlamont\""], hi="gun accident"), I("house_wide"), T("PRECINCT ARCHIVE", "this case file is closed")],
}
CH = {}
import importlib.util
vdir = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location("ms", f"{vdir}/make_script.py"); ms = importlib.util.module_from_spec(sp); sp.loader.exec_module(ms)
n = 1
for t, bs in ms.C: CH[f"{n:02d}"] = t; n += len(bs)
FOG = {"16", "19", "20", "22", "38"}
beats = []
for b in json.load(open(f"{vdir}/beats.json")):
    i = b["id"]; shots = S[i]
    for v in shots:
        if isinstance(v, str): assert os.path.exists(f"{vdir}/{v}"), (i, v)
        elif v["anim"]["kind"] == "doc":
            a = v["anim"]
            for l in a["lines"] + [a["head"]]:
                if len(l) > 44: print("long line", i, len(l), l)
            allt = [a["head"]] + a["lines"]
            for k in ("hi", "circle"):
                if a[k] and sum(l.count(a[k]) for l in allt) != 1: print("mark count", i, k, a[k], sum(l.count(a[k]) for l in allt))
        elif v["anim"]["kind"] == "big" and len(v["anim"]["text"]) > 12: print("big too long", i)
    caps = {v: cap(os.path.basename(v)[:-4]) for v in shots if isinstance(v, str) and "img" in v}
    caps.update({k: v for k, v in FCAP.items() if k in shots})
    for x in caps.values():
        if len(x) > 66: print("long caption", i, len(x), x)
    first = next((v for v in shots if isinstance(v, str) and "img" in v), I("wood_wide"))
    e = {"id": i, "visual": first, "motion": ["in", "left", "out", "right"][int(i) % 4], "fallback": I("wood_wide"), "shots": shots, "captions": caps}
    if i in CH and i != "01": e["pause_before"] = 1.4
    if i in FOG: e["fog"] = 0.5
    beats.append(e)
assert len(beats) == len(S)
json.dump({"music_db": -23, "chapters": CH, "beats": beats}, open(f"{vdir}/edit.json", "w"), indent=1, ensure_ascii=False)
print(len(beats), "beats;", sum(isinstance(v, dict) and v["anim"]["kind"] == "doc" for b in beats for v in b["shots"]), "docs;", sum(isinstance(v, str) and "footage" in v for b in beats for v in b["shots"]), "footage;", len({v for b in beats for v in b["shots"] if isinstance(v, str) and "img" in v}), "images", CH)
