"""Parkman-Webster edit plan (v2 live style). Run: python3 videos/parkman/make_edit.py"""
import json, os, importlib.util
I = lambda n: f"assets/img/{n}.jpg"
F = lambda n: f"assets/footage/{n}.mp4"
K = lambda n: f"assets/comp/{n}.mp4"
BM = "our typed transcription · Bemis, Report of the Case, 1850"
CO = "our card · from Bemis, Report of the Case, 1850"
AN = "our analysis · interpretation"
def D(head, lines, hi="", circle="", foot=CO): return {"anim": {"kind": "doc", "head": head, "lines": lines, "hi": hi, "circle": circle, "foot": foot}}
def B(text, sub=""): return {"anim": {"kind": "big", "text": text, "sub": sub}}
def T(text, sub): return {"anim": {"kind": "title", "text": text, "sub": sub}}
BI = " · Boston Illustrated, 1890"; KH = " · King's Handbook, 1881"; MH = " · Memorial History, 1881"; HM = " · Harvard Medical School, 1905"; GL = " · Gleason's Pictorial, 1851"
HE = " · Boston Herald report, 1850"; DM = " · Daily Mail report, 1850"; AW = " · Awful Disclosures, 1849"; BE = " · Bemis, 1850"; LO = " · London report, 1850"
# prefix of the image name -> caption (longest match wins)
P = {"college": "the Medical College, Boston"+BE, "college2": "the Medical College, Boston"+HM, "cell": "Webster's cell"+HE, "colstreet": "the college from the street"+DM, "colyellow": "the Medical College"+AW, "court": "the trial"+DM, "blocks": "the false teeth"+AW, "blocks2": "the false teeth"+HE,
 "jaw_burnt": "fragments from the furnace"+BE, "jaw_bit": "fragments from the furnace"+BE, "jaw_cast": "a block of teeth, and Keep's cast"+BE, "jaw_block": "the block from the furnace"+BE, "jaw_cast2": "the trial plate, and Keep's cast"+BE,
 "labplan": "plan of the laboratory"+HE, "litt": "Ephraim Littlefield"+HE, "web_a": "John W. Webster"+LO, "web_b": "John W. Webster"+HE, "web_c": "John W. Webster"+DM, "web_d": "John W. Webster"+AW, "chest": "the tea chest and the knife"+HE, "chest_knife": "the knives"+HE, "chest_box": "the tea chest"+HE,
 "park": "George Parkman"+HE, "plan1": "plan of the basement"+BE, "plan2": "plan of the lower floor"+BE, "plan3": "plan of the lecture rooms"+BE, "sitemap": "plan of the streets"+BE, "skel": "Wyman's diagram"+HE, "title_j": "Boston Journal report, 1850", "title_k": "Stone's report, 1850", "verdict": "the verdict"+HE,
 "vault": "the lower laboratory"+DM, "lab2": "behind the lecture room"+DM, "harbour": "Boston Harbour"+BI, "river": "by the river, Boston"+BI, "eastboston": "Boston from the water"+BI, "harvard": "Harvard College"+BI, "gore": "Harvard College"+BI, "elm_c": "Cambridge"+BI, "cambridge": "a house in Cambridge"+BI,
 "faneuil": "Faneuil Hall and the market"+BI, "faneuil2": "Faneuil Hall"+GL, "copps": "Copp's Hill Burying Ground"+BI, "pond": "Boston Common"+BI, "statehouse": "the State House"+BI, "statehouse2": "the State House"+KH, "mall": "Boston Common"+BI, "parkst": "Park Street"+BI, "tremont": "Tremont Street"+BI, "beacon": "Beacon Street"+BI, "franklin": "Franklin Street"+BI,
 "hospital": "the Massachusetts General Hospital"+KH, "mgh": "the Massachusetts General Hospital"+HM, "panorama": "Boston"+MH, "water": "Boston"+MH, "courtst": "above Court Street"+MH, "common": "Boston Common"+MH, "oldstate": "the Old State House"+MH, "statest": "State Street"+MH, "map": "a plan of old Boston"+MH,
 "ether": "the first ether operation, painting"+HM, "jackson": "Charles T. Jackson"+HM, "morton": "William T. G. Morton"+HM, "jbigelow": "Jacob Bigelow"+HM, "hbigelow": "Henry J. Bigelow, later"+HM, "holmes": "Oliver Wendell Holmes, later"+HM, "wyman": "Jeffries Wyman"+HM,
 "church": "Park Street Church"+BI, "city": "Boston from the harbour"+GL, "police": "a Boston crowd"+GL, "courthouse": "the Court House, Boston"+GL, "crowd": "a crowd on Boston Common"+GL, "carriage": "a carriage"+GL, "ball": "a grand entertainment"+GL, "dusk": "Massachusetts by night"+GL, "steamer": "a steamer"+GL}
def cap(n):
    k = max((p for p in P if n == p or n.startswith(p + "_") or (n.startswith(p) and p in ("common",))), key=len, default=None); assert k, n; return P[k]
FCAP = {F("horse_cab"): "a horse and carriage, 1897 · illustrative · Library of Congress", F("steamer"): "a steamship, 1897 · illustrative · Library of Congress", F("sea"): "on the water, 1897 · illustrative · Library of Congress", F("ice"): "cutting ice, 1902 · illustrative · Library of Congress", F("crowd"): "a crowd, 1901 · illustrative · Library of Congress", F("train"): "a railway, 1897 · illustrative · Library of Congress"}
S = {
"01": [I("dusk_w"), I("blocks_w"), I("jaw_cast_w"), I("jaw_block"), D("NOVEMBER 1846", ["one block has cracked", "begin again"], hi="cracked")],
"02": [I("college_w"), I("colyellow_door"), I("park_top_w"), D("THE CUSTOMER'S TERMS", ["ready for the ceremony", "\"or not at all\""], circle="not at all"), I("college_door")],
"03": [I("jaw_bit"), I("jaw_burnt_w"), I("vault_stove"), D("THREE YEARS LATER", ["the same teeth", "the same building"], hi="the same building"), I("colstreet_smoke")],
"04": [I("park"), I("web_a_eyes"), I("litt_eyes"), B("BY HIS TEETH"), T("PRECINCT ARCHIVE", "the Parkman murder · Boston, 1849")],
"05": [I("park"), I("park_hat"), D("DR GEORGE PARKMAN", ["landlord · money-lender", "about half a million dollars"], hi="half a million"), I("beacon_w"), I("park_legs")],
"06": [I("park_chin"), I("tremont_cabs"), D("MRS HATCH, ON OATH", ["\"I told my sister that I", "had met Chin, in the street\""], circle="Chin", foot=BM), I("parkst_near")],
"07": [I("map_mid"), I("franklin_w"), D("A CREDITOR", ["patient with the honest", "exact with everybody"], hi="exact"), I("park_face_f")],
"08": [I("sitemap_col"), I("faneuil_market"), D("PAUL HOLLAND'S SHOP · 23 NOV", ["sugar · six pounds of butter", "one lettuce"], circle="one lettuce"), I("statest_cart")],
"09": [I("franklin_far"), I("park_mid"), D("THE LAST ORDINARY WORDS", ["\"We cannot find fault with", "such weather as this\""], hi="such weather", foot=BM), I("river_road"), I("college_wing")],
"10": [I("web_a_f"), I("harvard_w"), F("horse_cab"), I("cambridge_door"), D("PROFESSOR WEBSTER", ["Harvard · $1,200 a year"], circle="$1,200")],
"11": [I("web_b_f"), D("OWED TO DR PARKMAN", ["1842 · $400", "1847 · $2,432"], circle="$2,432"), I("cambridge_house_w"), D("SECURITY", ["all his property,", "down to the furniture"], hi="all his property")],
"12": [I("lab2_shelves"), I("beacon_near"), D("FOR SALE", ["one cabinet of minerals", "already mortgaged"], hi="already mortgaged"), I("web_c_f")],
"13": [I("parkst_w"), D("ROBERT G. SHAW", ["paid $1,200 for the stones", "Parkman's brother-in-law"], hi="brother-in-law"), K("pair"), I("mall_men")],
"14": [I("park_chin"), I("plan3_top"), D("A MESSAGE FOR DR WEBSTER", ["\"a dishonorable", "and dishonest man\""], hi="dishonest", foot=BM), I("statest_w")],
"15": [I("lab2_bench"), I("park_top_w"), D("MONDAY 19 NOVEMBER", ["\"Something must be", "accomplished to-morrow.\""], hi="must be", foot=BM), I("web_a_eyes"), I("lab2_steps")],
"16": [I("elm_c_w"), D("FRIDAY 23 NOVEMBER 1849", ["the appointment", "half past one"], circle="half past one"), K("route"), I("park_legs"), I("colstreet_man")],
"17": [I("dusk_sky"), I("cambridge_house_w"), D("THE NEIGHBOURS, ON OATH", ["\"cheerful, and perfectly", "self-possessed\""], hi="cheerful", foot=BM), I("web_b_eyes")],
"18": [I("oldstate_w"), F("sea"), D("REWARD", ["$3,000"], circle="$3,000"), I("harbour_ship"), I("courtst_w")],
"19": [I("statehouse_w"), I("web_d_f"), D("WEBSTER'S STORY", ["he paid Parkman $483.64", "who ran up the steps", "two at a time"], hi="$483.64"), I("plan3_low")],
"20": [B("ANALYSIS", "a clever story"), I("water_near"), I("web_c_f"), D("WHAT THE FAMILY NOTICED", ["he was quick · and stiff", "he did not ask for hope"], hi="did not ask", foot=AN), I("panorama_far")],
"21": [I("police_w"), D("TO THE CITY MARSHAL", ["\"You will find Dr. Parkman", "Murdered on brooklyn heights\""], hi="Murdered", foot=BM), F("steamer"), D("THE SECOND LETTER", ["\"Probably, his body was cut", "up ... CIVIS\""], circle="CIVIS", foot=BM), I("eastboston")],
"22": [I("police_men"), D("WHO WROTE THEM?", ["the expert · Webster, all", "Webster · only one of them"], hi="only one"), I("web_b_f"), D("THE CIVIS LETTER", ["postmarked 30 November"], circle="30 November", foot=AN)],
"23": [I("litt_f"), I("plan2_low"), D("EPHRAIM LITTLEFIELD", ["janitor · seven years", "he lived in the building"], hi="lived in"), I("college2")],
"24": [I("colstreet_w"), I("tremont_w"), D("WHAT PEOPLE SAID", ["\"He will be found there, if", "ever found anywhere.\""], hi="found there", foot=BM), I("litt_eyes")],
"25": [I("lab2_w"), I("plan2_lab"), D("THANKSGIVING", ["one turkey", "his first gift in 7 years"], circle="first gift"), I("web_a_face_f")],
"26": [I("labplan_w"), D("UNDER THE DOOR", ["\"I could see him as high", "up as his knees\""], hi="his knees", foot=BM), I("labplan_furnace"), I("litt_face_f")],
"27": [I("vault_stove"), D("THE WALL BY THE STAIRS", ["\"so hot, that I could hardly", "bear it there\""], hi="so hot", foot=BM), I("college_wing"), I("vault_steps")],
"28": [I("vault_w"), D("BEHIND THE LOCKED DOORS", ["water · two thirds gone", "kindling · nearly gone", "wet spots · acid"], circle="acid"), I("lab2_shelves"), I("litt_f")],
"29": [I("plan1_top"), I("vault_box"), D("NOT SEARCHED", ["the vault below", "Webster had the only key"], circle="only key"), I("web_d_f")],
"30": [I("commonwinter_w"), I("litt_eyes"), D("THANKSGIVING DAY", ["a hatchet · a chisel", "two layers of brick · of five"], hi="of five"), I("plan1_low")],
"31": [I("ball_w"), D("LITTLEFIELD, ON OATH", ["twenty dances", "\"I danced eighteen\""], circle="eighteen", foot=BM), I("ball_floor"), I("litt_f")],
"32": [I("web_c_f"), D("FRIDAY, AT BREAKFAST", ["\"Is there any more news?\""], hi="more news", foot=BM), F("horse_cab"), I("litt_face_f")],
"33": [I("hbigelow_f"), D("DR HENRY BIGELOW", ["\"Go ahead with it.\""], hi="Go ahead", foot=BM), I("college_door"), D("DR J. B. S. JACKSON", ["\"go through that wall,", "before you sleep\""], hi="before you sleep", foot=BM)],
"34": [I("sitemap_w"), D("AT THE FOUNDRY", ["a crowbar, for a water pipe", "\"I guess you do.\""], circle="I guess you do", foot=BM), I("plan2_low"), D("THE SIGNAL", ["four knocks", "Webster is coming"], hi="four knocks")],
"35": [B("FOUR KNOCKS"), I("colyellow_door"), I("vault_steps"), I("web_a_eyes"), I("colstreet_man")],
"36": [I("plan1_low"), I("vault_w"), I("litt_eyes"), D("WHAT HE TOLD THE COURT", ["\"I knew that it was no", "place for these things.\""], hi="no", foot=BM), I("plan1_top")],
"37": [I("carriage_w"), I("river_w"), D("FRIDAY EVENING", ["\"once more to search", "your rooms\""], hi="once more"), I("web_b_f"), I("cell_wall")],
"38": [I("web_a_face_f"), D("WEBSTER TO THE OFFICER", ["\"Did they find the whole", "of the body?\""], hi="the whole", foot=BM), I("cell_w"), B("THE WHOLE")],
"39": [I("cell_table"), D("AFTER A SILENCE", ["\"That villain!", "I am a ruined man!\""], hi="ruined man", foot=BM), I("web_c_f"), D("FROM HIS CONFESSION", ["\"a dose of strychnine\""], circle="strychnine", foot=BM)],
"40": [I("chest_w"), I("chest_box"), I("vault_box"), D("NOT FOUND", ["the head · the hands"], hi="the head"), I("chest_knife")],
"41": [B("ANALYSIS", "where they were"), I("college_w"), D("A MEDICAL COLLEGE", ["bodies were part of the work", "whose was this one?"], hi="whose", foot=AN), I("plan2_lab")],
"42": [I("wyman_f"), D("THE BLOOD VESSELS", ["preserving fluid · none"], circle="none"), I("skel_w"), I("wyman_eyes"), I("skel_low")],
"43": [I("skel_top"), I("jaw_burnt_w"), D("IN THE CINDERS", ["porcelain", "with a trace of gold"], hi="porcelain"), I("jaw_bit"), I("blocks2_w")],
"44": [I("courthouse_w"), I("faneuil2_w"), I("court_backs"), D("COMMONWEALTH v. WEBSTER", ["19 March 1850", "witness · Dr Nathan Keep"], hi="Nathan Keep")],
"45": [I("jaw_cast_w"), D("WRITTEN ON THE PLASTER", ["\"Dr. Parkman, Oct., 1846\""], circle="Oct., 1846", foot=BM), I("park_chin"), I("jaw_cast2_w")],
"46": [I("blocks_w"), D("\"NOT ROOM FOR HIS TONGUE\"", ["ground away on the inside", "with a wheel the size", "of a cent"], hi="ground away"), I("jaw_block"), I("court_bench")],
"47": [K("match"), I("jaw_cast_w"), I("court_w"), D("TWO WEEKS BEFORE", ["ten at night", "a broken spring"], hi="broken spring"), I("park_face_f")],
"48": [I("court_backs"), D("DR KEEP", ["\"Dr. Parkman is gone: we", "shall see him no more.\""], hi="no more", foot=BM), I("park"), D("THE REPORTER'S NOTE", ["\"The prisoner exhibited no", "signs of emotion.\""], hi="no", foot=BM)],
"49": [B("ANALYSIS", "what fire does"), I("blocks2_w"), D("WORN PORCELAIN, IN A FIRE", ["heated fast · it bursts", "warmed slowly · it lasts"], hi="warmed slowly", foot=AN), I("vault_stove"), I("jaw_block")],
"50": [I("morton_f"), I("ether_w"), D("OCTOBER 1846", ["ether · a painless operation", "and a mould for Dr Parkman"], hi="ether"), I("mgh_w"), I("ether_men")],
"51": [I("morton_eyes"), D("DR MORTON", ["\"I see no particular marks", "about these teeth\""], hi="no", foot=BM), I("jaw_cast2_w"), D("A REJECT OF HIS OWN", ["\"fits as perfectly as", "I could make it\""], hi="perfectly", foot=BM)],
"52": [I("court_bench"), I("morton_f"), D("THE NEXT QUESTION", ["a complete set, for another?", "\"once, in a thousand times\""], hi="a thousand", foot=BM), K("ladder")],
"53": [B("ANALYSIS", "how many points agree?"), K("ladder"), I("blocks_right"), D("THREE MORE DENTISTS", ["a man knows his own work"], hi="his own work"), I("jaw_cast_w")],
"54": [I("tremont_w"), D("SEEN ALIVE, THEY SAID", ["1.50 · Cambridge Street", "3.00 · Court Street", "3.20 · Washington Street"], hi="3.20"), I("park_top_w"), I("courtst_w"), I("statest_cart")],
"55": [B("ANALYSIS", "a face, or a jaw?"), I("park_mid"), I("crowd_w"), D("A MAN WHO LOOKED LIKE HIM", ["the judges · \"too remote\""], circle="too remote", foot=AN), I("blocks_w")],
"56": [I("courthouse_w"), I("court_w"), D("CHIEF JUSTICE SHAW", ["not absolute certainty"], hi="absolute"), B("REASONABLE", "doubt")],
"57": [I("title_k_w"), D("THE CHARGE TO THE JURY", ["\"It is not mere possible", "doubt\""], hi="possible", foot=BM), I("court_bench"), D("THE TEST", ["\"an abiding conviction, to", "a moral certainty\""], hi="abiding conviction", foot=BM), I("statehouse2_w")],
"58": [I("web_b_f"), K("four"), D("TO THE WRITER OF ONE LETTER", ["\"Civis\" · come forward"], circle="Civis"), I("court_backs")],
"59": [I("title_j_w"), D("SATURDAY NIGHT", ["Parkman's body? 12 hands", "by Webster's hand? 12 hands"], hi="by Webster's hand"), I("court_w"), I("web_a_eyes")],
"60": [D("A JUROR, WHO KNEW HIM", ["\"Can't we stop here?\""], hi="stop here", foot=BM), I("court_bench"), I("verdict_w"), I("web_c_f"), B("GUILTY")],
"61": [I("cell_w"), I("statehouse_w"), D("THREE PAPERS", ["April · \"entire innocence\"", "July · a confession"], hi="a confession"), I("cell_table")],
"62": [I("plan3_top"), I("park_chin"), D("WHAT PARKMAN SAID", ["\"I got you into your office,", "now I will get you out of it\""], hi="get you out", foot=BM), I("web_a_face_f"), B("ONE BLOW")],
"63": [D("THE WEAPON", ["a stump of grape vine", "two feet long"], circle="grape vine"), I("lab2_steps"), I("vault_w"), D("WEBSTER", ["\"It never occurred to me to", "go out and declare what", "had been done\""], hi="never occurred", foot=BM)],
"64": [B("ANALYSIS", "is it true?"), I("web_d_f"), D("CAN BE CHECKED", ["the fire · the knife · the keys"], hi="the knife", foot=AN), D("RESTS ON HIS WORD", ["the quarrel · one blow", "no plan"], hi="no plan", foot=AN), I("cell_wall")],
"65": [I("beacon_near"), I("web_b_eyes"), D("GOVERNOR BRIGGS", ["no provocation with words", "will justify a mortal blow"], hi="mortal blow"), I("statehouse2_w")],
"66": [I("cell_w"), D("THE SHERIFF'S RETURN", ["30 August 1850", "twenty minutes to ten"], hi="30 August"), I("copps_w"), I("mall_w"), I("copps_wall")],
"67": [F("train"), I("city_w"), D("CHARLES DICKENS IN BOSTON", ["reportedly asked to see", "the room"], circle="the room", foot="our card · as later accounts tell it"), I("colyellow_w")],
"68": [I("jaw_cast2_w"), D("A NAME, GIVEN BACK", ["a record somebody kept", "a shape that fits no other"], hi="a record", foot=AN), I("blocks2_w"), F("sea"), I("jaw_cast_w")],
"69": [I("college2"), I("holmes_f"), D("THE OPENING, NOVEMBER 1846", ["he did not make a speech", "he bowed"], circle="he bowed"), I("plan3_low"), I("college_w")],
"70": [I("park_top_w"), I("hospital_w"), I("pond_w"), I("river_walk"), I("park"), T("PRECINCT ARCHIVE", "this case file is closed")],
}
FB = {F("ice"): I("pond_w"), F("horse_cab"): I("carriage_w"), F("steamer"): I("steamer_w"), F("sea"): I("harbour_ship"), F("crowd"): I("crowd_w"), F("train"): I("dusk_w")}
vdir = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location("ms", f"{vdir}/make_script.py"); ms = importlib.util.module_from_spec(sp); sp.loader.exec_module(ms)
for k, sh in S.items(): S[k] = [FB[v] if isinstance(v, str) and v in FB and not os.path.exists(f"{vdir}/{v}") else v for v in sh]
CH = {}; n = 1
for t, bs in ms.C: CH[f"{n:02d}"] = t; n += len(bs)
FOG = {"01", "17", "37"}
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
    for x in caps.values():
        if len(x) > 66: print("long caption", i, len(x), x)
    first = next((v for v in shots if isinstance(v, str) and "/img/" in v), I("dusk_w"))
    e = {"id": i, "visual": first, "motion": ["in", "left", "out", "right"][int(i) % 4], "fallback": I("dusk_w"), "shots": shots, "captions": caps}
    if i in CH and i != "01": e["pause_before"] = 1.4
    if i in FOG: e["fog"] = 0.5
    beats.append(e)
assert len(beats) == len(S), (len(beats), len(S))
json.dump({"music_db": -23, "chapters": CH, "beats": beats}, open(f"{vdir}/edit.json", "w"), indent=1, ensure_ascii=False)
print(len(beats), "beats;", sum(len(b["shots"]) for b in beats), "shots;", sum(isinstance(v, dict) and v["anim"]["kind"] == "doc" for b in beats for v in b["shots"]), "docs;", sum(isinstance(v, str) and "footage" in v for b in beats for v in b["shots"]), "footage;", len({v for v in used if "/img/" in v}), "images", [k for k, v in used.items() if v > 4])
