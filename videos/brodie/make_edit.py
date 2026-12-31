"""Deacon Brodie edit plan (v2 live style). Run: python3 videos/brodie/make_edit.py"""
import json, os, importlib.util
I = lambda n: f"assets/img/{n}.jpg"
F = lambda n: f"assets/footage/{n}.mp4"
T3 = "our typed transcription · Trial of Deacon Brodie, NBT"
c = "our card"
def D(head, lines, hi="", circle="", foot=T3):
    return {"anim": {"kind": "doc", "head": head, "lines": lines, "hi": hi, "circle": circle, "foot": foot}}
def B(text, sub=""): return {"anim": {"kind": "big", "text": text, "sub": sub}}
def T(text, sub): return {"anim": {"kind": "title", "text": text, "sub": sub}}
KAY = " · after John Kay · trial volume, 1906"; ONE = " · Old and New Edinburgh, 1880s"
P = [("brodie_hat", "Brodie"+KAY), ("brodie", "Deacon Brodie"+KAY), ("meeting", "Brodie meets George Smith"+KAY), ("smith", "George Smith at the bar"+KAY), ("williamson", "George Williamson"+KAY),
 ("lantern_old", "Brodie's lantern and keys"+ONE), ("lantern", "Brodie's own lantern and false keys · trial volume, 1906"), ("keys_close", "Brodie's false keys · trial volume, 1906"),
 ("cockfight", "a cock-fight Brodie attended, 1785 · after Kay · 1906"), ("close_lawnmarket", "head of Brodie's Close · B. J. Home · trial volume, 1906"), ("close_cowgate", "foot of Brodie's Close · B. J. Home · trial volume, 1906"),
 ("excise", "the old Excise Office · B. J. Home · trial volume, 1906"), ("tolbooth_dark", "the Old Town by the Tolbooth"+ONE), ("tolbooth", "the Old Tolbooth · trial volume, 1906"),
 ("braxfield", "Lord Braxfield · after Raeburn · trial volume, 1906"), ("hailes", "Lord Hailes"+KAY), ("eskgrove", "Lord Eskgrove"+KAY), ("stonefield", "Lord Stonefield"+KAY),
 ("clerk", "John Clerk"+KAY), ("erskine", "Henry Erskine"+KAY), ("campbell", "the Lord Advocate"+KAY), ("hay", "Charles Hay"+KAY), ("dundas", "the Solicitor-General"+KAY),
 ("rls", "Robert Louis Stevenson · Library of Congress"), ("jekyll_poster", "theatre poster, 1880s · Library of Congress"), ("jh_title", "Dr. Jekyll and Mr. Hyde, 1904 edition · Internet Archive"),
 ("jh_", "Jekyll and Hyde · C. R. Macauley, 1904 · illustration"), ("hyde", "Mr Hyde · C. R. Macauley, 1904 · illustration"), ("jekyll_chair", "Dr Jekyll · C. R. Macauley, 1904 · illustration"),
 ("amsterdam", "Amsterdam, 1890s · Library of Congress"), ("edin_castle", "the Grassmarket, 1890s · Library of Congress"), ("edin_view_148", "Edinburgh in 1670, after Hollar"+ONE), ("edin_view", "the Old Town of Edinburgh · Library of Congress"), ("edin_1779", "Edinburgh in 1779"+ONE),
 ("lawnmarket", "the Lawnmarket, 1820s"+ONE), ("heart_", "the High Street and the Tolbooth"+ONE), ("mercat", "the High Street"+ONE), ("giles", "Saint Giles"+ONE), ("guard", "the City Guard"+ONE),
 ("relics", "irons and padlock from the Tolbooth"+ONE), ("padlock", "padlock from the Tolbooth"+ONE), ("great_hall", "the Justiciary Court, later view"+ONE), ("library", "the Signet Library"+ONE), ("old_town_crags", "Edinburgh from Salisbury Crags"+ONE),
 ("plan_close", "old plan of the closes"+ONE), ("court_144", "John Dowie's tavern"+ONE), ("close_211", "Cleriheugh's tavern"+ONE), ("castle", "Edinburgh Castle"+ONE), ("mons_meg", "Edinburgh from the Castle"+ONE), ("from_castle", "Edinburgh from the Castle"+ONE), ("canongate", "the West Bow"+ONE), ("night_fire", "the Tron Church by night, 1824"+ONE), ("", "old Edinburgh"+ONE)]
cap = lambda n: next(v for k, v in P if n.startswith(k))
FCAP = {F("storm"): "a ship at sea, 1898 · illustrative · Library of Congress", F("storm2"): "a ship at sea, 1898 · illustrative · Library of Congress", F("smacks"): "a harbour, 1897 · illustrative · Library of Congress",
 F("sailing"): "a ship leaving, 1897 · illustrative · Library of Congress", F("horses"): "riders, 1901 · illustrative · Library of Congress", F("coach"): "a carriage, London, 1910 · illustrative · LoC"}
AN = "our analysis · interpretation"
S = {
"01": [I("wynd_334_w"), I("hyde_door_w"), D("BRUCE'S SHOP · CHRISTMAS 1786", ["10 watches · rings · lockets", "in two old black stockings"], circle="10 watches"), I("close_258_w")],
"02": [I("court_144_w"), I("brodie_hat"), D("WILLIAM BRODIE", ["master cabinetmaker", "Deacon of the Wrights", "member of the town council"], hi="town council", foot=c), I("keys_close")],
"03": [I("lantern_keys_w"), I("jh_night_w"), I("brodie_face"), T("PRECINCT ARCHIVE", "Deacon Brodie · 1788")],
"04": [I("lawnmarket_2_w"), D("REGISTER OF BIRTHS · EDINBURGH", ["28th September, 1741", "\"a son named William\""], hi="William"), I("close_lawnmarket_w"), I("close_cowgate_low")],
"05": [I("macmorran_w"), D("1782 · THE SON INHERITS", ["£10,000 in money ⚠".replace(" ⚠", ""), "houses in the city"], circle="£10,000", foot="Annual Register, 1788 · as quoted in NBT"), I("brodie_p"), I("mercat_w")],
"06": [I("hall_213_w"), D("ACCOUNTS · 1782 TO 1783", ["wright work for the city", "upwards of £600"], circle="£600"), I("house_131_w")],
"07": [I("tolbooth_dark_w"), I("close_211_w"), D("THE CAPE CLUB · 1775", ["William Brodie", "known as \"Sir Lluyd\""], hi="Sir Lluyd"), I("high_street_240_w")],
"08": [I("cockfight_w"), I("edin_castle_grass_w"), I("cockfight_top"), D("TWO SECRET HOUSEHOLDS", ["Anne Grant · three children", "Jean Watt · two children"], hi="Jean Watt", foot=c)],
"09": [I("brodie_window"), D("ONE INCOME", ["three households", "and the dice"], circle="three", foot=c), I("close_265_w")],
"10": [I("padlock"), D("\"THE PREVAILING CUSTOM\"", ["the shop key", "on a nail inside the door"], hi="on a nail", foot="our summary · Trial of Deacon Brodie"), I("gladstone_land_w")],
"11": [B("PUTTY"), D("GEORGE SMITH · DECLARATION", ["the lid stops an impression", "\"from being defaced\""], hi="defaced"), I("keys_close"), I("lantern_old_w")],
"12": [D("AUGUST 1768 · THE EXCHANGE", ["upwards of £800 taken", "no lock was broken"], circle="£800", foot="our summary · Trial of Deacon Brodie"), I("house_253_w"), I("giles_close_w"), D("TWO NIGHTS LATER", ["£225, wrapped in paper", "at the council door"], hi="council door", foot="our summary · Trial of Deacon Brodie")],
"13": [I("brodie_p"), D("THE 1768 ROBBERY", ["suspected · after 1788", "never charged"], circle="never charged", foot=c)],
"14": [I("room_249_w"), I("hyde_doorway_w"), I("closet_w"), D("A STORY TOLD IN EDINBURGH", ["\"Surely that was", "Deacon Brodie!\""], hi="Surely")],
"15": [B("ANALYSIS", "the real disguise"), I("hall_213_w"), I("brodie_face"), D("THE BETTER MASK", ["not the crape", "the reputation"], circle="reputation", foot=AN)],
"16": [F("coach"), I("smith_p"), D("GEORGE SMITH", ["hawker, from Berkshire", "arrives about July 1786"], hi="July 1786", foot=c), I("meeting_w")],
"17": [I("smith_hands"), D("SMITH'S SECOND DECLARATION", ["\"several things could be done", "in this place, if prudently", "managed\""], hi="prudently"), I("meeting_w"), I("meeting_dog")],
"18": [I("street_331_w"), D("NOVEMBER 1786 · FIRST JOB", ["Smith inside · half an hour", "Brodie outside · impatient"], circle="impatient", foot=c), I("close_290_w")],
"19": [I("close_211_w"), I("smith_p"), D("SMITH'S DECLARATION", ["\"Brodie was in luck,", "and gaining money\""], hi="in luck"), I("wynd_334_w")],
"20": [D("THE HAUL", ["gold watches · 5", "silver watches · 3", "metal watches · 2"], hi="gold", foot=T3), I("hyde_door_w"), D("GEORGE SMITH, TO BRODIE", ["\"You see what luck", "I have been in\""], circle="luck"), I("close_258_w")],
"21": [D("BRODIE'S SHARE", ["two gold rings", "a gold seal", "a watch key set with garnets"], hi="gold seal"), I("brodie_p"), F("horses"), D("SOLD IN ENGLAND", ["£105"], circle="£105")],
"22": [I("cowgate_319_w"), D("JOHN BROWN, ALIAS MOORE", ["Old Bailey · April 1784", "transportation · seven years"], circle="seven years"), I("court_289_w"), I("relics_w")],
"23": [F("smacks"), I("library_w"), D("29 OCTOBER 1787", ["the University mace", "reward · ten guineas"], hi="ten guineas", foot="our summary · Trial of Deacon Brodie"), I("guard_captains_w")],
"24": [I("mercat_w"), D("INGLIS & HORNER · SILK MERCERS", ["8 January 1788", "£300 to £400 of silk"], hi="silk", foot=c), D("GOVERNMENT NOTICE", ["reward · £150", "\"His Majesty's gracious pardon\""], circle="pardon"), I("arcade_274_w")],
"25": [I("great_hall_w"), D("HIGH COURT · 4 FEBRUARY 1788", ["fifteen jurors", "among them: William Brodie"], circle="William Brodie", foot="our summary · Trial of Deacon Brodie"), I("campbell_p")],
"26": [I("braxfield_p"), I("hailes_p"), I("campbell_p"), D("FEBRUARY · THE JURY BOX", ["and in August", "the dock"], circle="the dock", foot=c)],
"27": [D("17 JANUARY 1788 · THE DICE", ["\"loaded, or false dice\"", "filled with lead"], circle="lead"), I("close_309_w"), I("brodie_face"), I("court_144_w")],
"28": [D("HAMILTON'S ANSWER", ["\"Mr. Brodie knows nothing", "of such vile tricks", "not he!\""], hi="vile tricks"), B("NOT HE!"), I("hall_213_w"), I("brodie_hat")],
"29": [I("excise_w"), I("canongate_362_w"), I("excise_right"), D("THE GENERAL EXCISE OFFICE", ["the key · on its nail", "the putty · in his hand"], circle="on its nail", foot=c)],
"30": [I("excise_door"), D("THE GAP", ["8 o'clock · doors locked", "10 o'clock · watchman arrives"], hi="watchman arrives", foot=c), I("tolbooth_dark_w")],
"31": [I("old_town_crags_w"), D("STOLEN AT DUDDINGSTON", ["the blade of a plough", "known as \"Great Samuel\""], circle="Great Samuel", foot=c), I("smith_p"), I("castle_night_w")],
"32": [D("WEDNESDAY 5 MARCH 1788", ["3 o'clock · dinner", "his aunt · two sisters", "his brother-in-law"], hi="dinner", foot=c), I("room_250_w"), I("close_lawnmarket_w"), I("brodie_hat")],
"33": [I("cowgate_319_w"), I("brodie_hat"), D("THE BEGGAR'S OPERA", ["\"Let us take the road", "Hark! I hear the sound", "of coaches\""], hi="take the road"), I("wynd_273_w")],
"34": [I("excise_w"), D("THE PLAN", ["one whistle · one man", "three whistles · run"], circle="run", foot=c), I("excise_door"), I("excise_right")],
"35": [I("close_130_w"), D("JAMES BONAR · EVIDENCE", ["\"a black coat", "and cocked hat\""], hi="black coat"), I("brodie_hat"), I("excise_door")],
"36": [I("empty_room_w"), D("UPSTAIRS · TEN MINUTES", ["James Bonar", "and his papers"], hi="his papers", foot=c), D("DOWNSTAIRS", ["Smith and Brown", "\"cocked our pistols\""], circle="cocked"), I("excise_w")],
"37": [I("lantern_close"), D("JOHN BROWN · AS REPORTED", ["\"Here must be treachery\""], hi="treachery"), I("excise_right"), I("close_290_w")],
"38": [D("STOLEN", ["£16"], circle="£16", foot=c), I("excise_w"), D("LEFT BEHIND", ["one hidden drawer", "£600"], circle="£600", foot=c), I("brodie_window")],
"39": [D("FRIDAY 7 MARCH", ["£16 between four", "about £4 each"], circle="£4", foot=c), I("smith_p"), I("close_309_w")],
"40": [D("WHAT BROWN COULD EARN", ["£150", "a pardon", "a clean name"], hi="a clean name", foot=AN), I("guardhouse_w"), I("relics_w"), D("28 JULY 1788", ["His Majesty's pardon", "for John Brown"], circle="pardon", foot=T3)],
"41": [I("old_town_crags_w"), I("keys_close"), D("NOT MENTIONED BY BROWN", ["William Brodie"], circle="Brodie", foot=c), I("brodie_face")],
"42": [I("tolbooth_w"), I("heart_midlothian_w"), I("brodie_hat"), D("SATURDAY EVENING", ["access to the prisoners", "refused"], circle="refused", foot=c)],
"43": [I("close_lawnmarket_w"), D("SUNDAY 9 MARCH · 8 O'CLOCK", ["\"any news about the people", "who broke into the Excise?\""], hi="any news", foot="our paraphrase · Trial of Deacon Brodie"), I("giles_w"), I("lawnmarket_1_w")],
"44": [I("smith_p"), D("THE PLOUGHMAN · JOHN KINNEAR", ["the man · not recognised", "the dog · recognised"], circle="the dog", foot=c), B("RODNEY", "a black dog"), I("smith_hands")],
"45": [I("close_cowgate_w"), I("lantern_keys_w"), I("lantern_close"), I("keys_close")],
"46": [D("TWO HUNDRED POUNDS REWARD", ["\"dark brown full eyes\"", "\"a proud swaggering", "sort of stile\""], hi="swaggering"), I("brodie_face"), I("williamson_p"), F("coach")],
"47": [D("BRODIE · LETTER, APRIL 1788", ["\"snug and safe\"", "\"within five hundred yards", "of Bow Street\""], circle="Bow Street"), I("brodie_hat"), I("williamson_p"), D("BRODIE · LETTER, APRIL 1788", ["\"I did not choose to make", "so free with him\""], hi="so free")],
"48": [F("sailing"), D("THE SLOOP ENDEAVOUR", ["for Leith", "passenger · John Dixon"], circle="John Dixon", foot=c), F("storm")],
"49": [F("storm2"), D("THREE LETTERS", ["to Michael Henderson", "to Matthew Sheriff", "to Anne Grant"], hi="Anne Grant", foot=c), I("brodie_p"), F("smacks")],
"50": [I("cockfight_w"), D("BRODIE · ON HIS DAUGHTER", ["\"She is a fine, sensible girl\""], hi="sensible"), D("BRODIE · POSTSCRIPT", ["\"if my black cock", "fought and gained\""], circle="black cock"), I("meeting_dog")],
"51": [I("wynd_273_w"), I("amsterdam_nieuwmarkt_w"), I("amsterdam_voorburgwal_w"), D("JOHN DALY · AT THE ALEHOUSE", ["\"How do you do, Captain", "John Dixon alias", "William Brodie?\""], circle="alias")],
"52": [I("amsterdam_oudeschans_w"), D("BEFORE THE MAGISTRATES", ["\"I claim the protection", "of the laws of this country\""], hi="protection"), I("brodie_face"), I("amsterdam_nieuwmarkt_w")],
"53": [D("THE EXAMINATION", ["\"There are more Brodies", "than one.\""], hi="more Brodies", foot="our typed transcription · Groves's journal, 1788"), B("A SLIP", "lapsus linguae"), I("amsterdam_voorburgwal_w"), F("storm")],
"54": [I("great_hall_w"), D("27 AUGUST 1788 · 9 O'CLOCK", ["twenty-one hours", "admission up to 5 shillings"], circle="twenty-one", foot=c), I("brodie_p"), I("eskgrove_p")],
"55": [I("erskine_p"), D("THE TWO WITNESSES", ["Ainslie · accomplice", "Brown · accomplice, pardoned"], circle="pardoned", foot=c), I("dundas_p"), I("erskine_p")],
"56": [I("clerk_p"), I("braxfield_p"), D("JOHN CLERK · TO THE BENCH", ["\"Hang my client if ye daur,", "my Lord, without hearing me\""], hi="if ye daur"), I("stonefield_p")],
"57": [I("close_265_w"), D("JEAN WATT · EVIDENCE", ["\"just at the time the eight", "o'clock bell was ringing\""], hi="bell was ringing"), I("giles_w"), I("court_310_w")],
"58": [B("ANALYSIS", "two bells"), I("giles_close_w"), D("THE EVENING BELL", ["first bell · 8 o'clock", "second bell · 10 o'clock"], circle="10 o'clock", foot="our card · from the judge's summing-up"), I("night_fire_w")],
"59": [D("DRAFT LETTER · FOUND IN A TRUNK", ["\"excepting the last fatal one,", "by which I lost ten pounds\""], hi="last fatal one"), I("brodie_window"), I("campbell_p")],
"60": [D("THE SAME SENTENCE, TWICE", ["draft one · no direct concern", "draft two · no concern"], circle="direct", foot="our card · from the Lord Advocate's speech"), I("brodie_face"), D("LEFT IN BOTH DRAFTS", ["\"the last fatal one\""], circle="fatal")],
"61": [B("ANALYSIS", "what caught him"), I("lantern_keys_w"), D("UNDONE BY", ["a game of dice", "a letter home", "a sentence he kept"], hi="a sentence he kept", foot=AN), I("brodie_p")],
"62": [I("great_hall_w"), D("28 AUGUST 1788 · THE VERDICT", ["sealed with black wax", "unanimous · guilty"], circle="guilty", foot=c), I("braxfield_p"), I("smith_p")],
"63": [I("tolbooth_w"), I("relics_w"), D("TO THE DUCHESS OF BUCCLEUCH", ["10 September 1788", "asking for transportation"], hi="transportation", foot="our summary · Trial of Deacon Brodie"), I("closet_w")],
"64": [I("tolbooth_platform"), I("giles_w"), D("WILLIAM BRODIE", ["\"a leap in the dark\""], hi="a leap"), I("guard_captains_w")],
"65": [B("ANALYSIS", "his own gallows?"), I("tolbooth_platform"), D("CITY ACCOUNTS · 13 SEPT 1786", ["To Thomas Hill, for", "a second platform", "£21 7s. 11½d."], circle="Thomas Hill"), I("brodie_p")],
"66": [D("THE LEGENDS", ["a silver tube", "a French doctor", "a walk in Paris"], hi="silver tube", foot=c), I("close_207_w"), D("THE REPORT · OCTOBER 1788", ["\"a vein was opened\"", "but it was too late"], circle="too late", foot="after contemporary reports · NBT"), I("castle_night_w")],
"67": [I("rls_p"), D("HENLEY AND STEVENSON", ["Deacon Brodie", "or The Double Life"], hi="The Double Life", foot=c), I("brodie_window"), I("mons_meg_w")],
"68": [I("jekyll_poster_w"), D("LONGMANS · JANUARY 1886", ["written for Christmas", "price · one shilling"], circle="Christmas", foot=c), I("jh_title"), I("hyde_door_w")],
"69": [B("ANALYSIS", "was he Jekyll?"), I("jekyll_chair_p"), D("THE TRIAL'S EDITOR · 1906", ["\"It may even be ...\""], circle="may"), I("rls_p")],
"70": [B("ANALYSIS", "one man, not two"), I("jh_reveal_w"), I("brodie_p"), I("hall_213_w")],
"71": [I("lantern_keys_w"), I("close_lawnmarket_top"), I("smith_p"), T("PRECINCT ARCHIVE", "this case file is closed")],
}
CH = {}
vdir = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location("ms", f"{vdir}/make_script.py"); ms = importlib.util.module_from_spec(sp); sp.loader.exec_module(ms)
n = 1
for t, bs in ms.C: CH[f"{n:02d}"] = t; n += len(bs)
FOG = {"01", "34", "37", "48"}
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
                if len(l) > 40: print("long line", i, len(l), l)
            allt = [a["head"]] + a["lines"]
            for k in ("hi", "circle"):
                if a[k] and sum(l.count(a[k]) for l in allt) != 1: print("mark count", i, k, a[k], sum(l.count(a[k]) for l in allt))
        elif v["anim"]["kind"] == "big" and len(v["anim"]["text"]) > 12: print("big too long", i)
    caps = {v: cap(os.path.basename(v)[:-4]) for v in shots if isinstance(v, str) and "img" in v}
    caps.update({k: v for k, v in FCAP.items() if k in shots})
    for x in caps.values():
        if len(x) > 66: print("long caption", i, len(x), x)
    first = next((v for v in shots if isinstance(v, str) and "img" in v), I("lawnmarket_2_w"))
    e = {"id": i, "visual": first, "motion": ["in", "left", "out", "right"][int(i) % 4], "fallback": I("lawnmarket_2_w"), "shots": shots, "captions": caps}
    if i in CH and i != "01": e["pause_before"] = 1.4
    if i in FOG: e["fog"] = 0.5
    beats.append(e)
assert len(beats) == len(S), (len(beats), len(S))
json.dump({"music_db": -23, "chapters": CH, "beats": beats}, open(f"{vdir}/edit.json", "w"), indent=1, ensure_ascii=False)
print(len(beats), "beats;", sum(len(b["shots"]) for b in beats), "shots;", sum(isinstance(v, dict) and v["anim"]["kind"] == "doc" for b in beats for v in b["shots"]), "docs;", sum(isinstance(v, str) and "footage" in v for b in beats for v in b["shots"]), "footage;", len({v for v in used if "img" in v}), "images", [k for k, v in used.items() if v > 5])
