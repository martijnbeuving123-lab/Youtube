"""Builds edit.json for Dr Edward William Pritchard (v2 live style). Run: python3 videos/pritchard/make_edit.py"""
import json, os
I = lambda n: f"assets/img/{n}.jpg"
NBT = "Trial of Dr. Pritchard (Notable Scottish Trials, 1906) · Internet Archive"
NB = "NBT 1906 · our typed transcription"
PA = "Penny & Adams, On the Detection of Aconite (1865) · our typed transcription"
def D(head, lines, hi="", circle="", foot="our card"):
    return {"anim": {"kind": "doc", "head": head, "lines": lines, "hi": hi, "circle": circle, "foot": foot}}
def B(text, sub=""): return {"anim": {"kind": "big", "text": text, "sub": sub}}
def T(text, sub): return {"anim": {"kind": "title", "text": text, "sub": sub}}
F = "assets/footage/"
CAP = {
 "pritchard": f"Dr Edward William Pritchard · {NBT}", "pritchard_seated": f"Dr Pritchard · {NBT}",
 "mrs_pritchard": f"Mary Jane Pritchard · {NBT}", "mrs_taylor": f"Jane Taylor · {NBT}",
 "anon_letter": f"the anonymous letter to the Procurator-Fiscal, March 1865 (facsimile) · {NBT}",
 "signature": f"Pritchard's signature, written in prison four days before his execution (facsimile) · {NBT}",
 "sauchiehall_house": f"No. 249 (formerly 131) Sauchiehall Street, photographed c. 1906 · {NBT}",
 "royal_crescent": f"No. 22 Royal Crescent, Glasgow, Pritchard's home 1863–64 · {NBT}",
 "berkeley_terrace": f"No. 11 Berkeley Terrace, Glasgow · {NBT}",
 "inglis": f"the Lord Justice-Clerk, John Inglis · {NBT}", "solicitor_general": f"the Solicitor-General, George Young · {NBT}",
 "rutherfurd_clark": f"Andrew Rutherfurd Clark, for the defence · {NBT}",
 "trial_engraving": "the trial of Dr Pritchard, Edinburgh, 1865 · wood engraving · Wellcome Collection",
 "glasgow_cathedral": "Glasgow: the Royal Infirmary and the cathedral · line engraving · Wellcome Collection",
 "glasgow_cathedral2": "Glasgow cathedral · line engraving · illustrative · Wellcome Collection",
 "necropolis": "the Necropolis, Glasgow · photograph · illustrative · Wellcome Collection",
 "hutchesons": "Ingram Street, Glasgow · aquatint · illustrative · Wellcome Collection",
 "st_enoch": "St Enoch's Square, Glasgow · line engraving · illustrative · Wellcome Collection",
 "andersons": "Anderson's University, Glasgow · lithograph · Wellcome Collection",
 "clyde": "Glasgow Bridge and the Clyde, c. 1901 · illustrative · Library of Congress",
 "george_square": "George Square, Glasgow, 1890s · photochrom · illustrative · Library of Congress",
 "glasgow_bridge": "Glasgow Bridge, 1890s · photochrom · illustrative · Library of Congress",
 "aconite_plant": "aconite (monkshood) · botanical engraving · Wellcome Collection",
 "aconite_powders": "an aconite preparation, 1890s · illustrative · Wellcome Collection",
 "antimony_barlet": "'Antimoine' · woodcut · Wellcome Collection",
 "lab_four": "a chemical laboratory · engraving · illustrative · Wellcome Collection",
 "lab_higgins": "laboratory apparatus · engraving · illustrative · Wellcome Collection",
 "lab_photo": "a chemist in his laboratory, 1880s · illustrative · Wellcome Collection",
 "arsenic_demo": "a Victorian chemistry demonstration · lithograph · illustrative · Wellcome Collection",
 "bridewell": "a Scottish prison · line engraving · illustrative · Wellcome Collection",
 "maclagan": "Dr Douglas Maclagan · photograph · Wellcome Collection",
 "maclagan_etching": "Sir Douglas Maclagan · etching, 1884 · Wellcome Collection",
 "penny_title": "Penny & Adams, On the Detection of Aconite by its Physiological Action, 1865 · Internet Archive",
}
FCAP = {F + "street_crowd.mp4": "a city crowd, 1910 · illustrative · Library of Congress",
        F + "street_carriage.mp4": "a carriage in the street, 1910 · illustrative · Library of Congress",
        F + "horse_cab.mp4": "a horse and cab, 1897 · illustrative · Library of Congress",
        F + "crowd.mp4": "a crowd, 1901 · illustrative · Library of Congress"}
DIARY = D("HIS DIARY · SATURDAY 18 MARCH 1865", ["\"Died here at 1 a.m. Mary Jane,", "my own beloved wife, aged 38 years —", "no torment surrounded her bedside —", "but, like a calm, peaceful lamb of God —", "passed Minnie away.\""], hi="my own beloved wife", foot=NB + " · Appendix IV")
LETTER = D("DR PATERSON → THE REGISTRAR · 4 MARCH 1865", ["\"She seemed to be under some narcotic…\"", "\"…may certify the cause.\"", "\"sudden, unexpected,", "and to me mysterious.\""], hi="the cause", circle="mysterious", foot="as dictated in court · " + NB)
S = {
"01": [DIARY, I("pritchard_seated"), I("sauchiehall_house")],
"02": [I("pritchard"), D("DR EDWARD WILLIAM PRITCHARD", ["Sauchiehall Street, Glasgow · 1865", "her husband · her doctor", "certified both deaths himself"], circle="certified both deaths himself", foot="our name card"), I("mrs_pritchard")],
"03": [D("BATTLEY'S SEDATIVE SOLUTION", ["found in Mrs Taylor's pocket"], foot="our card"), I("lab_four"), I("trial_engraving"), T("PRECINCT ARCHIVE", "Glasgow · 1865")],
"04": [I("pritchard_seated"), D("PRITCHARD", ["b. 1825, Southsea (reportedly)", "naval assistant surgeon", "Yorkshire → Glasgow, 1859"], foot="our map card"), I("glasgow_cathedral")],
"05": [F + "street_carriage.mp4", I("hutchesons"), D("BERKELEY TERRACE · MAY 1863", ["a fire · a servant dies", "⚠ never charged · nothing proven"], circle="nothing proven", foot="our card"), I("berkeley_terrace")],
"06": [I("royal_crescent"), D("MARY McLEOD", ["housemaid, joined 1863", "under 15 when she joined", "never charged"], circle="never charged", foot="our name card · no portrait shown"), I("st_enoch")],
"07": [I("sauchiehall_house"), D("CLARENCE PLACE, SAUCHIEHALL STREET · 1864", ["price £2,000", "Mrs Taylor advanced £500"], hi="Mrs Taylor advanced £500", foot="our card"), I("mrs_taylor")],
"08": [D("THE HOUSEHOLD · AUTUMN 1864", ["Dr and Mrs Pritchard · four children", "two medical students · the cook", "Mary McLeod"], foot="our diagram"), I("mrs_pritchard"), D("OCTOBER 1864 →", ["sickness · vomiting", "to Edinburgh, late November · recovers", "home again → ill again"], hi="ill again", foot="our timeline")],
"09": [D("APOTHECARIES' COMPANY · SAUCHIEHALL STREET", ["16 Nov 1864 · 1 oz tartar emetic", "24 Nov · 1 oz tincture of aconite", "8 Dec · 1 oz Fleming's tincture of aconite", "7 Feb 1865 · 1 oz tartar emetic"], circle="tartar emetic", foot="John Campbell's evidence · " + NB), I("antimony_barlet"), F + "horse_cab.mp4"],
"10": [I("antimony_barlet"), D("TARTAR EMETIC", ["usual dose: 2 grains", "1 ounce: over 400 grains", "2 ounces = the shop's trade for a year", "Pritchard: 2 ounces in under 3 months"], circle="under 3 months", foot="John Campbell's evidence · " + NB), B("2 OUNCES", "in under three months")],
"11": [I("mrs_pritchard"), D("FEBRUARY 1865", ["1 Feb · a violent attack, cramps", "7 Feb · Dr Cowan visits", "7 Feb · a second ounce of tartar emetic"], circle="a second ounce", foot="our timeline")],
"12": [I("glasgow_cathedral"), D("DR W. T. GAIRDNER", ["called 8 February", "stops all stimulants", "writes to her brother, Dr Michael Taylor"], hi="writes to her brother", foot="our card"), I("mrs_pritchard")],
"13": [I("mrs_taylor"), D("JANE TAYLOR (née COWAN)", ["aged 70", "arrived 10 February 1865", "nursed her daughter · shared her room"], foot="our name card"), I("sauchiehall_house")],
"14": [D("MONDAY 13 FEBRUARY · TAPIOCA", ["Mrs Taylor eats some · sick at once", "later analysis of the packet:", "antimony, 4.62 grains to the pound"], circle="antimony", foot="Penny's report · " + NB), I("mrs_taylor"), I("lab_higgins")],
"15": [D("BATTLEY'S SEDATIVE SOLUTION", ["a preparation of opium", "Mrs Taylor's own bottle", "⚠ how much she took: disputed"], hi="a preparation of opium", circle="disputed", foot="our card"), I("mrs_taylor"), I("lab_photo")],
"16": [I("sauchiehall_house"), D("FRIDAY 24 FEBRUARY 1865", ["tea · letters · upstairs", "the bell rings violently", "Dr Paterson sent for"], hi="the bell rings violently", foot="our timeline"), F + "street_crowd.mp4"],
"17": [D("DR JAMES PATERSON", ["practised over 30 years", "lived 195 yards along the street", "never in Pritchard's house before"], circle="195 yards", foot="our name card · no portrait shown"), I("st_enoch"), I("hutchesons")],
"18": [I("mrs_taylor"), D("PATERSON'S EVIDENCE", ["pupils contracted · pulse almost gone", "\"under opium or some powerful narcotic\""], hi="pupils contracted", foot=NB), I("sauchiehall_house")],
"19": [D("PATERSON'S EVIDENCE", ["\"a good swig at it\""], hi="a good swig", foot=NB), I("glasgow_cathedral2"), I("pritchard")],
"20": [I("mrs_pritchard"), D("PATERSON'S EVIDENCE", ["\"under the depressing influence", "of antimony\""], circle="antimony", foot=NB), I("mrs_pritchard")],
"21": [D("SATURDAY 25 FEBRUARY", ["12.55 a.m. · Paterson's bell rings", "he does not go", "about 1 a.m. · Jane Taylor dies"], circle="he does not go", foot="our timeline"), I("glasgow_bridge")],
"22": [D("IN HER POCKET", ["her bottle of Battley's"], foot="our card"), D("THE COOK'S EVIDENCE", ["\"Good heavens, has she taken", "all that since Tuesday!\""], hi="all that since Tuesday", foot=NB), I("pritchard")],
"23": [D("FORM OF THE REGISTRAR-GENERAL", ["cause of death: ______", "duration of disease: ______"], circle="cause of death", foot="our card"), I("st_enoch")],
"24": [LETTER, B("\"TO ME MYSTERIOUS\"", "Dr Paterson · 4 March 1865")],
"25": [D("THE CERTIFICATE · JANE TAYLOR", ["primary cause: paralysis · 12 hours", "secondary cause: apoplexy · 1 hour", "certified by: Dr E. W. Pritchard"], circle="Dr E. W. Pritchard", foot="our card"), I("pritchard_seated")],
"26": [B("ANALYSIS", "why did Paterson stop there?"), D("PATERSON'S REASONS", ["called only to consult", "\"the etiquette of our profession\"", "\"not a very safe matter\""], hi="not a very safe matter", foot=NB), I("glasgow_cathedral2")],
"27": [D("CROSS-EXAMINATION", ["Mrs Pritchard was not mentioned", "in the letter? — \"No.\""], circle="No.", foot=NB), I("inglis")],
"28": [I("inglis"), D("THE LORD JUSTICE-CLERK", ["\"I care not for professional etiquette…\"", "\"…in that duty I cannot but say", "Dr. Paterson failed.\""], hi="Dr. Paterson failed", foot="the judge's charge · " + NB)],
"29": [LETTER, D("4 MARCH → 18 MARCH", ["the letter reaches a registrar", "14 days"], circle="14 days", foot="our analysis · interpretation"), I("mrs_pritchard")],
"30": [I("necropolis"), D("2 MARCH 1865", ["Jane Taylor buried, Grange Cemetery", "\"Good God, is it possible?\""], hi="Good God, is it possible?", foot="Paterson's evidence · " + NB), I("mrs_pritchard")],
"31": [D("13–14 MARCH", ["last half-ounce of Fleming's aconite", "cheese sent up for supper", "⚠ a piece analysed later: no antimony"], hi="last half-ounce", circle="no antimony", foot="our card"), I("aconite_plant")],
"32": [D("WEDNESDAY 15 MARCH · EGG-FLIP", ["pantry → dining room", "→ consulting room → pantry", "two lumps of sugar"], circle="two lumps of sugar", foot="our diagram · the cook's evidence"), I("sauchiehall_house")],
"33": [I("mrs_pritchard"), D("FRIDAY 17 MARCH", ["light-headed · speaks to her dead mother", "8 p.m. · Paterson called"], hi="Paterson called", foot="our timeline"), I("glasgow_cathedral")],
"34": [D("A SLEEPING DRAUGHT", ["written by Pritchard at Paterson's dictation", "\"no medicines… but chloroform and Battley\""], hi="chloroform and Battley", foot="our card · " + NB), I("pritchard"), I("st_enoch")],
"35": [I("mrs_pritchard"), DIARY, D("TO THE CLYDESDALE BANK · 18 MARCH 1865", ["overdraft £131 12s 4d"], circle="£131 12s 4d", foot=NB)],
"36": [D("MONDAY 20 MARCH", ["cause of death: gastric fever", "duration: two months", "certified by Dr E. W. Pritchard"], circle="gastric fever", foot="our card"), I("glasgow_cathedral2"), I("pritchard_seated")],
"37": [I("anon_letter"), D("THE ANONYMOUS LETTER", ["to the Procurator-Fiscal", "⚠ author unknown"], circle="author unknown", foot="our card"), I("anon_letter")],
"38": [F + "street_carriage.mp4", D("MONDAY 20 MARCH 1865", ["Queen Street station, Glasgow", "Superintendent McCall", "arrested on suspicion"], hi="arrested on suspicion", foot="our card"), I("george_square")],
"39": [D("THE SEARCH", ["diaries · seven paper packets", "a locked press · key in his pocket", "the Battley's bottle · about half full"], circle="the Battley's bottle", foot="our card"), I("sauchiehall_house"), I("bridewell")],
"40": [I("maclagan"), D("EDINBURGH · THE ANALYSTS", ["Dr Douglas Maclagan · Dr Henry Littlejohn", "Reinsch's test · Marsh's test"], hi="Reinsch's test", foot="our name card"), I("lab_four")],
"41": [D("MRS PRITCHARD · ANTIMONY FOUND IN", ["intestines · blood · bile · urine", "liver · heart · brain", "liver: almost 4 grains of tartar emetic"], circle="almost 4 grains", foot="our card · " + NB), I("lab_higgins"), I("mrs_pritchard")],
"42": [I("necropolis"), D("30 MARCH 1865 · EXHUMATION", ["Jane Taylor", "antimony in every organ examined", "cemetery soil tested: none"], circle="soil tested: none", foot="our card"), I("mrs_taylor")],
"43": [I("andersons"), D("FREDERICK PENNY", ["Professor of Chemistry, Andersonian University", "antimony: both bodies ✓ · tapioca ✓ · bottle ✓", "aconite: not found by chemistry"], circle="not found by chemistry", foot="our card"), I("lab_photo")],
"44": [I("penny_title"), D("PENNY'S TONGUE", ["\"a peculiar benumbing", "and tingling sensation\""], hi="benumbing", foot=PA), I("aconite_plant")],
"45": [D("PENNY & ADAMS · 1865", ["\"the unreliable and altogether inconclusive", "character of all known processes", "in chemistry\""], hi="altogether inconclusive", foot=PA), I("lab_four"), B("ONE BOTTLE", "too precious to waste")],
"46": [D("35 EXPERIMENTS RECORDED", ["9 · genuine Battley's", "8 · Fleming's aconite", "13 · mixtures in known proportions", "5 · the liquid from her bottle"], circle="5 · the liquid from her bottle", foot=PA), I("penny_title"), B("35", "experiments")],
"47": [D("WHAT THEY SAW", ["genuine Battley's: stillness, drowsiness", "aconite: restlessness, twitching of the lips,", "convulsions, death"], hi="twitching of the lips", foot=PA), D("CONCLUSIONS", ["1st. … contained a poisonous substance.", "2nd. … that poisonous substance was aconite."], circle="aconite", foot=PA), I("aconite_plant")],
"48": [I("maclagan_etching"), D("EDINBURGH · THE DEMONSTRATION", ["Penny, before Christison, Maclagan,", "Littlejohn and Gamgee · 4 experiments", "\"a very great influence… on the jury\""], hi="a very great influence", foot="our card"), I("lab_photo")],
"49": [B("ANALYSIS", "what did the experiments prove?"), D("WHAT THEY PROVED", ["proved: the bottle held aconite", "not proved: aconite in either body"], circle="not proved", foot="our analysis · interpretation"), I("penny_title")],
"50": [D("DR MacLEOD · 11 JULY 1865", ["\"There is little doubt, from the evidence,", "that Mrs. Taylor died from opium.\""], hi="died from opium", foot="as quoted · our typed transcription"), D("WHAT CARRIED THE VERDICT", ["antimony · the purchases · the false statements", "the aconite: a narrower proof"], circle="antimony", foot="our analysis"), I("arsenic_demo")],
"51": [I("trial_engraving"), I("inglis"), D("HIGH COURT OF JUSTICIARY · EDINBURGH", ["opened 3 July 1865", "plea: not guilty", "no witness saw him give either poison"], hi="not guilty", foot="our card")],
"52": [I("solicitor_general"), I("rutherfurd_clark"), D("THE DEFENCE", ["called no medical witness", "pointed at Mary McLeod —", "who was never charged"], circle="never charged", foot="our card")],
"53": [I("trial_engraving"), D("THE VERDICT · 7 JULY 1865", ["\"The jury unanimously find the prisoner", "guilty of both charges as libelled.\""], hi="guilty of both charges", foot=NB), B("GUILTY", "both charges")],
"54": [I("pritchard"), D("CONFESSIONS I & II", ["I · chloroform · names Mary McLeod · believed false", "II · 11 July · denies killing Mrs Taylor", "aconite added \"after her death\""], circle="believed false", foot="our card · " + NB)],
"55": [D("CONFESSION III · 19 JULY 1865", ["\"I alone, not Mary M'Leod,", "poisoned my wife in the way brought out", "in the evidence at my trial.\""], hi="I alone, not Mary M'Leod", foot=NB), I("signature"), I("pritchard_seated")],
"56": [F + "crowd.mp4", I("clyde"), D("FRIDAY 28 JULY 1865", ["South Prison, facing Glasgow Green", "crowd \"it is said, of 100,000\" ⚠", "the last public execution in Glasgow"], circle="the last public execution in Glasgow", foot="our card · " + NB)],
"57": [LETTER, I("penny_title"), D("TWO LEGACIES", ["what a doctor owes a patient he fears is poisoned", "a poison shown by what it does"], hi="by what it does", foot="our summary")],
"58": [D("IN MEMORY", ["Jane Taylor · aged 70 · died 25 February 1865", "Mary Jane Pritchard · aged 38 · died 18 March 1865"], foot="in memory"), I("mrs_taylor"), I("mrs_pritchard"), T("PRECINCT ARCHIVE", "in memory of Jane Taylor and Mary Jane Pritchard")],
}
CH = {"01": "Cold open", "04": "The doctor of Sauchiehall Street", "09": "Two ounces of tartar emetic", "13": "Mrs Taylor",
      "23": "The certificate", "26": "Why did Paterson stop?", "30": "Mary Jane", "37": "The anonymous letter",
      "40": "The analysts", "44": "The rabbit experiments", "51": "Edinburgh, July 1865", "56": "Glasgow Green"}
FOG = {"05", "16", "21", "30", "38", "42", "56"}
vdir = os.path.dirname(os.path.abspath(__file__))
DEF = I("pritchard")
beats = []
for b in json.load(open(f"{vdir}/beats.json")):
    i = b["id"]; shots = list(S[i])
    have = lambda v: isinstance(v, dict) or os.path.exists(f"{vdir}/{v}")
    missing = [v for v in shots if not have(v)]
    if missing: print("missing", i, missing)
    shots = [v for v in shots if have(v)] or [DEF]
    caps = {v: CAP[os.path.basename(v)[:-4]] for v in shots if isinstance(v, str) and os.path.basename(v)[:-4] in CAP}
    caps.update({k: v for k, v in FCAP.items() if k in shots})
    first_img = next((v for v in shots if isinstance(v, str) and v.startswith("assets/img")), DEF)
    e = {"id": i, "visual": first_img, "motion": ["in", "left", "out", "right"][int(i) % 4], "fallback": DEF,
         "shots": shots, "captions": caps}
    if i in CH and i != "01": e["pause_before"] = 1.4
    if i in FOG: e["fog"] = 0.5
    beats.append(e)
json.dump({"music_db": -23, "chapters": CH, "beats": beats}, open(f"{vdir}/edit.json", "w"), indent=1)
print(len(beats), "beats;", sum(isinstance(v, dict) and v["anim"]["kind"] == "doc" for b in beats for v in b["shots"]), "docs;",
      sum(isinstance(v, str) and "footage" in v for b in beats for v in b["shots"]), "footage shots;",
      len({v for b in beats for v in b["shots"] if isinstance(v, str) and "img" in v}), "distinct images")
