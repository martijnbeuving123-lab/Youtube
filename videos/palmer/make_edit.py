"""Builds edit.json for William Palmer (v2 live style). Run: python3 videos/palmer/make_edit.py"""
import json, os
I = lambda n: f"assets/img/{n}.jpg"
OB = "Old Bailey Proceedings, t18560514-490 · our typed transcription"
TR = "1856 trial report (Ward & Lock) · our typed transcription"
def D(head, lines, hi="", circle="", foot=OB):
    return {"anim": {"kind": "doc", "head": head, "lines": lines, "hi": hi, "circle": circle, "foot": foot}}
def B(text, sub=""): return {"anim": {"kind": "big", "text": text, "sub": sub}}
def T(text, sub): return {"anim": {"kind": "title", "text": text, "sub": sub}}
F = "assets/footage/"
IL = "Illustrated Life and Career of William Palmer of Rugeley (1856) · Wellcome Collection"
CAP = {
 "palmer_cover": "William Palmer · engraving on a trial report, 1856 · Wellcome Collection",
 "palmer_portrait": "William Palmer · engraving, 1856 · Wellcome Collection",
 "palmer_dock": "William Palmer in the dock · engraving, 1856 · Wellcome Collection",
 "taylor_1868": "Dr Alfred Swaine Taylor · photograph by Ernest Edwards, 1868 · Wellcome Collection",
 "taylor_photo": "Dr Alfred Swaine Taylor · photograph · Wellcome Collection",
 "verbatim_title": "The Queen v. Palmer · verbatim report, 1856 · Wellcome Collection",
 "trial_title": "Trial of William Palmer · Central Criminal Court, 14 May 1856 · Wellcome Collection",
 "lastmoments_c": "the coroner's letter to The Times, 1856 · Wellcome Collection",
 "stafford_gaol": f"the gateway of Stafford Gaol · {IL}",
 "rugeley_town": f"Rugeley · {IL}",
 "il54_c": f"a racehorse and jockey · illustrative · {IL}",
 "il87_c": f"two men at an inn fireside · contemporary illustration · {IL}",
 "il91_c": f"a night street in Rugeley · contemporary illustration · {IL}",
 "il67_c": f"a betting room · contemporary illustration · {IL}",
 "il66_c": f"a man reads a note · contemporary illustration · {IL}",
 "il70_c": f"the crowded court · contemporary illustration · {IL}",
 "il78_c": f"a racing stable · illustrative · {IL}",
 "il119_c": f"William Palmer's Private Diary for 1855 · printed from the Crown's copy · {IL}",
 "il31_c": f"a man at his papers · contemporary illustration · {IL}",
 "il103_c": f"the drawing room of Palmer's house, Rugeley · contemporary illustration · {IL}",
 "il50_c": f"a fall at the races · illustrative · {IL}",
}
S = {
"01": [B("A PUSH", "the post-mortem · Talbot Arms, Rugeley · 26 November 1855"), I("il91_c"), D("DR JOHN HARLAND · EVIDENCE", ["\"a push was given by Palmer\"", "\"Palmer was over them at the same time", "and was smiling\""], hi="smiling")],
"02": [I("palmer_cover"), B("0", "strychnine found in Cook's body by the Crown's analyst"), I("taylor_1868")],
"03": [I("il66_c"), F + "horse_cart.mp4", I("verbatim_title"), T("PRECINCT ARCHIVE", "Rugeley · 1855")],
"04": [T("THE DOCTOR ACROSS THE STREET", "Rugeley · 1855"), I("rugeley_town"), D("MARKET STREET, RUGELEY", ["the Talbot Arms", "across the road: William Palmer's house"], circle="across the road", foot="our place card"), I("il103_c")],
"05": [I("palmer_portrait"), D("WILLIAM PALMER", ["b. 6 August 1824, Rugeley", "qualified as a doctor, 1846", "horse owner · gambler", "aged 31 at his trial"], hi="gambler", foot="our name card · trial record")],
"06": [F + "racecourse.mp4", I("il54_c"), D("JOHN PARSONS COOK", ["a racing man", "owner of the mare Polestar", "friend of Palmer"], circle="Polestar", foot="our name card · trial record")],
"07": [I("il87_c"), D("ISHMAEL FISHER · EVIDENCE", ["\"It burns my throat dreadfully\"", "\"There is nothing in it\""], hi="burns my throat")],
"08": [D("ISHMAEL FISHER · EVIDENCE", ["very sick", "\"he thought that d—d Palmer had dosed him\"", "between 700 l. and 800 l."], hi="dosed him", circle="700 l."), B("£700–£800", "Cook's winnings, as Fisher recalled")],
"09": [I("rugeley_town"), D("THE LAST WEEK", ["Thu 15 Nov · Cook takes a room at the Talbot Arms"], circle="Talbot Arms", foot="our timeline"), I("palmer_portrait")],
"10": [I("il31_c"), D("A BILL OF EXCHANGE", ["drawn by William Palmer", "accepted \"Sarah Palmer\""], circle="\"Sarah Palmer\""), D("PALMER'S BANK ACCOUNT", ["19 Nov 1855 · balance £9 6s"], hi="£9 6s"), I("il119_c")],
"11": [D("BANK CLERK STRAWBRIDGE · EVIDENCE", ["\"None of these acceptances,", "purporting to be the signature of Sarah Palmer,", "are in her handwriting\""], hi="None of these acceptances"), I("palmer_dock")],
"12": [D("SUSPICIONS · NEVER TRIED", ["Ann (Annie) Palmer, his wife · d. 29 Sept 1854, aged 27 · insured", "Walter Palmer, his brother · d. 16 Aug 1855 · insured", "infant children · died 1851–1854"], circle="NEVER TRIED", foot="never put to a jury"), I("il103_c")],
"13": [D("FRI 16 · SAT 17 · SUN 18 NOVEMBER", ["coffee · broth from across the road", "\"You must go and fetch the broth,", "he must have it\" · Elizabeth Mills"], hi="he must have it"), I("rugeley_town")],
"14": [D("ELIZABETH MILLS · CHAMBERMAID", ["\"I suppose I drank about two table spoonfuls…", "I was sick violently all the afternoon\""], hi="sick violently"), I("il91_c")],
"15": [T("A MONDAY IN LONDON", "19 November 1855"), F + "train.mp4", I("il67_c"), D("GEORGE HERRING · EVIDENCE", ["\"Pay Padwick 350 l.", "and Pratt 450 l.\""], circle="Pratt 450 l.")],
"16": [I("il91_c"), D("CHARLES NEWTON · EVIDENCE", ["assistant to Mr Salt, surgeon, Rugeley", "Monday 19 November · about 9 pm", "3 grains · strychnia"], circle="3 grains · strychnia"), I("palmer_portrait")],
"17": [D("ELIZABETH MILLS · EVIDENCE", ["\"I cannot lie down,", "I shall suffocate if I lie down;", "oh! fetch Mr. Palmer\""], hi="fetch Mr. Palmer"), I("rugeley_town")],
"18": [D("ELIZABETH MILLS · EVIDENCE", ["stiff", "jumping or jerking", "the balls of both his eyes very much projected", "snapped… at the spoon"], hi="jumping or jerking", circle="snapped"), I("il66_c")],
"19": [D("ELIZABETH MILLS · EVIDENCE", ["\"Oh, doctor, I shall die!\"", "\"Oh, my lad, you won't\""], hi="I shall die"), I("palmer_dock")],
"20": [I("rugeley_town"), D("JOSEPH ROBERTS · EVIDENCE", ["apprentice, Mr Hawkins, druggist, Rugeley", "Tuesday 20 November · 11–12 o'clock"], circle="Tuesday 20 November"), I("palmer_portrait")],
"21": [D("JOSEPH ROBERTS · SOLD TO PALMER", ["6 grains strychnia", "2 drachms Battley's solution of opium"], hi="6 grains strychnia"), B("3 + 6 = 9", "grains of strychnia · Monday and Tuesday")],
"22": [B("ANALYSIS", "weighing the witnesses"), D("NEWTON AND ROBERTS", ["against Palmer: two separate sales", "for the defence: Newton said nothing", "of the 3 grains at the inquest"], hi="two separate sales", circle="said nothing", foot="our summary"), I("palmer_dock")],
"23": [D("WILLIAM HENRY JONES", ["surgeon, Lutterworth", "Cook's friend", "arrived Tue 20 November"], foot="our name card · trial record"), I("rugeley_town")],
"24": [D("WILLIAM HENRY JONES · EVIDENCE", ["\"Raise me up,", "or I shall be suffocated\""], hi="Raise me up"), B("21 NOVEMBER 1855", "John Parsons Cook dies at the Talbot Arms")],
"25": [T("A STEPFATHER ASKS", "23 November 1855"), D("WILLIAM VERNON STEVENS", ["Cook's stepfather", "arrives Fri 23 November", "cause of death given: apoplexy"], circle="apoplexy", foot="our name card · trial record"), I("palmer_portrait")],
"26": [D("THE POST-MORTEM · MONDAY 26 NOVEMBER", ["Devonshire · opening the body", "Newton · assisting", "Palmer · Bamford · Harland"], circle="Palmer", foot="from Dr Harland's evidence"), I("rugeley_town")],
"27": [D("DR JOHN HARLAND · EVIDENCE", ["\"a push was given by Palmer\"", "\"Do not do that\"", "\"Palmer was over them at the same time", "and was smiling\""], hi="a push was given", circle="smiling"), I("palmer_cover")],
"28": [B("THE JAR", "tied over with two bladders · sealed"), D("DR HARLAND · EVIDENCE", ["\"They will not hang us yet\"", "\"It is here; I thought it would be more", "convenient for you to take away\""], hi="They will not hang us yet")],
"29": [F + "horse_cart.mp4", D("JAMES MYATT · POSTBOY · EVIDENCE", ["\"Do you think you could upset them?\"", "a 10 l. note for me"], hi="upset them", circle="10 l."), I("rugeley_town")],
"30": [B("ANALYSIS", "what the bribe meant"), D("SERJEANT SHEE · CROSS-EXAMINATION", ["\"10 l. to upset him\"", "the jars — or Stevens?"], circle="or Stevens?", foot="our summary of the cross-examination"), I("palmer_dock")],
"31": [T("GUY'S HOSPITAL", "December 1855"), I("taylor_1868"), D("DR ALFRED SWAINE TAYLOR", ["lecturer in medical jurisprudence, Guy's Hospital", "author of the standard treatise on poisons", "with Dr George Owen Rees"], hi="treatise on poisons", foot="our name card")],
"32": [D("SAMUEL CHESHIRE · POSTMASTER, RUGELEY", ["\"I told Palmer that there were", "no traces of strychnia found\""], hi="no traces of strychnia"), I("il66_c")],
"33": [D("PALMER TO THE CORONER", ["\"My dear Sir… whatever Professor Taylor may say…", "no traces of either strychnia, prussic acid, or opium…", "I hope the verdict… natural causes\""], hi="no traces", circle="natural causes"), I("palmer_portrait")],
"34": [D("INQUEST, RUGELEY · 15 DECEMBER 1855", ["verdict: wilful murder", "William Palmer"], hi="wilful murder", foot="our card"), I("stafford_gaol"), D("ANN PALMER · EXHUMED", ["antimony reported in the organs", "never tried"], circle="never tried", foot="our card · Taylor's report as given at the time")],
"35": [B("ANALYSIS", "contested"), D("CENTRAL CRIMINAL COURT ACT 1856", ["\"Palmer's Act\"", "trial moved from Stafford to London"], hi="Palmer's Act", foot="our typed summary"), F + "train.mp4"],
"36": [T("THE OLD BAILEY", "14 May 1856"), I("trial_title"), I("il70_c"), D("THE COURT", ["Lord Campbell, Lord Chief Justice", "Mr Justice Cresswell · Mr Baron Alderson", "for the Crown: Sir Alexander Cockburn", "for Palmer: Mr Serjeant Shee"], foot="verbatim report title page, 1856")],
"37": [D("THE CROWN'S CHAIN", ["debts and the bills", "Cook's money", "9 grains bought", "the symptoms", "the jar · the postboy · the letter"], circle="the symptoms", foot="our diagram of the Crown's case"), I("palmer_dock")],
"38": [D("DR TAYLOR · HIS RABBITS", ["\"the fore legs are stretched out…", "the head is drawn back…", "the jaws are spasmodically closed\""], hi="jaws are spasmodically closed"), D("ELIZABETH MILLS · COOK", ["stiff", "snapped… at the spoon"], circle="snapped"), I("taylor_photo")],
"39": [D("DR TAYLOR · EVIDENCE · THE JAR", ["\"the most unfavourable condition", "that could possibly be\"", "\"all the contents were gone\"", "\"shaken about in every possible way\""], hi="most unfavourable"), I("taylor_1868")],
"40": [B("2 OF 4", "rabbits killed with strychnine · none found"), D("DR TAYLOR · FOUR RABBITS", ["1 · found by colour tests", "2 · bitter taste only", "3 · nothing", "4 · nothing"], circle="nothing")],
"41": [D("TAYLOR AND REES", ["\"I believe that the pills on the Monday night", "and the Tuesday night contained strychnia\"", "Rees: enough strychnia to destroy life…", "without my being able to discover it after death"], hi="contained strychnia"), I("taylor_photo")],
"42": [T("THE DEFENCE", "Mr Serjeant Shee"), D("MR SERJEANT SHEE · FOR PALMER", ["\"I commenced his defence with an", "entire conviction of his innocence\""], hi="entire conviction", foot=TR), I("palmer_dock")],
"43": [D("FOR THE DEFENCE", ["William Herapath, Bristol", "Dr Nunneley · Dr Letheby", "if it was there, it would be found"], circle="it would be found", foot="their evidence, as summarised by the Crown and the judge"), I("il70_c")],
"44": [D("SIR ALEXANDER COCKBURN · REPLY", ["\"Why should he be desirous of knowing", "whether strychnine, above all things,", "had been found in the stomach?\""], hi="above all things", foot=TR), I("palmer_portrait")],
"45": [D("LORD CAMPBELL · SUMMING UP", ["\"the only evidence we have in this case", "that there is no strychnine", "is that it was not discovered\""], hi="it was not discovered", foot=TR), I("verbatim_title")],
"46": [B("ANALYSIS", "what historians dispute"), D("ON THE SCALES", ["no strychnine found · Newton's late evidence", "against", "symptoms · 9 grains · debts · the jar · the letter"], circle="against", foot="our summary"), I("palmer_dock")],
"47": [B("GUILTY", "Tuesday 27 May 1856 · aged 31"), D("LORD CAMPBELL · THE SENTENCE", ["\"Whether this be the first and only offence", "of this sort which you have committed", "is certainly known only to God\""], hi="known only to God", foot=TR)],
"48": [T("STAFFORD", "14 June 1856"), I("stafford_gaol"), F + "crowd.mp4", B("ABOUT 30,000", "contemporary estimates of the crowd")],
"49": [D("REPORTED · NOT IN THE TRIAL RECORD", ["\"The Lord Chief Justice summed up", "for poisoning by strychnine.\""], hi="for poisoning by strychnine", foot="reported at the time; attributed"), B("LEGEND", "\"Are you sure it's safe?\" · no reliable source"), I("stafford_gaol")],
"50": [D("NEVER TRIED", ["Annie Palmer · Walter Palmer", "infant children · others"], circle="NEVER TRIED", foot="suspicions and inquest findings, never tested by a trial jury"), I("il103_c")],
"51": [T("A POISON NEVER FOUND", "what the case left behind"), D("TWO ROUTES TO A VERDICT", ["A · poison found in the body → guilty", "B · symptoms + means + motive + conduct → guilty"], hi="B · symptoms", foot="our diagram · Regina v. Palmer, 1856"), I("verbatim_title")],
"52": [I("taylor_photo"), D("JEAN SERVAIS STAS · BELGIUM · 1851", ["a method to draw plant poisons", "out of the body"], hi="plant poisons", foot="our reference card"), I("taylor_1868")],
"53": [D("STAFFORDSHIRE SENTINEL · 20 MAY 1946", ["a prescription for opium in Palmer's hand", "on the back: a chemist's bill", "for strychnine and opium"], circle="strychnine", foot="reported 1946, not trial evidence ⚠"), I("il119_c")],
"54": [I("palmer_cover"), D("CHARLES DICKENS · HOUSEHOLD WORDS, 1856", ["\"the greatest villain that ever stood", "in the Old Bailey\""], hi="greatest villain", foot="our typed quotation")],
"55": [I("rugeley_town"), D("JOHN PARSONS COOK", ["died 21 November 1855", "Elizabeth Mills · Lavinia Barnes", "William Henry Jones · James Myatt", "who told the court what they saw"], hi="who told the court", foot="our card"), B("CASE CLOSED", "Rugeley · 1855")],
}
CH = {"01": "The push", "04": "The doctor across the street", "09": "Seven days at the Talbot Arms", "15": "Monday",
      "25": "The jar", "31": "Nothing found", "36": "The Old Bailey", "47": "Verdict", "51": "A poison never found"}
FOG = {"01", "04", "09", "13", "17", "20", "23", "48", "55"}
vdir = os.path.dirname(os.path.abspath(__file__))
FCAP = {F + "horse_cart.mp4": "a horse and carriage, 1897 · illustrative · Library of Congress",
        F + "racecourse.mp4": "a racecourse, 1897 · illustrative · Library of Congress",
        F + "train.mp4": "a train arrives, 1897 · illustrative · Library of Congress",
        F + "crowd.mp4": "a crowd, 1901 · illustrative · Library of Congress"}
beats = []
for b in json.load(open(f"{vdir}/beats.json")):
    i = b["id"]; shots = list(S[i])
    have = lambda v: isinstance(v, dict) or os.path.exists(f"{vdir}/{v}")
    missing = [v for v in shots if not have(v)]
    if missing: print("missing", i, missing)
    shots = [v for v in shots if have(v)] or [I("palmer_portrait")]
    caps = {v: CAP[os.path.basename(v)[:-4]] for v in shots if isinstance(v, str) and os.path.basename(v)[:-4] in CAP}
    caps.update({k: v for k, v in FCAP.items() if k in shots})
    first_img = next((v for v in shots if isinstance(v, str) and v.startswith("assets/img")), I("palmer_portrait"))
    e = {"id": i, "visual": first_img, "motion": ["in", "left", "out", "right"][int(i) % 4], "fallback": I("palmer_portrait"),
         "shots": shots, "captions": caps}
    if i in CH and i != "01": e["pause_before"] = 1.4
    if i in FOG: e["fog"] = 0.5
    beats.append(e)
json.dump({"music_db": -23, "chapters": CH, "beats": beats}, open(f"{vdir}/edit.json", "w"), indent=1)
print(len(beats), "beats;", sum(isinstance(v, dict) and v["anim"]["kind"] == "doc" for b in beats for v in b["shots"]), "docs;",
      sum(isinstance(v, str) and "footage" in v for b in beats for v in b["shots"]), "footage shots;",
      len({v for b in beats for v in b["shots"] if isinstance(v, str) and "img" in v}), "distinct images")
