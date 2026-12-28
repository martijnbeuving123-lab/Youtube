"""Gillette edit plan (v2 live style). Run: python3 videos/gillette/make_edit.py"""
import json, os, importlib.util
I = lambda n: f"assets/img/{n}.jpg"
F = lambda n: f"assets/footage/{n}.mp4"
K = lambda n: f"assets/comp/{n}.mp4"
CO = "our card · from The Sun, New York, 1906"; AN = "our analysis · interpretation"; LE = "our typed transcription · letters read to the jury, 1906"; SU = "our typed transcription · The Sun, 1906"
def D(head, lines, hi="", circle="", foot=CO): return {"anim": {"kind": "doc", "head": head, "lines": lines, "hi": hi, "circle": circle, "foot": foot}}
def B(text, sub=""): return {"anim": {"kind": "big", "text": text, "sub": sub}}
def T(text, sub): return {"anim": {"kind": "title", "text": text, "sub": sub}}
LC = " · Library of Congress"; EW = " · The Evening World, 1906"; SN = " · The Sun, 1906"
P = {"hotel": "the Glenmore, Big Moose Lake, 1911"+LC, "glen2": "the Glenmore, Big Moose Lake, 1911"+LC, "steamer": "Big Moose Lake, 1911"+LC, "boathouse": "the boathouse, Big Moose Lake, 1911"+LC, "lake_dock": "Big Moose Lake, 1911"+LC, "lake_trees": "Big Moose Lake, 1911"+LC, "launch": "Big Moose Lake, 1911"+LC, "lake_hill": "Big Moose Lake, 1911"+LC, "shore": "Big Moose Lake, 1911"+LC, "lodge": "Lake View Lodge, Big Moose, 1911"+LC, "woods_lake": "Big Moose Lake, 1911"+LC,
 "fourthlake": "Fourth Lake, Fulton Chain, about 1904"+LC, "eaglebay": "Eagle Bay, Fulton Chain, about 1903"+LC, "island": "Fourth Lake, about 1906"+LC, "raq": "Raquette Lake, Adirondacks · illustrative"+LC, "antlers": "Raquette Lake, Adirondacks · illustrative"+LC, "camp": "Raquette Lake, Adirondacks · illustrative"+LC, "lily": "a lily pond, about 1902 · illustrative"+LC, "nehasac": "an Adirondack steamer · illustrative"+LC, "panther": "a boat landing · illustrative"+LC,
 "station": "Saranac Lake station, about 1909 · illustrative"+LC, "clearwater": "a Fulton Chain steamer, 1913"+LC, "train": "an Adirondack railway, 1911 · illustrative"+LC, "syr": "a New York Central train, 1905 · illustrative"+LC, "herk": "Herkimer, New York, 1905 · illustrative"+LC, "jail": "Herkimer jail, where he was held"+LC, "salina": "Syracuse, New York, 1905 · illustrative"+LC, "utica": "a hotel in Utica, later · illustrative"+LC, "lobby": "a hotel lobby in Utica, later · illustrative"+LC, "oberlin": "Oberlin College, 1906 · illustrative"+LC, "hughes": "Governor Charles Evans Hughes speaking, 1908"+LC, "chair": "the electric chair, Auburn prison, 1908"+LC,
 "case": "a suitcase, 1909 · illustrative"+LC, "litho": "advertising print, 1887 · illustrative"+LC, "lilies": "water lilies, 1886 · illustrative · P. H. Emerson", "path": "an Adirondack hotel path · illustrative"+LC, "smith": "an Adirondack lake · illustrative"+LC, "chester": "Chester Gillette · Wikimedia Commons", "grace": "Grace Brown · Wikimedia Commons"}
KC = {"court": "sketched in court, November 1906 · The Evening World", "gill": "Chester Gillette, sketched in court · The Evening World, 1906", "ew": "The Evening World, New York, 1906", "pair": "newspaper portraits, December 1906", "letters": "the letters, printed across America, December 1906", "racket_paper": "the racket, as drawn in The Evening World, 1 December 1906", "boat": "the boat, as drawn in The Evening World, 1 December 1906", "grace_ew": "Grace Brown · The Evening World, 1906", "n_premed": "The Evening World, 1 December 1906", "n_trust": "her letter, 21 June 1906 · newspaper printing", "n_happy": "her letter, June 1906 · newspaper printing", "n_busi": "her letter, 23 June 1906 · newspaper printing", "n_goodby": "her last letter, Thursday 5 July 1906 · this paper prints July 6", "n_dead": "her last letter, 5 July 1906 · newspaper printing", "n_nolegal": "Daily Kennebec Journal, 31 March 1908", "n_nomistake": "Daily Kennebec Journal, 31 March 1908", "n_": "The Sun, New York, 1906"}
FC = {"canoe": "on the water, 1904 · illustrative"+LC, "canoes": "on the water, 1904 · illustrative"+LC, "factory": "factory girls, 1904 · illustrative"+LC, "factory2": "factory girls, 1904 · illustrative"+LC, "mailtrain": "a mail train, 1903 · illustrative"+LC}
def best(d, n):
    k = max((p for p in d if n.startswith(p)), key=len, default=None); assert k, n; return d[k]
def cap(v):
    n = os.path.basename(v)[:-4]
    return best(P, n) if "/img/" in v else "period suitcase and racket, cover not shown · combined photos · illustrative · Library of Congress" if n == "d_object" else None if n.startswith("d_") else best(KC, n) if "/comp/" in v else FC[n]
S = {
"01": [K("boat_up"), I("grace_f"), I("case_real"), I("chester_f"), B("DRY")],
"02": [D("WHAT STAYED DRY", ["collars · dry", "white socks · dry", "camera · dry"], hi="white socks"), K("d_object"), K("racket_paper")],
"03": [I("grace_full"), I("hotel_w"), K("n_hatrack"), B("WHY DRY?")],
"04": [I("lake_dock"), I("chester_eyes"), I("steamer_dock"), T("PRECINCT ARCHIVE", "Grace Brown and Chester Gillette · Big Moose Lake, 1906")],
"05": [F("factory"), I("grace_eyes"), I("herkmill_w"), K("n_billy")],
"06": [I("chester_full"), I("oberlin_w"), I("train_eng"), D("THE OWNER'S NEPHEW", ["California · Hawaii · Ohio", "brakeman · factory hand", "$10 a week"], circle="$10 a week")],
"07": [F("factory2"), D("WHAT THE FACTORY SAW", ["always at her desk", "seldom with her outside"], hi="seldom"), I("salina_w"), K("grace_ew")],
"08": [I("oberlin_crowd"), I("lobby_w"), D("HIS CHARACTER WITNESSES", ["his character · of the best", "Billy Brown? · never knew"], hi="never knew"), K("court_crowd")],
"09": [I("grace_f"), I("raq_w"), D("MAY 1906", ["they both knew", "he said he would come for her"], hi="both knew"), I("train3_w")],
"10": [K("letters_head"), K("letters_page"), I("raq2_w"), D("SHE SIGNED THEM", ["The Kid"], circle="The Kid", foot=LE)],
"11": [K("n_trust"), I("camp_w"), K("n_happy")],
"12": [I("panther_boats"), D("HER LITTLE SISTER, DAISIES", ["\"I told her I guessed my", "fortune was pretty well", "told now.\""], hi="pretty well", foot=LE), I("lily_water")],
"13": [K("n_busi"), F("canoes"), I("grace_full"), D("THE FOURTH OF JULY", ["she · alone at the farm", "he · at a lake, with company"], hi="alone")],
"14": [K("n_goodby"), I("raq3_w"), D("5 JULY 1906", ["\"I know I shall never see", "any of them again.\""], hi="never see", foot=LE), K("letters_page")],
"15": [K("pair_ew"), I("station_w"), D("SHE PACKED", ["one small iron trunk", "for a wedding, said Ward"], circle="for a wedding")],
"16": [F("mailtrain"), I("train_w"), D("HE WAITED DOWN THE LINE", ["one hotel · a false name", "he boarded a moving train"], hi="a false name"), I("chester_eyes")],
"17": [I("train2_w"), I("syr_w"), D("ON THE SAME TRAIN", ["Chester · with two friends", "Grace · by herself"], circle="by herself"), I("grace_lace")],
"18": [I("utica_w"), I("lobby_w"), D("ONE BAG OF WASHING", ["send it on, to the mountains", "for: Chester Gillette"], circle="Chester Gillette")],
"19": [I("smith_w"), K("n_eat"), I("path_w"), I("grace_eyes")],
"20": [I("train3_w"), D("A CARD TO HIS COUSIN", ["please send money", "so I can get it by Friday"], circle="by Friday"), I("train2_w")],
"21": [I("hotel_road"), K("n_anyold"), I("chester_f")],
"22": [I("hotel_crowd"), K("n_tonight"), B("FOR US")],
"23": [I("hotel_w"), K("n_register"), K("d_route"), D("ON HIS SUITCASE", ["C. E. G."], circle="C. E. G.")],
"24": [I("glen2_lawn"), K("n_lovely"), I("grace_f")],
"25": [I("glen2_w"), K("n_hatrack"), I("hotel_porch")],
"26": [K("d_luggage"), K("n_racket"), K("d_object")],
"27": [I("boathouse"), I("lake_dock"), F("canoe"), I("shore")],
"28": [I("lodge_w"), I("camp_boats"), I("lilies_oars"), D("TWENTY MINUTES TO SIX", ["a couple rows past", "\"deep in conversation\""], hi="deep in")],
"29": [I("lake_hill"), K("n_sharp"), I("woods_lake"), B("A CRY")],
"30": [K("n_cry"), I("lake_trees"), D("MRS CAREY, ON OATH", ["\"I listened, but I could", "not hear it again.\""], hi="not hear it", foot=SU), I("raq2_w")],
"31": [I("lodge_woods"), D("THE STRANGER", ["a black slouch hat", "a suitcase · a camera", "in a hurry"], hi="a suitcase"), I("path_w"), I("chester_eyes")],
"32": [I("clearwater_w"), I("eaglebay_w"), D("THE ARROWHEAD INN", ["Chester Gillette", "Cortland"], circle="Chester Gillette"), I("nehasac_w")],
"33": [I("steamer_dock"), K("boat_up"), D("ON THE WATER", ["one boat, upside down", "her jacket · his straw hat", "no lining in the hat"], hi="no lining"), I("woods_lake")],
"34": [I("launch"), I("raq_w"), D("TWO SETS OF INITIALS", ["Carl Graham", "Chester Gillette"], hi="Chester Gillette"), I("grace_full")],
"35": [I("fourthlake_w"), I("eaglebay_hotel"), I("clearwater_deck"), D("CUT INTO THE ROCK", ["his initials", "two days after"], circle="two days after"), I("raqlake")],
"36": [K("n_laundry"), I("nehasac_boat"), K("n_arrest")],
"37": [I("chester_f"), D("HOW DID IT TURN OVER?", ["1 · to fix my hat", "2 · to reach a pond lily", "3 · to go and talk to her"]), I("lilies_oars")],
"38": [K("n_afraid"), K("gill_draw"), D("NO SIGN OF WATER", ["the case · the collars", "the socks"], hi="the socks"), I("case_real")],
"39": [I("antlers_w"), D("HIS ANSWER", ["lunch on the bank", "at three o'clock", "and left it there"], circle="three o'clock"), I("smith_w"), B("TRUE?")],
"40": [K("racket_paper"), I("lily_water"), D("WHERE IS THE RACKET?", ["he supposed it was", "floating in the lake"], hi="floating"), I("chester_full")],
"41": [I("jail_w"), K("n_reward"), I("jail_door"), I("path_w")],
"42": [I("lodge_woods"), K("n_log"), I("litho_racket"), D("THE RACKET", ["strings · broken", "frame · a fine crack"], hi="a fine crack")],
"43": [B("ANALYSIS", "what does it prove?"), D("THREE WEEKS OUTDOORS", ["rain can break the strings", "who hid it, and why?"], hi="hid it", foot=AN), I("raq3_w")],
"44": [I("herk_w"), K("court_w"), K("court_boat"), I("herkbr_w")],
"45": [K("court_ward"), K("letters_page"), K("court_family"), I("grace_f")],
"46": [K("court_judge"), D("FIVE DOCTORS, ON OATH", ["struck before she entered", "the water"], hi="before"), K("court_boat"), K("court_crowd")],
"47": [K("court_gill"), D("THE DEFENCE", ["signs of drowning, too", "the edge of the boat?", "a \"distorted\" record"], hi="signs of drowning"), I("herkmill_w")],
"48": [K("court_w"), D("STILL ON THE TABLE", ["one dry suitcase"], circle="dry"), I("case_near"), I("lake_dock")],
"49": [K("n_story"), K("gill_seat"), K("gill_three")],
"50": [I("lily_w"), K("n_end"), I("grace_eyes"), K("boat_q")],
"51": [K("gill_draw"), D("THE REPORTER", ["as if a child's blockhouse", "had fallen over"], hi="blockhouse"), K("ew_never")],
"52": [D("CROSS-EXAMINATION", ["\"Did you dive for her?\"", "\"No.\""], circle="No.", foot=SU), I("smith_w"), K("n_ashore"), I("antlers_w")],
"53": [I("lodge_woods"), K("n_expensive"), I("case_real"), D("THROUGH THE WOODS", ["he kept · the heavy cameras", "he hid · the light racket"], hi="the light racket")],
"54": [K("n_register"), K("n_carl"), I("chester_eyes")],
"55": [F("factory"), I("grace_full"), D("IN HER OWN WORDS", ["\"I wish I could die.\""], hi="could die", foot=LE), K("court_family")],
"56": [I("camp_w"), D("HIS STORY", ["suitcase on the shore", "since the middle of the day"], hi="middle of the day"), K("n_web2"), I("steamer_dock")],
"57": [I("raqlake"), K("n_boys"), I("camp_boats"), K("n_520")],
"58": [B("5.20 P.M.", "the suitcase is in the boat"), I("lilies_oars"), I("shore"), I("lake_hill")],
"59": [K("court_judge"), D("BARRETT, RECALLED", ["\"Hello, Chester.", "Don't you know me?\""], hi="know me", foot=SU), I("chester_f"), K("n_boys")],
"60": [K("d_time"), I("woods_lake")],
"61": [I("case_near"), D("WHY WAS IT DRY?", ["it was already on the shore"], hi="already", foot=AN), I("lake_trees"), K("pair_ew")],
"62": [K("racket_paper"), I("litho_racket"), K("n_premed")],
"63": [K("court_ward"), K("n_wardracket"), I("raq2_w")],
"64": [K("d_object"), K("n_racket"), D("NOT ABOUT TENNIS", ["the racket · on the suitcase", "the suitcase · in the boat", "all he had brought"], hi="all he had brought", foot=AN), I("hotel_road")],
"65": [I("hotel_porch"), D("TWO PEOPLE, TWO PLANS", ["she · \"come for us tonight\"", "he · money, by Friday"], hi="by Friday", foot=AN), I("eaglebay_w"), I("grace_eyes")],
"66": [K("n_eleven"), I("jail_door"), K("d_ballots")],
"67": [K("n_guilty"), I("salina_w"), D("MRS GILLETTE, OF DENVER", ["wrote for two newspapers", "to pay for the train"], hi="to pay"), K("ew_innocent")],
"68": [K("ew_chair"), I("hughes_w"), D("PEOPLE v. GILLETTE", ["18 February 1908", "conviction upheld"], hi="upheld", foot="our card · 191 New York Reports 107"), I("hughes_hats")],
"69": [I("chair_w"), I("chair_near"), K("n_nomistake"), K("n_nolegal")],
"70": [I("jail_w"), D("HIS MOTHER'S STATEMENT", ["\"A full account will", "never be given out.\""], hi="never", foot="our typed transcription · Birmingham Age-Herald, 1908"), I("island_w")],
"71": [D("AN AMERICAN TRAGEDY", ["novel · 1925", "film · 1931", "A Place in the Sun · 1951"], hi="A Place in the Sun", foot="our card"), I("fourthlake_w"), K("boat_up"), F("canoes")],
"72": [I("grace_f"), I("raq3_w"), K("n_goodby"), I("hotel_w")],
"73": [K("court_w"), I("case_real"), D("WOULD YOU CONVICT?", ["one dry suitcase", "eleven to one"], hi="one dry suitcase", foot="our card"), I("lake_dock")],
"74": [I("lake_hill"), T("PRECINCT ARCHIVE", "this case file is closed"), I("grace_eyes")],
}
vdir = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location("ms", f"{vdir}/make_script.py"); ms = importlib.util.module_from_spec(sp); sp.loader.exec_module(ms)
CH = {}; n = 1
for t, bs in ms.C: CH[f"{n:02d}"] = t; n += len(bs)
FOG = {"01", "29", "31"}; beats = []; last = {}; docs = 0
for k, b in enumerate(json.load(open(f"{vdir}/beats.json"))):
    i = b["id"]; shots = S[i]
    for v in shots:
        if isinstance(v, str):
            if not os.path.exists(f"{vdir}/{v}"): print("MISSING", i, v)
            if v in last and k-last[v] < 9: print("repeat", i, v, "after", k-last[v])
            last[v] = k
        elif v["anim"]["kind"] == "doc":
            docs += 1; a = v["anim"]
            for l in a["lines"]+[a["head"]]:
                if len(l) > 32: print("long line", i, len(l), l)
            for q in ("hi", "circle"):
                if a[q] and sum(l.count(a[q]) for l in [a["head"]]+a["lines"]) != 1: print("mark count", i, q, a[q])
        elif v["anim"]["kind"] == "big" and len(v["anim"]["text"]) > 12: print("big too long", i)
    caps = {v: cap(v) for v in shots if isinstance(v, str) and cap(v) and (i, v) != ("04", I("steamer_dock"))}
    fb = next((v for v in shots if isinstance(v, str)), I("lake_hill")); o = {"id": i, "visual": fb, "motion": ["in", "left", "out", "right"][k % 4], "fallback": I("lake_hill"), "shots": shots, "captions": caps}
    if i in FOG: o["fog"] = .5
    if i in CH and i != "01": o["pause_before"] = 1.4
    beats.append(o)
json.dump({"music_db": -23, "chapters": CH, "cta": [{"beat": "04", "at": 7.6}], "beats": beats}, open(f"{vdir}/edit.json", "w"), indent=1, ensure_ascii=False)
print(len(beats), "beats", docs, "docs", len({v for s in S.values() for v in s if isinstance(v, str)}), "different pictures and clips")
