"""Builds edit.json for the Radlett murder / Thurtell and Hunt (v2 live style). Run: python3 videos/thurtell/make_edit.py"""
import json, os
I = lambda n: f"assets/img/{n}.jpg"
NBT = "Trial of Thurtell and Hunt (Notable British Trials, 1920) · Internet Archive"
NB = "NBT 1920 · our typed transcription"
EG = "Egan's Account (1824) · our typed transcription"
EGAN = "Pierce Egan's Account of the Trial (1824) · Wellcome Collection"
FAT = "The Fatal Effects of Gambling (1824) · Wellcome Collection"
def D(head, lines, hi="", circle="", foot="our card"):
    return {"anim": {"kind": "doc", "head": head, "lines": lines, "hi": hi, "circle": circle, "foot": foot}}
def B(text, sub=""): return {"anim": {"kind": "big", "text": text, "sub": sub}}
def T(text, sub): return {"anim": {"kind": "title", "text": text, "sub": sub}}
F = "assets/footage/"
CAP = {
 "court_sketch": "Hunt, Probert and Thurtell, from a sketch taken in court · engraving by White · Wellcome Collection",
 "egan_portraits": f"Probert, Hunt and Thurtell · {EGAN}",
 "nbt_thurtell": f"John Thurtell, after a pencil sketch by William Mulready · {NBT}",
 "nbt_hunt": f"Joseph Hunt, after a pencil sketch by William Mulready · {NBT}",
 "nbt_probert": f"William Probert, after a sketch by William Mulready · {NBT}",
 "nbt_cottage": f"Gill's Hill Cottage, after a contemporary lithograph · {NBT}",
 "nbt_execution": f"the execution of John Thurtell, after a contemporary lithograph · {NBT}",
 "nbt_plan_cottage": f"plan of Gill's Hill Cottage and grounds, 1824 · {NBT}",
 "nbt_plan_roads": f"plan of the roads about Radlett, 1824 · {NBT}",
 "fatal_p8": f"John Thurtell · {FAT}", "fatal_p121": f"William Probert · {FAT}",
 "fatal_p9": f"title page · {FAT}",
 "fatal_p81": f"Elstree church and the grave of Weare · {FAT}",
 "fatal_p95": f"the pond in which the body of Weare was found · {FAT}",
 "fatal_p202": f"a night scene in the lanes, with lantern and horse · {FAT}",
 "fatal_p213": f"the pond in Probert's garden · {FAT}",
 "fatal_p372": f"the execution at Hertford · {FAT}",
 "fatal_p394": f"a London gaming house · {FAT}",
 "egan_p58": f"the court house at Hertford during the trial · {EGAN}",
 "egan_p61": f"the pond at Elstree in which the body was found · {EGAN}",
 "egan_p68": f"the scene of the murder, with the gig in the lane · {EGAN}",
 "egan_p76": f"the pond in the garden · {EGAN}",
 "egan_p115": f"Hertford, 1824 · {EGAN}",
 "hist_court": "the Crown Court at Hertford, at the moment the prisoners were brought up · A Complete History (1824) · Wellcome Collection",
 "hist_title": "A Complete History … of the Murder of Mr. Weare (1824), title page · Wellcome Collection",
 "thurtell_head": "the head of John Thurtell after his hanging · pen drawing by J. Wentzell, 1824 · Wellcome Collection",
 "surrey_bill": "a Surrey Theatre playbill, 1820s (not The Gamblers) · illustrative · Wellcome Collection",
 "billiards": "a billiard room · lithograph · illustrative · Wellcome Collection",
 "bow_street": "a witness at Bow Street · etching · illustrative · Wellcome Collection",
 "newgate_yard": "Newgate prison yard · wood engraving · illustrative · Wellcome Collection",
 "london_street": "a crowded London street · etching by G. Cruikshank, 1812 · illustrative · Wellcome Collection",
}
FCAP = {F + "horse_cab.mp4": "a horse and carriage, 1897 · illustrative · Library of Congress",
        F + "crowd.mp4": "a crowd, 1901 · illustrative · Library of Congress",
        F + "racecourse.mp4": "a racecourse crowd, 1897 · illustrative · Library of Congress",
        F + "carriage.mp4": "a carriage in the street, 1910 · illustrative · Library of Congress"}
PARK = D("MR JUSTICE PARK · SUMMING-UP", ["\"…if they are not checked,", "I tremble for the fate", "of our country.\""], hi="I tremble", foot=NB)
PLAY = D("SURREY THEATRE · 17 NOVEMBER 1823", ["\"The Gamblers\"", "a new piece · a crowded house", "the accused not yet tried"], circle="not yet tried", foot="our card · Fenton's affidavit, " + EG)
S = {
"01": [I("surrey_bill"), PLAY, I("egan_p68")],
"02": [D("WILLIAM WEARE", ["gambler · Lyon's Inn, London", "killed 24 October 1823"], foot="our name card · no portrait known"), D("THE PAPERS · NOVEMBER 1823", ["\"a supposed confession of Hunt", "has been published\""], hi="confession", foot=NB), PARK],
"03": [I("court_sketch"), I("egan_p68"), T("PRECINCT ARCHIVE", "Hertfordshire · 1823")],
"04": [I("fatal_p8"), D("JOHN THURTELL", ["son of a Norwich merchant", "ex-marine · prize-fight promoter"], foot="our name card"), F + "racecourse.mp4"],
"05": [I("billiards"), D("JOHN PAYNE COLLIER ON WEARE", ["\"He was a regular blackleg\""], circle="blackleg", foot=NB), I("fatal_p394")],
"06": [D("THE THURTELLS · 1823", ["fire at Watling Street", "the County Fire Office sues", "about £900 in bills falling due"], circle="about £900", foot="our card · NBT 1920"), I("london_street"), F + "carriage.mp4"],
"07": [I("nbt_hunt"), D("JOSEPH HUNT", ["singer · about 26", "former landlord · left in debt"], foot="our name card"), I("egan_portraits")],
"08": [I("fatal_p121"), D("WILLIAM PROBERT", ["wine merchant · out of a debtors' prison", "Gill's Hill cottage · £35 a year"], hi="£35 a year", foot="our name card"), I("nbt_cottage"), I("nbt_plan_roads")],
"09": [B("ANALYSIS", "what was the motive?"), D("AS REPORTED IN HUNT'S STATEMENT", ["\"…robbed me of £300", "at blind hookey.\"", "the only source: Thurtell's words"], circle="the only source", foot=NB + " · interpretation"), I("fatal_p394")],
"10": [I("billiards"), D("THURSDAY 23 OCTOBER 1823", ["Rexworthy's billiard rooms", "Spring Gardens", "\"a few days' shooting\""], hi="a few days' shooting", foot=NB)],
"11": [D("FRIDAY 24 OCTOBER · A PAWNBROKER", ["a pair of pistols sold", "\"a tall man and a shorter one\""], circle="a pair of pistols", foot=NB), I("london_street"), I("fatal_p8")],
"12": [F + "horse_cab.mp4", I("fatal_p202"), I("nbt_plan_roads")],
"13": [I("egan_p68"), D("GILL'S HILL LANE", ["near Probert's cottage", "about 8 p.m. · 24 October"], foot="our card")],
"14": [D("PROBERT'S EVIDENCE", ["\"I don't want him now,", "for I have done the trick.\""], hi="done the trick", foot=NB), I("nbt_cottage")],
"15": [I("nbt_cottage"), D("MRS PROBERT'S EVIDENCE", ["supper · Hunt sang", "a gold chain", "\"put round my neck\""], hi="put round my neck", foot=NB), I("egan_portraits")],
"16": [I("fatal_p213"), I("egan_p76"), I("nbt_plan_cottage"), D("GILL'S HILL → HILL'S SLOUGH", ["the body moved by gig", "about 2 miles"], circle="about 2 miles", foot="our map card · NBT 1920")],
"17": [I("fatal_p202"), D("SATURDAY 25 OCTOBER 1823", ["6.10 a.m. · Gill's Hill Lane"], foot="our card"), I("egan_p68")],
"18": [D("JOHN HARRINGTON · RICHARD HUNT", ["labourers, Aldenham", "mending the lane from 6 a.m.", "Richard Hunt: no relation"], foot="our name card"), I("nbt_plan_roads")],
"19": [D("HARRINGTON'S EVIDENCE", ["\"…and then grabbled", "in the hedge.\""], circle="grabbled", foot=NB), D("THE TALL MAN'S STORY", ["\"capsized out of his gig\"", "\"lost his penknife", "and a handkerchief\""], hi="capsized out of his gig", foot=NB), I("egan_p68")],
"20": [I("egan_p68"), D("IN THE LANE", ["≈ 8 a.m. · a penknife, in the ruts", "≈ 10 a.m. · a pistol, in the brambles"], circle="a pistol", foot="our card · NBT 1920"), B("A PISTOL", "among the brambles")],
"21": [D("CHARLES NICHOLLS", ["farmer, Batler's Green, Aldenham", "takes the pistol and the knife"], foot="our name card"), D("HARRINGTON'S EVIDENCE", ["\"…a good job I had done", "in mending the road.\""], hi="mending the road", foot=NB), I("fatal_p121")],
"22": [D("TUESDAY 28 OCTOBER 1823", ["Watford petty sessions", "informant: Charles Nicholls", "\"singular circumstances\""], hi="singular circumstances", foot=NB), I("bow_street")],
"23": [D("HERTFORDSHIRE · 1823", ["no paid police", "unpaid parish constables only"], circle="no paid police", foot="our card"), I("bow_street"), F + "carriage.mp4"],
"24": [I("london_street"), D("RUTHVEN'S ACCOUNT", ["\"John, my boy, I want you.\"", "\"What do you want, George?\""], hi="I want you", foot=NB)],
"25": [D("RUTHVEN'S SEARCH · 29 OCTOBER", ["coat pocket: a pistol", "a handkerchief marked with blood", "a shirt · a coat · blood on the cuffs"], circle="a pistol", foot=NB), I("fatal_p8"), I("nbt_hunt")],
"26": [D("ONE PAIR", ["pistol 1 · found in the lane, 25 Oct", "pistol 2 · Thurtell's pocket, 29 Oct"], circle="one pair", foot="our diagram"), B("ONE PAIR", "two pistols"), I("court_sketch")],
"27": [D("THE PROBLEM", ["no body", "the belief: thrown into the Thames"], circle="no body", foot="our card · NBT 1920"), F + "carriage.mp4"],
"28": [I("nbt_hunt"), D("MR NOEL · WEARE'S SOLICITOR", ["\"without authority,", "promised him his life\""], hi="without authority", foot=NB)],
"29": [I("egan_p61"), I("fatal_p95"), D("TWO DAYS", ["Tue 28 · the magistrates hear", "Wed 29 · arrests", "Thu 30 · the body found"], circle="Thu 30", foot="our timeline · interpretation")],
"30": [D("RUTHVEN'S ACCOUNT", ["\"Give us a song,\" said Thurtell", "\"Is it possible that these men", "are murderers?\""], hi="Give us a song", foot=NB), I("egan_portraits")],
"31": [I("fatal_p121"), D("PROBERT AT THE INQUEST", ["\"I never saw the man;", "I never knew the man\""], hi="I never saw the man", foot=NB), I("egan_p61")],
"32": [D("THE PAPERS · NOVEMBER 1823", ["THE MURDER OF MR. WEARE", "CONFESSION OF HUNT", "FURTHER PARTICULARS"], hi="CONFESSION OF HUNT", foot="illustrative headlines · our card"), I("hist_title"), F + "crowd.mp4"],
"33": [D("COURT OF KING'S BENCH", ["a rule against three publishers", "\"calculated to pervert", "the course of justice\""], circle="pervert", foot=NB), I("nbt_cottage"), I("fatal_p9")],
"34": [I("surrey_bill"), D("FENTON'S AFFIDAVIT", ["\"…to witness the performance", "of the said spectacle,", "called The Gamblers\""], circle="spectacle", foot=EG)],
"35": [D("CHITTY'S MOTION · 19 NOV 1823", ["\"…the identical horse and gig\"", "⚠ a claim in court · never tested"], hi="the identical horse and gig", foot=NB + " · App. III"), I("fatal_p202"), F + "horse_cab.mp4"],
"36": [D("FENTON'S AFFIDAVIT", ["\"…appears to exculpate one", "of the supposed murderers", "at the expense of the other two\""], circle="exculpate", foot=EG), I("court_sketch"), I("egan_portraits")],
"37": [D("24 NOVEMBER 1823", ["rule absolute · play withdrawn", "\"promptly resumed", "after the conviction\""], hi="promptly resumed", foot=NB), I("surrey_bill")],
"38": [I("egan_p115"), D("HERTFORD · 4 DECEMBER 1823", ["Mr Justice Park", "grand jury foreman: William Lamb,", "later Lord Melbourne"], hi="Lord Melbourne", foot="our card · NBT 1920")],
"39": [D("PROBERT AS KING'S EVIDENCE", ["\"…thought essential", "to the ends of justice\""], circle="essential", foot=NB), I("egan_p58")],
"40": [I("nbt_probert"), D("WILLIAM PROBERT", ["admitted King's evidence", "never tried for the murder", "of William Weare"], hi="never tried", foot="our name card")],
"41": [B("ANALYSIS", "why Probert, not Hunt?"), D("THE CROWN'S REASONS", ["Hunt's confession: reservations", "Mrs Probert could then testify"], hi="Mrs Probert could then testify", foot=NB + " · citing the Times"), D("THE BARGAIN", ["Hunt: named the pond", "Probert: helped hide the body"], circle="named the pond", foot="our card · interpretation")],
"42": [I("nbt_hunt"), D("HUNT'S DEFENCE", ["\"Who can confide", "in promises hereafter?\""], hi="promises", foot=NB)],
"43": [D("5 DECEMBER 1823", ["\"the libels in the papers\"", "\"the infamous performance\"", "trial adjourned to January"], circle="adjourned", foot=NB), D("TIMELINE", ["24 Oct · the murder", "17 Nov · the play", "6 Jan · the trial"], foot="our timeline")],
"44": [I("hist_court"), D("HERTFORD · 6 JANUARY 1824", ["for Hunt: Mr Thesiger", "for the Crown: Mr Gurney", "\"crowded to excess\""], hi="crowded to excess", foot="our card · NBT 1920"), I("egan_p58")],
"45": [I("court_sketch"), D("THE CROWN'S WITNESSES", ["Probert · Mrs Probert", "John Harrington · George Ruthven"], circle="Probert", foot="our card")],
"46": [I("nbt_thurtell"), D("THURTELL'S DEFENCE", ["\"…not alone daily, but I may say", "hourly, by the public journals\""], hi="hourly", foot=NB)],
"47": [D("THURTELL TO THE JURY", ["\"Beware then, gentlemen,", "of preconceived opinions;", "beware of an anticipated verdict!\""], circle="anticipated", foot=NB), I("hist_court")],
"48": [I("egan_p58"), PARK],
"49": [B("ANALYSIS", "was the trial unfair?"), D("PRINTED BEFORE TRIAL", ["Hunt's confession", "the inquest evidence · the play"], foot="our analysis · interpretation"), D("PROVED AT TRIAL", ["the pair of pistols · the blood", "Weare's things at Hunt's lodgings", "the pond"], circle="the pair of pistols", foot="our analysis · interpretation")],
"50": [D("7 JANUARY 1824", ["the jury out twenty minutes", "\"the foreman was in tears\"", "guilty · both men"], hi="the foreman was in tears", foot=NB), B("GUILTY", "Thurtell and Hunt"), I("court_sketch")],
"51": [D("THE OBJECTION", ["6 January: the Epiphany", "\"a dies non like a Sunday\"", "overruled"], circle="overruled", foot=NB), I("london_street"), F + "crowd.mp4"],
"52": [I("nbt_execution"), I("thurtell_head"), D("JOHN THURTELL", ["hanged at Hertford", "Friday 9 January 1824"], foot="our card")],
"53": [I("nbt_hunt"), D("JOSEPH HUNT", ["reprieved · transported for life", "Countess of Harcourt · March 1824"], hi="transported for life", foot="our card · NBT 1920")],
"54": [I("nbt_probert"), D("WILLIAM PROBERT", ["Old Bailey · April 1825", "a mare valued at £25", "hanged 20 June 1825"], circle="hanged 20 June 1825", foot="our card · NBT 1920"), I("newgate_yard")],
"55": [D("JOSEPH HUNT · NEW SOUTH WALES", ["assigned servant at Bathurst, 1837", "⚠ later accounts: married,", "a constable, died 1861 — reportedly"], circle="reportedly", foot="Home Office records · NBT 1920"), I("nbt_hunt")],
"56": [D("TWO RECORDS", ["\"…and then grabbled in the hedge\"", "\"I tremble for the fate of our country\""], hi="grabbled", foot="our card"), I("egan_p68"), I("hist_court")],
"57": [I("fatal_p81"), D("IN MEMORY", ["William Weare", "killed in Gill's Hill Lane, 24 October 1823", "buried at Elstree"], foot="in memory"), T("PRECINCT ARCHIVE", "in memory of William Weare")],
}
CH = {"01": "Cold open", "04": "Three men with nothing to lose", "10": "A few days' shooting", "17": "The road-menders",
      "22": "Magistrates and a Bow Street man", "27": "The pond", "32": "Tried in print", "34": "The Gamblers",
      "38": "King's evidence", "44": "Hertford, January 1824", "49": "Was it fair?", "52": "Three fates"}
FOG = {"12", "13", "16", "17", "20", "29", "57"}
vdir = os.path.dirname(os.path.abspath(__file__))
DEF = I("court_sketch")
beats = []
for b in json.load(open(f"{vdir}/beats.json")):
    i = b["id"]; shots = list(S[i])
    have = lambda v: isinstance(v, dict) or os.path.exists(f"{vdir}/{v}")
    missing = [v for v in shots if not have(v)]
    if missing: print("missing", i, missing)
    for v in shots:
        if isinstance(v, dict) and v["anim"]["kind"] == "doc":
            for l in v["anim"]["lines"] + [v["anim"]["head"]]:
                if len(l) > 44: print("long line", i, l)
        if isinstance(v, dict) and v["anim"]["kind"] == "big" and len(v["anim"]["text"]) > 12: print("big too long", i)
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
