"""Slater edit plan (v2 live style). Run: python3 videos/slater/make_edit.py"""
import json, os
I = lambda n: f"assets/img/{n}.jpg"
T3 = "our typed transcription · Trial of Oscar Slater, NBT"
N = "NBT"
def D(head, lines, hi="", circle="", foot=T3):
    return {"anim": {"kind": "doc", "head": head, "lines": lines, "hi": hi, "circle": circle, "foot": foot}}
def B(text, sub=""): return {"anim": {"kind": "big", "text": text, "sub": sub}}
def T(text, sub): return {"anim": {"kind": "title", "text": text, "sub": sub}}
F = "assets/footage/"
HALL = "the hall of the flat · police photograph · NBT"; DIN = "the dining-room · police photograph · NBT"
SL = "Oscar Slater · Trial of Oscar Slater, NBT"; CT = "Slater's trial, Edinburgh, May 1909 · photograph in court · NBT"
LU = "the Lusitania · Library of Congress"; DY = "Sir Arthur Conan Doyle · Library of Congress"
CAP = {"hall_east": HALL, "hall_west": HALL, "hall_door": HALL, "hall_clock": HALL, "hall_dark": HALL,
 "dining_east": DIN, "dining_west": DIN, "dining_table": DIN, "dining_room2": DIN, "hearth": DIN,
 "stair_door": "her front door · police photograph · NBT", "door": "her front door · police photograph · NBT",
 "bedroom": "the bedroom · police photograph · NBT", "bedroom_wide": "the bedroom · police photograph · NBT",
 "street": "West Princes Street, Glasgow · NBT", "street_wide": "West Princes Street, Glasgow · NBT", "street_lamp": "West Princes Street, Glasgow · NBT",
 "house_front": "Queen's Terrace, West Princes Street · NBT", "house_steps": "Queen's Terrace, West Princes Street · NBT",
 "slater": SL, "slater_face": SL, "court_wide": CT, "court_dock": CT, "court_public": CT,
 "gilchrist": "Miss Marion Gilchrist · photograph produced in court · NBT", "gilchrist_face": "Miss Marion Gilchrist · photograph produced in court · NBT",
 "guthrie": "Lord Guthrie · NBT", "guthrie_face": "Lord Guthrie · NBT",
 "hammer": "duplicate of the hammer, produced in court · NBT", "hammer_head": "duplicate of the hammer, produced in court · NBT", "hammer_mid": "duplicate of the hammer, produced in court · NBT",
 "lusitania_bow": LU, "lusitania_ny": LU, "lusitania_sea": LU, "lusitania_1": LU,
 "doyle_boater": DY, "doyle_hat": DY, "doyle_desk": DY, "doyle_1914": DY,
 "argyle_street": "Argyle Street, Glasgow, about 1902 · Library of Congress", "argyle_1920s": "Argyle Street, Glasgow, 1920s · Library of Congress",
 "buchanan_street": "Buchanan Street, Glasgow · Library of Congress",
 "trench": "Lieutenant John T. Trench · W. Park, 1927", "trench_face": "Lieutenant John T. Trench · W. Park, 1927",
 "park_title": "William Park's book · Internet Archive", "park_dedication": "Park's dedication to Trench · Internet Archive",
 "doyle_book": "Conan Doyle's book, 1912 · Internet Archive", "nbt_title": "the printed trial · Internet Archive",
 "glaister_wide": "Professor John Glaister · Annan · Wellcome Collection",
 "convict_wide": "a convict, another prison · engraving · illustrative · Wellcome",
 "slater_1928_wide": "Oscar Slater in 1928 · NBT 1929", "royal_infirmary": "Glasgow, about 1910 · illustrative · Wellcome Collection"}
FCAP = {F+"ellis.mp4": "arrivals, New York, 1906 · illustrative · Library of Congress", F+"ellis2.mp4": "arrivals, New York, 1906 · illustrative · Library of Congress",
 F+"harbour.mp4": "New York harbour, 1899 · illustrative · Library of Congress", F+"emigrants.mp4": "landing at New York, 1903 · illustrative · Library of Congress"}
c = "our card"
S = {
"01": [I("hall_east"), D("HELEN LAMBIE · NEW YORK, JANUARY 1909", ["\"I could not tell his face;", "I never saw his face.\""], hi="never saw his face"), D("HELEN LAMBIE · EDINBURGH, MAY 1909", ["\"I did see his face.\""], circle="did see")],
"02": [I("slater_face"), I("court_dock"), I("hall_dark")],
"03": [I("doyle_boater"), I("trench_face"), T("PRECINCT ARCHIVE", "Glasgow · 1908")],
"04": [I("argyle_street"), I("street_wide"), I("house_steps")],
"05": [I("gilchrist_face"), D("MISS MARION GILCHRIST", ["aged 82 · one servant", "jewels worth about £3,000", "kept among her clothes"], circle="£3,000", foot=c), I("bedroom_wide")],
"06": [I("stair_door"), D("HER PRECAUTIONS", ["two extra locks on the door", "a signal to the flat below:", "knock on the floor"], hi="knock on the floor", foot=c)],
"07": [I("hall_west"), D("MONDAY 21 DECEMBER 1908", ["7.00 p.m. · the maid goes out", "for a newspaper", "away about ten minutes"], circle="ten minutes", foot=c)],
"08": [I("dining_room2"), D("ARTHUR ADAMS · EVIDENCE", ["\"a sound like a thud,", "and three distinct knocks\""], circle="three"), I("door"), D("ARTHUR ADAMS · EVIDENCE", ["\"as if it was some one", "chopping sticks\""], hi="chopping sticks")],
"09": [I("stair_door"), I("street_lamp"), I("door")],
"10": [I("hall_door"), I("hall_dark"), D("ARTHUR ADAMS · EVIDENCE", ["the man passed", "\"like greased lightning\""], hi="greased lightning"), I("stair_door")],
"11": [I("hall_clock"), I("dining_east"), I("gilchrist")],
"12": [I("bedroom"), D("LEFT BEHIND", ["a box of matches", "rings · a gold watch", "a gold bracelet"], hi="gold", foot=c), D("DISTURBED", ["a box of private papers", "broken open"], circle="papers", foot=c), D("MISSING, SAID THE MAID", ["one diamond crescent brooch"], circle="brooch", foot=c)],
"13": [I("bedroom_wide"), B("ANALYSIS", "what the room says"), D("HELEN LAMBIE · NEW YORK", ["\"Miss Gilchrist must have", "opened the door.\""], hi="opened the door"), I("door")],
"14": [D("GLASGOW POLICE · FIRST DESCRIPTION", ["between 25 and 30 · slim build", "clean shaven", "light grey overcoat", "dark cloth cap", "\"Cannot be further described.\""], hi="clean shaven", circle="grey"), I("hall_dark")],
"15": [I("street_lamp"), D("MARY BARROWMAN, 14", ["tall and thin · clean shaven", "nose turned to one side", "round tweed hat", "fawn waterproof"], circle="nose", hi="fawn waterproof"), I("street_wide")],
"16": [D("POLICE NOTICE", ["Man 1 · grey overcoat, cloth cap", "Man 2 · fawn coat, tweed hat"], circle="Man 2", foot=c), I("house_front")],
"17": [I("buchanan_street"), D("25 DECEMBER 1908 · INFORMATION", ["\"a German Jew\" known as Oscar", "offering a pawn ticket:", "a diamond crescent brooch"], hi="pawn ticket", circle="Oscar"), I("argyle_street")],
"18": [I("slater"), D("ALSO KNOWN AS", ["Oscar Leschziner · his real name", "Anderson · on the doorplate", "George · in New York"], circle="Leschziner", foot=c), D("69 ST GEORGE'S ROAD", ["A. ANDERSON", "DENTIST"], circle="DENTIST", foot="our reconstruction of the doorplate")],
"19": [I("royal_infirmary"), D("CHRISTMAS NIGHT 1908", ["9.05 p.m. train to Liverpool", "nine trunks, two passengers"], circle="nine trunks", foot=c), I("lusitania_bow")],
"20": [I("lusitania_sea"), D("THE BROOCH", ["pawned 18 November 1908", "murder 21 December 1908"], hi="18 November", circle="murder", foot=c), D("THE BROOCH", ["never belonged to", "Marion Gilchrist"], circle="never", foot=c)],
"21": [B("NO CLUE", "and still the chase"), D("GLASGOW POLICE", ["£200 REWARD", "31 December 1908"], circle="£200"), F+"harbour.mp4", I("lusitania_ny")],
"22": [F+"ellis.mp4", D("TO NEW YORK, JANUARY 1909", ["Arthur Adams · neighbour", "Helen Lambie · maid, 21", "Mary Barrowman · message girl, 14"], foot=c), I("lusitania_1")],
"23": [D("THE MAID'S MAN CHANGES", ["grey overcoat → fawn waterproof", "cloth cap → tweed hat"], hi="fawn waterproof", circle="tweed hat", foot=c), I("hall_east"), F+"emigrants.mp4"],
"24": [F+"ellis2.mp4", D("26 JANUARY 1909 · THE CORRIDOR", ["the witnesses wait outside court", "Slater is led past them", "\"That's the man!\""], hi="That's the man"), I("slater_face")],
"25": [D("JOHN PINCKLEY · U.S. MARSHAL · 1928", ["Slater was handcuffed to him", "the lawyer pointed:", "\"Is that the man?\""], hi="handcuffed", circle="Is that the man?"), I("slater")],
"26": [I("hall_dark"), D("HELEN LAMBIE · NEW YORK", ["\"it is not the face", "I went by, but the walk\""], circle="walk"), D("HELEN LAMBIE · NEW YORK", ["\"I could not tell his face;", "I never saw his face.\""], hi="never saw his face")],
"27": [B("ANALYSIS", "what was left?"), D("THREE WITNESSES", ["Adams · \"resembled\"", "Lambie · a walk", "Barrowman · a glimpse, in the dark"], circle="resembled", foot="our analysis · interpretation"), I("street_wide"), I("slater_face")],
"28": [F+"harbour.mp4", D("6 FEBRUARY 1909", ["Slater consents to return", "to Scotland for trial"], hi="consents", foot=c), I("lusitania_sea")],
"29": [I("argyle_street"), D("THE LINE-UP · 21 FEBRUARY 1909", ["1 prisoner, German accent", "2 railway officials", "9 policemen in plain clothes"], circle="9 policemen", foot=c), I("slater")],
"30": [I("trench"), D("DETECTIVE TRENCH · EVIDENCE", ["\"None of them", "resembled Slater.\""], circle="None"), D("DETECTIVE TRENCH · EVIDENCE", ["\"It might be the fairest way,", "but it is not the practice", "in Glasgow.\""], hi="not the practice")],
"31": [I("street_wide"), D("BEFORE THE LINE-UP", ["his photograph shown to witnesses", "his photograph in the newspapers"], circle="photograph", foot=c), I("house_front"), I("street_lamp")],
"32": [I("hammer_mid"), D("BOUGHT 10 NOVEMBER 1908", ["a card of household tools", "hammer · pliers · screwdriver", "2s. 6d."], circle="hammer", foot=c)],
"33": [I("hammer_head"), I("glaister_wide"), D("BLOODSTAINS FOUND", ["on the hammer · none", "on the waterproof · none"], circle="none", foot=c)],
"34": [I("dining_table"), D("DR JOHN ADAMS · FIRST ON THE SCENE", ["his view of the weapon:", "the leg of a chair"], hi="leg of a chair"), D("LIST OF CROWN WITNESSES", ["Dr John Adams", "not on the list"], circle="not on the list", foot=c), I("hearth")],
"35": [I("court_wide"), I("court_public"), I("slater_face")],
"36": [D("21 DECEMBER · HIS EVENING", ["6.12 p.m. · telegram", "6.30 p.m. · billiard room", "7.00 p.m. · dinner at home"], hi="dinner at home", circle="7.00", foot=c), I("buchanan_street"), D("HIS WITNESSES", ["Andrée Antoine · companion", "Catherine Schmalz · maid"], foot=c), I("court_dock")],
"37": [I("court_dock"), D("THE LORD ADVOCATE · TO THE JURY", ["\"We shall see in the sequel how", "it was that the prisoner came", "to know that she was possessed", "of these jewels\""], hi="We shall see", circle="jewels"), I("court_public")],
"38": [D("THE LORD ADVOCATE'S CLAIM", ["he fled the day his name", "was in the newspapers"], hi="fled", foot=c), D("THE RECORD", ["police first hear of him: 25 Dec", "named in print: after he sailed"], circle="after he sailed", foot=c), I("lusitania_bow")],
"39": [I("court_wide"), D("THE LORD ADVOCATE · TO THE JURY", ["\"That difficulty removed,", "I say without hesitation", "that the man in the dock", "is capable\""], hi="capable", circle="difficulty"), I("slater")],
"40": [I("guthrie"), D("LORD GUTHRIE · CHARGE TO THE JURY", ["\"A man of that kind has not", "the presumption of innocence", "in his favour\""], hi="has not", circle="innocence"), I("guthrie_face")],
"41": [I("guthrie_face"), B("ONLY A FORM", "for this man"), D("THE RULE", ["every accused person", "is presumed innocent"], circle="every", foot="our card"), I("court_public")],
"42": [I("court_wide"), D("6 MAY 1909 · THE VOTE", ["Guilty · 9", "Not proven · 5", "Not guilty · 1"], circle="9", foot=c), D("TWO VOTES", ["9 of 15 · a majority", "7 of 15 · he goes free"], hi="he goes free", foot=c)],
"43": [I("slater_face"), D("THE PRISONER", ["\"I know nothing about the affair.", "You are convicting", "an innocent man.\""], hi="an innocent man"), I("guthrie"), D("SENTENCE", ["Glasgow prison", "Thursday 27 May 1909"], circle="27 May")],
"44": [I("argyle_street"), D("PETITION", ["more than 20,000 signatures"], circle="20,000", foot=c), D("25 MAY 1909", ["death sentence commuted", "penal servitude for life"], hi="for life", foot=c), I("convict_wide")],
"45": [D("THE REWARD", ["Mary Barrowman · £100", "three other witnesses · £100"], circle="£100", foot=c)],
"46": [I("nbt_title"), I("doyle_hat"), I("doyle_book")],
"47": [I("doyle_desk"), I("bedroom_wide"), D("CONAN DOYLE'S QUESTION", ["jewels — or a document?"], circle="document", foot=c), D("THE SCOTTISH OFFICE · 1912", ["steps proposed: none"], hi="none", foot=c)],
"48": [I("trench"), D("JOHN THOMSON TRENCH", ["detective lieutenant, Glasgow", "joined 1893 · King's medallist"], hi="King's medallist", foot=c), I("argyle_street"), I("trench_face")],
"49": [D("BROUGHTY FERRY · 1912", ["five witnesses", "one wrong man"], circle="wrong man", foot=c), I("trench_face"), D("ANTWERP · THE SAME DAY", ["pawned: one waistcoat"], hi="one waistcoat", foot=c)],
"50": [D("TRENCH'S STATEMENT · 1914", ["\"This is the first real clue", "we have got.\"", "— his chief, as Trench recalled"], hi="first real clue"), I("hall_dark"), D("TRENCH'S STATEMENT · 1914", ["the maid had named a man", "she knew as a visitor"], circle="visitor", foot=T3+" (summary)"), I("trench")],
"51": [D("GOVERNMENT PAPER · 1914", ["the name replaced throughout:", "A. B."], circle="A. B."), I("dining_room2"), D("DENIED BY", ["the relative · Helen Lambie", "Trench's superior officers"], hi="superior officers", foot=c)],
"52": [I("buchanan_street"), D("DUNCAN MACBRAYNE · GROCER'S", ["8.15 p.m., 21 December 1908:", "Slater, at his own street door"], hi="at his own street door", circle="8.15"), I("slater")],
"53": [B("ANALYSIS", "never told"), D("WHAT THE JURY NEVER HEARD", ["1 · the first doctor's opinion", "2 · the grocer, 8.15 p.m.", "3 · Agnes Brown: two men", "4 · the name Trench reported"], hi="the grocer", circle="two men", foot="our list · Trial of Oscar Slater, NBT"), I("court_public"), I("court_wide")],
"54": [D("GLASGOW · 14 SEPTEMBER 1914", ["Detective Lieutenant Trench", "dismissed"], circle="dismissed"), I("trench_face"), I("park_dedication")],
"55": [D("EDINBURGH · 17 AUGUST 1915", ["the judge directs the jury", "to acquit"], hi="acquit", foot=c), I("trench"), I("argyle_1920s")],
"56": [I("convict_wide"), D("FEBRUARY 1925", ["a message out of Peterhead", "for Sir Arthur Conan Doyle"], circle="Conan Doyle", foot=c), I("doyle_1914")],
"57": [I("park_title"), I("argyle_1920s"), D("MARY BARROWMAN · NOVEMBER 1927", ["\"very like the man\"", "her evidence, rehearsed", "every day for a fortnight"], hi="very like", circle="rehearsed", foot="as summarised in NBT 1929")],
"58": [D("14 NOVEMBER 1927 · 3 P.M.", ["the gates of Peterhead open"], hi="open", foot=c), I("slater_face"), D("OSCAR SLATER", ["\"I am tired.", "I want rest. I want rest.\""], circle="tired", foot="NBT 1929")],
"59": [I("court_public"), I("doyle_1914"), D("CONAN DOYLE · IN COURT, 1928", ["\"One terrible face stands out", "among all those others.\""], hi="terrible face", foot="NBT 1929"), I("slater_1928_wide")],
"60": [I("hall_east"), D("A SUNDAY NEWSPAPER · 23 OCTOBER 1927", ["a statement, said to be", "Helen Lambie's"], circle="said to be", foot=c), D("HELEN LAMBIE · 1928", ["found in America", "declines to come"], hi="declines", foot=c)],
"61": [D("THE COURT · 20 JULY 1928", ["1 · unreasonable verdict? No", "2 · new facts? No", "3 · evidence withheld? No"], hi="No", foot="our summary · NBT 1929"), I("slater_1928_wide"), I("court_wide")],
"62": [I("guthrie_face"), D("THE COURT · 20 JULY 1928", ["\"misdirections in law\"", "the judgment", "\"should be set aside\""], hi="set aside", circle="misdirections", foot="NBT 1929"), B("SET ASIDE", "after 19 years"), I("guthrie")],
"63": [I("hearth"), D("THE EDITOR'S NOTE · 1929", ["on the back of the chair:", "\"the imprint of a hand —", "possibly bloody\""], hi="imprint of a hand", circle="possibly", foot="NBT 1929"), I("dining_table")],
"64": [B("ANALYSIS", "one last question"), D("DEPTFORD, LONDON · 1905", ["a thumbprint on a cash box", "two brothers convicted"], circle="thumbprint", foot=c), I("dining_east"), D("GLASGOW · 1908", ["the hand on the chair", "not produced at the trial"], hi="not produced", foot=c)],
"65": [D("AFTERWARDS", ["£6,000 · the government's payment", "£1,500 · about the legal bill"], circle="£6,000", foot=c), I("slater_1928_wide"), I("doyle_desk"), I("slater")],
"66": [I("gilchrist_face"), I("trench"), I("street_wide"), T("PRECINCT ARCHIVE", "this case file is closed")],
}
CH = {}
import importlib.util
vdir = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location("ms", f"{vdir}/make_script.py"); ms = importlib.util.module_from_spec(sp); sp.loader.exec_module(ms)
n = 1
for t, bs in ms.C: CH[f"{n:02d}"] = t; n += len(bs)
FOG = {"04", "09", "15", "31"}
beats = []
for b in json.load(open(f"{vdir}/beats.json")):
    i = b["id"]; shots = S[i]
    for v in shots:
        if isinstance(v, str): assert os.path.exists(f"{vdir}/{v}"), (i, v)
        elif v["anim"]["kind"] == "doc":
            a = v["anim"]; txt = a["head"] + " " + " ".join(a["lines"])
            for l in a["lines"] + [a["head"]]:
                if len(l) > 44: print("long line", i, len(l), l)
            for k in ("hi", "circle"):
                if a[k] and not any(a[k] in l for l in a["lines"]): print("mark not in one line", i, k, a[k])
        elif v["anim"]["kind"] == "big" and len(v["anim"]["text"]) > 12: print("big too long", i)
    caps = {v: CAP[os.path.basename(v)[:-4]] for v in shots if isinstance(v, str) and "img" in v}
    caps.update({k: v for k, v in FCAP.items() if k in shots})
    for x in caps.values():
        if len(x) > 66: print("long caption", i, len(x), x)
    first = next((v for v in shots if isinstance(v, str) and "img" in v), I("court_wide"))
    e = {"id": i, "visual": first, "motion": ["in", "left", "out", "right"][int(i) % 4], "fallback": I("court_wide"), "shots": shots, "captions": caps}
    if i in CH and i != "01": e["pause_before"] = 1.4
    if i in FOG: e["fog"] = 0.5
    beats.append(e)
assert len(beats) == len(S)
json.dump({"music_db": -23, "chapters": CH, "beats": beats}, open(f"{vdir}/edit.json", "w"), indent=1, ensure_ascii=False)
print(len(beats), "beats;", sum(isinstance(v, dict) and v["anim"]["kind"] == "doc" for b in beats for v in b["shots"]), "docs;", sum(isinstance(v, str) and "footage" in v for b in beats for v in b["shots"]), "footage;", len({v for b in beats for v in b["shots"] if isinstance(v, str) and "img" in v}), "images", CH)
