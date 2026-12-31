"""Dr Lamson edit plan (v2 live style). Run: python3 videos/lamson/make_edit.py"""
import json, os, importlib.util
I = lambda n: f"assets/img/{n}.jpg"
F = lambda n: f"assets/footage/{n}.mp4"
OB = "our typed transcription · Old Bailey Proceedings, 1882"
c = "our card"
CO = "our card · from the evidence at the Old Bailey, 1882"
NB = "our typed transcription · Trial of George Henry Lamson, NBT"
def D(head, lines, hi="", circle="", foot=CO):
    return {"anim": {"kind": "doc", "head": head, "lines": lines, "hi": hi, "circle": circle, "foot": foot}}
def B(text, sub=""): return {"anim": {"kind": "big", "text": text, "sub": sub}}
def T(text, sub): return {"anim": {"kind": "title", "text": text, "sub": sub}}
LL = " · Living London, 1902"; TV = " · trial volume"; WC = " · Wellcome Collection"
P = [("lamson", "George Henry Lamson · drawing by P. R. Whelpley"+TV), ("williams", "Montagu Williams, for the defence"+TV), ("mathews", "Charles Mathews, for the defence"+TV), ("hawkins", "Sir Henry Hawkins and his dog Jack"+TV), ("poland", "Harry Poland, for the Crown"+TV),
 ("stevenson", "Dr Thomas Stevenson · Vanity Fair, 1899"+WC), ("bell", "John Bell & Co., chemists (reconstruction)"+WC), ("aconite", "monkshood, Aconitum napellus"+WC), ("poisons", "poisonous plants, monkshood left"+WC), ("cartoon", "a chemist and an aconite order, cartoon"+WC),
 ("chair", "an invalid chair, print · illustrative"+WC), ("oldbailey", "the Old Bailey, older print"+WC), ("syringe", "hypodermic syringes, catalogue"+WC), ("pharm", "a pharmacist, caricature, c. 1850"+WC), ("rx2", "at the chemist's, after J. Geoffroy"+WC), ("rx", "an apothecary, old print · illustrative"+WC), ("guys", "Guy's Hospital, painting"+WC),
 ("shanklin", "the old village, Shanklin, c. 1903 · Library of Congress"), ("luccombe", "Luccombe, near Shanklin, c. 1903 · Library of Congress"), ("postcard", "an Isle of Wight postcard, c. 1903 · Library of Congress"), ("paris", "Paris, c. 1890 · Library of Congress"),
 ("bailey_out", "outside the Old Bailey"+LL), ("bailey_van", "the prison van, Old Bailey"+LL), ("bailey_trial", "a trial at the Old Bailey"+LL), ("trial", "a trial at the Old Bailey"+LL), ("witnesses", "witnesses waiting, Old Bailey"+LL), ("amen", "the death sentence, drawing"+LL),
 ("midnight", "London at night, drawing"+LL), ("coffee", "a coffee stall by night"+LL), ("embankment", "the Embankment by night"+LL), ("cross", "a London court, drawing"+LL), ("court_cross", "a London court, drawing"+LL), ("xmas_ward", "Christmas at a children's hospital"+LL), ("xmas_van", "Christmas Eve in the suburbs"+LL), ("xmas", "after the pudding, Christmas"+LL),
 ("river", "the Thames at night"+LL), ("station", "a London station"+LL), ("bank", "by the Mansion House, City of London"+LL), ("corridor", "a corridor, Holloway Prison"+LL), ("cell", "a remand prisoner, Holloway"+LL), ("ambulance", "a police ambulance"+LL), ("coroner", "a coroner at work"+LL), ("inquest", "a coroner's inquest"+LL),
 ("oxford", "Oxford Street"+LL), ("cheapside", "Cheapside"+LL), ("strand", "the Strand"+LL), ("bond", "Bond Street"+LL), ("board", "a school interview, drawing"+LL), ("royal", "outside the Royal Exchange"+LL), ("yard", "New Scotland Yard, a later building"+LL), ("policecourt", "a police court, drawing"+LL), ("museum", "the police museum, Scotland Yard"+LL),
 ("barts", "outside a London hospital"+LL), ("kidward", "a children's hospital"+LL), ("lightcure", "a hospital treatment room"+LL), ("tape", "a newspaper telegraph room"+LL), ("press", "printing a newspaper"+LL), ("papers", "newspapers going out"+LL), ("lobby", "a hotel lobby, drawing"+LL), ("cab", "a cab at a hotel door"+LL), ("lounge", "a hotel lounge"+LL), ("pawn", "a pawnbroker's shop"+LL), ("sorting", "sorting the post"+LL)]
cap = lambda n: next(v for k, v in P if n.startswith(k))
FCAP = {F("carriage"): "a carriage, London, 1910 · illustrative · Library of Congress", F("train_arrive"): "a station, 1897 · illustrative · Library of Congress", F("crowd"): "London, 1910 · illustrative · Library of Congress", F("sea"): "at sea, 1897 · illustrative · Library of Congress", F("steamer"): "a steamship, 1897 · illustrative · Library of Congress"}
AN = "our analysis · interpretation"
S = {
"01": [I("midnight_lamp"), D("WIMBLEDON · 3 DECEMBER 1881", ["one empty capsule", "sugar from the school's bowl"], hi="sugar"), I("lamson_w"), I("chair_w")],
"02": [I("lamson_eye"), D("GEORGE HENRY LAMSON", ["\"Here, Percy, you are a", "swell pill-taker; take this\""], hi="take this", foot=OB), I("board_w")],
"03": [D("TESTED · NO POISON FOUND", ["the sugar · the sherry", "the cake · the sweets", "107 capsules"], circle="107"), I("inquest_w"), B("NOTHING"), I("witnesses_w")],
"04": [I("aconite_w"), D("THE CASH BOOK", ["24 November 1881", "2s. 6d."], circle="2s. 6d."), I("stevenson_w"), T("PRECINCT ARCHIVE", "Dr Lamson · 1881")],
"05": [I("shanklin_w"), D("PERCY MALCOLM JOHN", ["eighteen years old", "Blenheim House School"], hi="eighteen"), I("chair_top"), I("board_w")],
"06": [I("xmas_ward_w"), I("chair_w"), D("SATURDAY AFTERNOON", ["charades", "Percy guesses the words"], hi="guesses"), I("kidward_w")],
"07": [I("bell_window"), I("rx_scales"), D("THE HEADMASTER", ["\"he was better this last term", "than since he had been", "with me\""], hi="better", foot=OB)],
"08": [I("strand_w"), D("THE JOHN FAMILY", ["five children · parents dead", "in trust for Percy", "a little over £3,000"], circle="£3,000"), I("bank_w")],
"09": [I("sorting_w"), D("IF PERCY DIES UNDER AGE", ["half · Mrs Chapman", "half · Mrs Lamson", "£1,500 each"], hi="£1,500"), I("lamson_p")],
"10": [I("lamson_w"), D("THE MEDICAL DIRECTORY", ["Lamson, George Henry, M.D.", "Bournemouth"], hi="M.D.", foot=c), I("lobby_w"), I("lamson_face")],
"11": [F("steamer"), D("A ROMANIAN GENTLEMAN", ["\"Kind, good Lamson is the last", "man in the world ...\""], hi="last", foot=NB), I("lightcure_w"), I("lamson_p")],
"12": [I("syringe_w"), D("THE REV. IRVING McILROY", ["he \"had learned to like it", "in Servia\""], circle="like it", foot=NB), I("lamson_eye")],
"13": [I("pawn_w"), D("BOURNEMOUTH · 1881", ["cheques stopped · January", "bailiffs in the house · March", "furniture sold · April"], hi="furniture sold"), I("pawnware_w"), F("sea"), D("BORROWED", ["£200 · an accountant", "over £100 · an editor", "£5 · a ship's surgeon"], circle="£5")],
"14": [I("bond_w"), I("lobby_w"), I("pawn_man_w"), D("PAWNED · 24 NOVEMBER", ["a gold hunting watch", "a case of surgical instruments", "£5"], circle="£5")],
"15": [I("pawn_face"), D("THE SAME £5", ["given to a friend", "who had asked for a loan"], hi="given"), I("coffee_w"), F("carriage")],
"16": [I("cheapside_w"), I("bell_door"), D("THE ORDER HE WROTE", ["Aconitia, two grains.", "G. H. Lamson, M.D."], hi="Aconitia", foot=OB), I("rx2_w"), I("royal_ex_w")],
"17": [I("aconite_w"), I("aconite_plate_w"), I("cartoon_w"), D("TWO GRAINS", ["would not quite cover", "a shilling"], circle="a shilling")],
"18": [I("rx2_w"), D("POISON · FOR THE PUBLIC", ["an introduction", "two signatures"], hi="signatures"), D("POISON · FOR A DOCTOR", ["a name in the Directory", "no signature"], circle="no signature"), I("bell_window"), I("rx_w")],
"19": [I("oxford_w"), I("bell_w"), D("BELL & CO. · OXFORD STREET", ["hypodermic morphia · twice", "aconitine · refused"], circle="refused"), I("bell_door")],
"20": [I("luccombe_w"), D("CHARLES SMITH · VENTNOR", ["one grain of aconitine", "eau-de-Cologne", "a stick of shaving soap"], hi="aconitine"), I("pharm_w"), D("THE CHEMIST'S BOOK", ["28 August 1881", "£1 10s. 4d. · still owing"], circle="28 August")],
"21": [I("shanklin_w"), D("MRS JOLLIFFE · THE LANDLADY", ["\"he felt as if he was", "paralysed all over\""], hi="paralysed", foot=OB), I("luccombe_w"), I("lamson_eye")],
"22": [I("lobby_w"), D("ROOM 30 · 29 NOVEMBER", ["one Dundee cake, 3s. size", "2 lbs. crystallised fruits"], circle="Dundee cake", foot=OB), I("lounge_w"), I("oxford_w")],
"23": [I("lamson_p"), D("1 DECEMBER 1881 · TO PERCY", ["\"Believe me, dear boy,", "your loving brother\""], hi="loving brother", foot=OB), I("sorting_near")],
"24": [F("train_arrive"), I("station_w"), I("coffee_w"), D("LAMSON · TO HIS FRIEND", ["Percy is much worse", "he will not live long"], hi="much worse")],
"25": [B("UNTRUE"), I("midnight_w"), I("river_night_w"), D("FRIDAY 2 DECEMBER", ["no visitor", "at Blenheim House"], circle="no visitor")],
"26": [I("postcard_w"), D("PERCY'S POSTCARD · 3 DECEMBER", ["\"Dear old Kitten,", "We break up on the 20th ...\""], hi="20th", foot=OB), I("xmas_van_w"), I("xmas_pudding_w")],
"27": [I("cab_w"), I("lamson_w"), D("FIVE MINUTES TO SEVEN", ["\"Why, how fat you are", "looking, Percy, old boy\""], hi="old boy", foot=OB), I("chair_w")],
"28": [D("PERCY'S ANSWER", ["\"I wish I could say", "the same of you, George\""], hi="George", foot=OB), I("lamson_face"), B("SUGAR")],
"29": [I("lounge_men"), D("WHY SUGAR IN SHERRY?", ["\"the sugar would destroy", "the alcoholic effects\""], hi="destroy", foot=OB), I("midnight_lamp"), I("lamson_eye")],
"30": [I("xmas_table"), D("FROM THE BLACK BAG", ["a Dundee cake", "some sweets", "two boxes of capsules"], hi="capsules"), I("lamson_p"), I("lounge_men")],
"31": [I("board_w"), D("ONE EMPTY CAPSULE", ["swallowed by the headmaster"], hi="headmaster"), D("ONE CAPSULE OF SUGAR", ["\"If you shake it in this way", "it will bring the medicine", "down to one end\""], circle="shake it", foot=OB), I("lamson_w")],
"32": [I("station_board"), D("THE TRAINS TO LONDON", ["7.21 · go at once", "7.50 · \"I cannot\""], circle="7.50"), I("midnight_w"), D("AT THE FRONT DOOR", ["he did not think the boy", "could last long"], hi="last long")],
"33": [F("train_arrive"), I("station_w"), D("GEORGE LAMB · PORTER", ["\"He wrote something on an", "envelope, and placed some", "money inside\""], circle="money inside", foot=NB), I("river_lights")],
"34": [I("xmas_pudding_w"), D("PERCY JOHN", ["\"I feel as I felt after my", "brother-in-law had given me", "a quinine pill at Shanklin\""], hi="quinine pill", foot=OB), I("shanklin_w"), I("midnight_lamp")],
"35": [I("chair_top"), D("HE TOLD THEM", ["his throat was closing", "his skin felt drawn up"], hi="closing"), I("kidward_w"), I("barts_w")],
"36": [I("lightcure_bench"), D("DR BERRY ASKS", ["Did it make you ill like this?", "\"Yes, but not so bad.\""], circle="not so bad", foot=OB), I("luccombe_w"), D("DID HE KNOW?", ["\"I cannot say.\""], hi="cannot say", foot=OB)],
"37": [I("syringe_w"), I("midnight_w"), D("3 DECEMBER 1881", ["about twenty past eleven"], hi="twenty past eleven"), I("river_night_w"), D("KEPT BY THE DOCTORS", ["the samples", "one clean bottle, sealed"], circle="sealed")],
"38": [I("paris1_w"), I("paris2_w"), D("PARIS · 7 DECEMBER 1881", ["\"the dreadful suspicion", "attached to my name\""], hi="suspicion", foot=OB), I("lamson_p")],
"39": [D("LAMSON · TO MR CHAPMAN", ["\"if there was any noxious", "substance in the capsule it must", "have been in his sugar\""], circle="his sugar", foot=OB), I("lamson_eye"), I("paris2_w"), D("THE SAME LETTER", ["\"He saw me take the empty", "capsule and fill it\""], hi="He saw me", foot=OB)],
"40": [B("ANALYSIS", "why ask for sugar?"), I("lounge_men"), I("lamson_w"), D("WHAT THE SUGAR WAS FOR", ["not the sherry", "not the capsule", "the witness"], circle="the witness", foot=AN)],
"41": [I("yard_w"), D("SCOTLAND YARD · 8 DECEMBER", ["\"I am Dr. Lamson, whose name", "has been mentioned ...\""], hi="whose name", foot=OB), I("museum_w"), I("lamson_p")],
"42": [I("policecourt_w"), D("IN HIS POCKETS", ["a pawn ticket", "a dead chequebook", "7½ francs · 6½d."], hi="pawn ticket"), I("museum_case"), I("ambulance_w")],
"43": [I("coroner_w"), D("A PASSAGE IN HIS BOOK", ["\"The throat becomes painfully", "tight, with a sense of", "strangling\""], hi="painfully", foot=OB), I("poisons_w"), I("cross_witness")],
"44": [I("press_w"), I("papers_w"), I("bell_window"), D("WILLIAM DODD · CHEMIST", ["first memory · atropine", "second look · the cash book"], circle="cash book")],
"45": [D("2 GRAINS OF ATROPINE", ["about 3d."], hi="3d."), D("2 GRAINS OF ACONITINE", ["2s. 6d."], circle="2s. 6d."), I("rx_scales"), I("bell_door"), B("2s. 6d.")],
"46": [I("guys_w"), I("stevenson_w"), I("barts_w"), D("DR THOMAS STEVENSON", ["\"there is no special chemical", "test for aconitia\""], circle="no special", foot=OB)],
"47": [I("aconite_leaf"), D("KNOWN DEATHS FROM ACONITINE", ["in this country · none", "abroad · one"], hi="abroad"), I("stevenson_face"), B("TASTE")],
"48": [I("stevenson_bench"), D("WHAT HE FELT", ["burning · tingling", "\"a kind of numbness", "difficult to define\""], hi="numbness", foot=OB), I("stevenson_face"), D("AND THEN", ["\"as if a hot iron had been", "passed over it\""], circle="hot iron", foot=OB)],
"49": [B("6½ HOURS"), I("stevenson_w"), D("DR AUGUSTE DUPRÉ", ["over six hours", "through lunch and dinner"], hi="lunch and dinner"), I("aconite_root"), I("stevenson_bench")],
"50": [I("lightcure_bench"), D("THE COMPARISON", ["the extract · the mice died", "aconitine · the mice died"], hi="extract"), D("THE CONTROL", ["22 other samples", "no such symptoms"], circle="22"), I("stevenson_p")],
"51": [I("inquest_men"), D("CLEAN", ["sherry · sugar · cake", "sweets · capsules"], hi="capsules"), D("PERCY'S OWN BOXES", ["quinine powders", "two pills in tinfoil"], circle="tinfoil"), I("pharm_w")],
"52": [D("POWDER No. 16", ["quinine · 0.96 grain", "aconitine · 0.83 grain"], circle="0.83"), I("aconite_plate_w"), D("ONE FOIL PILL", ["aconitine · 0.45 grain", "many times a fatal dose"], hi="0.45"), I("shanklin_w")],
"53": [F("carriage"), I("bailey_out_w"), I("hawkins_w"), D("EVERY EVENING OF THE TRIAL", ["a small woman in black", "holds out her hand"], hi="her hand", foot="our card · after the trial volume, NBT"), I("trial_dock")],
"54": [I("williams_p"), D("HOME OFFICE · 15 DECEMBER", ["an analyst for the defence", "\"unable to comply\""], circle="unable", foot=OB), I("williams_face"), I("trial_bench")],
"55": [I("xmas_van_w"), D("THE QUESTION", ["Christmas · at the Lamsons'", "three weeks away"], hi="three weeks"), I("xmas_table"), I("williams_p"), I("board_w")],
"56": [B("ANALYSIS", "why in front of him?"), I("pawn_man_w"), I("lamson_eye"), D("TWO ANSWERS", ["he could not wait", "he wanted a witness"], circle="a witness", foot=AN)],
"57": [I("hawkins_p"), D("THE SUMMING UP", ["No one seems to have seen", "the capsule leave the box"], hi="No one", foot="our paraphrase · Mr Justice Hawkins, NBT"), D("TWO BOXES", ["one · pushed to Mr Bedbrook", "one · kept by Dr Lamson"], circle="kept"), I("lamson_p")],
"58": [I("stevenson_p"), D("SHOWN TO THE JURY", ["one whole grain, in a capsule", "half a grain, in a capsule"], hi="whole grain"), I("bailey_trial_w"), D("IF IT WAS THE CAPSULE", ["poison first", "sugar on top"], circle="on top", foot=AN)],
"59": [I("trial_dock"), D("14 MARCH 1882", ["six o'clock · the jury retires", "half past six · guilty"], circle="guilty"), I("amen_w"), D("GEORGE HENRY LAMSON", ["\"Merely to protest my", "innocence before God.\""], hi="innocence", foot=NB)],
"60": [I("cross_gallery"), D("A NOTE FROM THE JURY", ["the law on the sale of poisons", "requires amendment"], hi="amendment", foot="our summary · Trial of George Henry Lamson, NBT"), I("hawkins_w"), I("cartoon_w")],
"61": [I("mathews_p"), D("CHARLES MATHEWS · HIS THEORY", ["the capsule · a decoy", "the poison · in a raisin"], circle="a raisin", foot="our summary · Trial of George Henry Lamson, NBT"), I("xmas_table"), I("mathews_face")],
"62": [I("papers_w"), D("THE BOOK'S CLAIM", ["a raisin skin \"impregnated", "with aconitine\""], hi="impregnated", foot=NB), I("mathews_p")],
"63": [B("ANALYSIS", "claim and evidence"), D("WHAT STEVENSON SAID", ["\"The fluid contained a raisin\"", "\"a very faint sensation\""], hi="faint", foot=OB), I("stevenson_w"), D("HALF A DUNDEE CAKE", ["\"no trace of poison\""], circle="no trace", foot=OB)],
"64": [I("poland_p"), I("mathews_face"), D("HOW WAS IT GIVEN?", ["the capsule?", "the cake?", "never settled"], circle="never settled", foot=c), I("lamson_eye")],
"65": [I("corridor_w"), F("steamer"), D("EXECUTION FIXED", ["2 April · postponed", "18 April · postponed", "28 April"], circle="28 April"), I("cell_w"), I("tape_w")],
"66": [I("cell_w"), D("LAMSON · 27 APRIL 1882", ["\"utterly and absolutely", "impossible\""], hi="absolutely", foot=NB), I("syringe_w"), D("PERCY'S DEATH", ["\"roused me as from", "a species of cloud\""], circle="cloud", foot=NB)],
"67": [I("bailey_van_w"), D("HUBERT JOHN · DIED 1879", ["suspected after the trial", "denied by Lamson", "never charged"], circle="never charged"), I("corridor_w"), I("lamson_w")],
"68": [B("ANALYSIS", "what broke the case"), I("aconite_w"), D("WHAT DID NOT MISS IT", ["a sealed bottle", "a price in a cash book", "a tongue"], hi="a tongue", foot=AN), I("stevenson_p"), I("bell_w")],
"69": [I("postcard_w"), I("chair_w"), I("xmas_ward_w"), D("PERCY MALCOLM JOHN", ["1862 to 1881"], hi="1862", foot=c), I("luccombe_w"), T("PRECINCT ARCHIVE", "this case file is closed")],
}
CH = {}
vdir = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location("ms", f"{vdir}/make_script.py"); ms = importlib.util.module_from_spec(sp); sp.loader.exec_module(ms)
n = 1
for t, bs in ms.C: CH[f"{n:02d}"] = t; n += len(bs)
FOG = {"01", "25", "33", "37"}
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
    first = next((v for v in shots if isinstance(v, str) and "img" in v), I("midnight_w"))
    e = {"id": i, "visual": first, "motion": ["in", "left", "out", "right"][int(i) % 4], "fallback": I("midnight_w"), "shots": shots, "captions": caps}
    if i in CH and i != "01": e["pause_before"] = 1.4
    if i in FOG: e["fog"] = 0.5
    beats.append(e)
assert len(beats) == len(S), (len(beats), len(S))
json.dump({"music_db": -23, "chapters": CH, "beats": beats}, open(f"{vdir}/edit.json", "w"), indent=1, ensure_ascii=False)
print(len(beats), "beats;", sum(len(b["shots"]) for b in beats), "shots;", sum(isinstance(v, dict) and v["anim"]["kind"] == "doc" for b in beats for v in b["shots"]), "docs;", sum(isinstance(v, str) and "footage" in v for b in beats for v in b["shots"]), "footage;", len({v for v in used if "img" in v}), "images", [k for k, v in used.items() if v > 5])
