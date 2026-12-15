"""Builds edit.json for Burke & Hare (v2 live style). Run: python3 videos/burke-hare/make_edit.py"""
import json, os
I = lambda n: f"assets/img/{n}.jpg"
NBT = "NBT = Burke and Hare, ed. W. Roughead (1921) · our typed transcription"
def D(head, lines, hi="", circle="", foot=NBT):
    return {"anim": {"kind": "doc", "head": head, "lines": lines, "hi": hi, "circle": circle, "foot": foot}}
def B(text, sub=""): return {"anim": {"kind": "big", "text": text, "sub": sub}}
def T(text, sub): return {"anim": {"kind": "title", "text": text, "sub": sub}}
F = "assets/footage/"
NB = "Burke and Hare, Notable British Trials (1921)"
CAP = {
 "burke_portrait": "William Burke, sketched in the dock, 1828 · Wellcome Collection",
 "mcdougal_portrait": "Helen McDougal, sketched in the dock, 1828 · Wellcome Collection",
 "burke_mcdougal_trial": "Burke and McDougal on trial, December 1828 · Wellcome Collection",
 "burke_mcdougal_bar": f"Burke and M'Dougal at the bar · contemporary sketch · {NB}",
 "hare_portrait": f"William Hare · contemporary drawing · {NB}",
 "mrs_hare_portrait": f"Margaret Hare and her child · contemporary drawing · {NB}",
 "hare_and_wife": f"Hare and his wife · contemporary drawings · {NB}",
 "daft_jamie": f"James Wilson, 'Daft Jamie' · contemporary print · {NB}",
 "daft_jamie_a": f"James Wilson, 'Daft Jamie' · contemporary print · {NB}",
 "knox_lecturing": f"Dr Robert Knox lecturing · contemporary drawing · {NB}",
 "knox_lecturing_a": f"Dr Robert Knox · contemporary drawing · {NB}",
 "knox_bill_a": f"Bill of Dr Knox's lectures, 1828 · {NB}",
 "knox_bill_b": f"Bill of Dr Knox's lectures, 1828 · {NB}",
 "burkes_house": f"Back view of Burke's house, West Port · {NB}",
 "burkes_house_a": f"Burke's house from the back court · {NB}",
 "burkes_house_b": f"'A. Burke's window · B. back entrance' · {NB}",
 "burkes_room": f"Burke's room · contemporary sketch · {NB}",
 "tanners_close": f"Hare's house in Tanner's Close · {NB}",
 "tanners_close_a": f"Hare's house in Tanner's Close · {NB}",
 "surgeons_square": f"Surgeons' Square in 1829 · {NB}",
 "surgeons_hall": "Surgeons' Hall, Edinburgh · engraving · Wellcome Collection (CC BY 4.0)",
 "grassmarket": "The Grassmarket, Edinburgh · etching · Wellcome Collection",
 "castle_grassmarket": "Edinburgh Castle from the Grassmarket, c.1890 · Library of Congress",
 "grassmarket_1901": "the Grassmarket and the Castle, c.1901 · stereograph · Library of Congress",
 "canongate_tolbooth": "the Canongate Tolbooth, 1861 · Library of Congress",
 "edinburgh_from_castle": "Edinburgh's Old Town from the Castle, c.1900 · Library of Congress",
 "christison_litho": "Robert Christison · lithograph · Wellcome Collection",
 "christison_litho_a": "Robert Christison · lithograph · Wellcome Collection",
 "christison_photo": "Sir Robert Christison in later life · photograph · Wellcome Collection",
 "christison_photo_a": "Sir Robert Christison in later life · photograph · Wellcome Collection",
 "burke_execution": "the execution of Burke, Lawnmarket, 28 January 1829 · print · Wellcome Collection (CC BY 4.0)",
 "burke_execution_crowd": "the crowd at Burke's execution, 1829 · print · Wellcome Collection (CC BY 4.0)",
 "burke_execution_nbt": f"Execution of Burke · contemporary print · {NB}",
 "burke_dissection_a": "silhouettes of Burke and the anatomists, 1829 · Wellcome Collection",
 "anatomy_theatre_a": "an anatomy theatre · watercolour, 1762 · illustrative · Wellcome Collection",
 "verdict_page_a": f"the verdict, as printed in {NB}",
}
S = {
"01": [B("£10 A WEEK", "offered on a stair · West Port, Edinburgh · 1 November 1828"), I("burkes_house_a"), I("tanners_close_a")],
"02": [I("burkes_room"), B("16", "by Burke's confession"), B("1", "proved in court")],
"03": [I("christison_litho_a"), D("ROBERT CHRISTISON · CROSS-EXAMINED", ["\"Nothing more.", "I have stated that distinctly.\""], hi="Nothing more", foot="NBT p.196"), I("hare_portrait"), T("PRECINCT ARCHIVE", "Edinburgh · 1828")],
"04": [T("THE PRICE OF A BODY", "Edinburgh · 1820s"), I("castle_grassmarket"), I("grassmarket"), D("EDINBURGH'S OLD TOWN · 1828", ["Grassmarket · West Port · Tanner's Close", "Surgeons' Square · High Street · Lawnmarket"], circle="Tanner's Close", foot="our place list")],
"05": [I("surgeons_hall"), I("knox_lecturing_a"), D("DR ROBERT KNOX", ["b. 1791 · former army surgeon", "anatomy lecturer · 10 Surgeons' Square", "a class of \"upwards of 400\""], hi="upwards of 400", foot="NBT p.278")],
"06": [I("burke_portrait"), I("hare_portrait"), D("THE WEST PORT · 1827", ["William Burke · b. 1792 · Co. Tyrone · labourer, cobbler", "William Hare · labourer · lodging-house keeper", "Helen McDougal · lived with Burke", "Margaret Hare (Laird)"], circle="lodging-house", foot="our cast list · NBT introduction")],
"07": [I("tanners_close"), D("HARE'S LODGING HOUSE", ["eight beds", "3d a night", "two or three to a bed"], hi="3d a night", foot="NBT p.13"), I("tanners_close_a")],
"08": [I("surgeons_square"), B("£7 10s", "for one body"), D("AT SURGEONS' SQUARE", ["\"…they would be glad to see them again", "when they had another to dispose of.\""], hi="another to dispose of", foot="NBT p.15")],
"09": [B("£7 10s", "against 3d a night"), I("burkes_house_b"), I("tanners_close_a")],
"10": [T("SIXTEEN, BY CONFESSION", "1828"), D("TWO CONFESSIONS", ["official · to the Sheriff · 3 January 1829", "Courant · 21 January 1829 · signed by Burke"], circle="signed by Burke", foot="NBT pp.63, 261–271"), I("burke_portrait")],
"11": [D("BURKE · COURANT CONFESSION", ["\"Hare and the declarant got above him", "and held him down, and by holding his mouth", "suffocated him…\""], hi="holding his mouth", foot="NBT p.15"), I("burkes_room"), I("hare_portrait")],
"12": [I("castle_grassmarket"), D("ABIGAIL SIMPSON", ["from Gilmerton", "11 February 1828", "weekly allowance: eighteenpence"], circle="eighteenpence", foot="NBT p.17"), I("tanners_close_a")],
"13": [B("£10 · £8", "winter · summer"), D("BY BURKE'S ACCOUNT · PER BODY", ["Hare  £6", "Burke  £4", "Mrs Hare  £1 a head"], hi="£1 a head", foot="NBT pp.18, 36"), I("knox_bill_a")],
"14": [I("grassmarket_1901"), D("9 APRIL 1828", ["Mary Paterson · about 18 · lodged in Leith Street", "Janet Brown · her friend"], circle="9 APRIL", foot="NBT introduction"), I("surgeons_square")],
"15": [D("BURKE · OFFICIAL CONFESSION", ["\"…he had purchased it from an old woman", "at the back of the Canongate.\""], hi="old woman", foot="NBT p.28"), D("THE SPRING AND SUMMER OF 1828", ["Effie · a cinder gatherer", "a woman taken from two policemen", "an old woman from Glasgow · her grandson, about 12"], foot="Burke's confessions, NBT"), I("burkes_house_b")],
"16": [I("daft_jamie_a"), D("JAMES WILSON · 'DAFT JAMIE'", ["b. 27 November 1809 · aged 18", "a brass snuffbox", "a spoon"], circle="snuffbox", foot="NBT introduction"), I("daft_jamie")],
"17": [B("ANALYSIS", "two versions of one death"), D("ONE DEATH · TWO VERSIONS", ["newspaper account said to come from Hare: Burke leads", "Burke's confession: the Hares lead", "both: Jamie fought"], hi="both: Jamie fought", foot="Weekly Chronicle, 31 Dec 1828 · NBT"), I("daft_jamie_a")],
"18": [B("ANALYSIS", "where the number comes from"), D("16 · 12 FEBRUARY – 1 NOVEMBER 1828", ["source: Burke, Courant confession", "Hare's statement to the Sheriff, 1 December 1828:", "missing from the archives"], hi="missing from the archives", circle="16", foot="NBT pp.16, 23"), I("burke_portrait")],
"19": [T("HALLOWEEN IN THE WEST PORT", "31 October 1828"), I("burkes_house"), D("THE WEST PORT", ["Burke's room (basement)", "Tanner's Close (Hare)", "Rymer's shop", "David Paterson · 26 West Port"], circle="Burke's room", foot="our place list · NBT")],
"20": [D("THE INDICTMENT", ["\"…Madgy or Margery, or Mary M'Gonegal", "or Duffie, or Campbell, or Docherty…\""], circle="Docherty", foot="NBT p.98"), I("burkes_house_a")],
"21": [D("THE LODGERS", ["James Gray · former soldier", "Ann Gray · their child", "one week in Burke's room"], foot="NBT"), D("ANN GRAY · EXAMINED", ["\"she was singing, and Mrs. Burke", "and Mrs. Hare were dancing.\""], hi="singing", foot="NBT p.155"), I("burkes_room")],
"22": [D("31 OCTOBER · NIGHT", ["9 pm · singing", "11–12 pm · a cry of \"Murder!\" · Hugh Alston, neighbour", "midnight · Burke fetches David Paterson, Knox's doorkeeper"], hi="\"Murder!\"", foot="NBT"), D("DAVID PATERSON", ["\"he had procured something", "for the Doctor\""], hi="something", foot="NBT p.50"), I("burkes_house_b")],
"23": [I("burkes_room"), D("BURKE'S ROOM · 1 NOVEMBER", ["the bed", "straw in the corner, between bed-end and wall", "whisky thrown on the ceiling and floor"], circle="straw", foot="from the evidence · reconstruction in words"), I("burkes_house_a")],
"24": [D("ANN GRAY · EXAMINED", ["\"…the first thing I got, on lifting up the straw,", "was the woman's right arm.\""], hi="right arm", foot="NBT p.157"), I("burkes_room")],
"25": [D("ANN GRAY", ["\"God forbid that I would be worth money", "with dead people.\""], hi="God forbid", foot="NBT p.157"), I("mcdougal_portrait"), B("NOT PROVEN", "Helen McDougal · verdict")],
"26": [D("TWO TIMES", ["Burke: she left \"at 7 in the morning\"", "McDougal: \"at 7 at night\""], circle="7 at night", foot="their declarations · NBT"), F + "horse_cart.mp4", I("surgeons_square")],
"27": [T("A BODY THAT WOULD NOT SPEAK", "2 November 1828"), I("christison_photo_a"), D("ROBERT CHRISTISON", ["b. 1797 · aged 31", "Professor of Medical Jurisprudence, Edinburgh", "with William Newbigging, surgeon · 2–3 November"], hi="Medical Jurisprudence", foot="NBT p.193")],
"28": [D("CHRISTISON · EVIDENCE", ["contusions: both legs · left loin · left shoulder blade", "inside of the upper lip · two upon the head", "dark lividity of the lips", "ruffling of the scarf-skin under the chin", "no appearance of natural disease"], hi="no appearance of natural disease", circle="under the chin", foot="NBT pp.193–194"), I("christison_litho_a")],
"29": [D("CHRISTISON'S EXPERIMENTS · 1828", ["bruise in life: swelling, small clots", "blow soon after death: livid mark, no swelling"], hi="no swelling", foot="Edinburgh Medical Journal, April 1829 · NBT p.44"), I("anatomy_theatre_a"), I("christison_photo_a")],
"30": [I("christison_litho"), D("CHRISTISON · LIFE (1885)", ["\"…the method of the murderers", "left no external local marks.\""], hi="no external local marks", foot="quoted NBT p.44")],
"31": [D("ALEXANDER BLACK · POLICE SURGEON", ["\"From what I saw of the body,", "I declined to hazard an opinion.\""], hi="declined", foot="NBT p.192"), B("INFERENCE", "not a fact from the file"), I("christison_litho_a")],
"32": [D("BURKE · DECLARATION · 3 NOVEMBER", ["a stranger left a box", "\"a dead body under the straw\""], circle="a stranger", foot="NBT pp.41–42"), D("BURKE · DECLARATION · 10 NOVEMBER", ["she crawled into the straw drunk", "and died"], hi="drunk", foot="NBT pp.41–42"), I("burke_portrait")],
"33": [T("THE BARGAIN", "November 1828"), I("grassmarket"), D("SIR WILLIAM RAE · LORD ADVOCATE", ["the proof was defective", "both as to the fact of the murder", "and as to who was the actual perpetrator"], hi="defective", foot="Rae's Answers, as summarised, NBT p.45")],
"34": [D("FOUR PRISONERS", ["Burke · \"the principal party\"", "McDougal · refused", "Hare · offered immunity", "Margaret Hare · with him"], circle="Hare · offered immunity", foot="NBT"), I("hare_and_wife"), B("1 DECEMBER 1828", "Hare's statement to the Sheriff")],
"35": [D("RAE'S ANSWERS", ["\"This assurance had no reference", "to one case more than another…", "this assurance was thus", "of an unqualified description…\""], circle="unqualified", foot="NBT p.70"), I("hare_portrait")],
"36": [B("ANALYSIS", "why Docherty?"), D("THE INDICTMENT · THREE CHARGES", ["1 · Mary Paterson", "2 · James Wilson", "3 · Margery Docherty · tried"], hi="3 · Margery Docherty · tried", foot="NBT"), D("THE WITNESS LIST", ["55 listed · 18 called", "Dr Knox · Jones · Fergusson · Miller", "cited, not examined"], circle="not examined", foot="NBT p.46")],
"37": [D("ON THE SCALES", ["the body: \"merely suspicious\"", "against", "the word of a man who was in the room"], hi="merely suspicious", foot="our summary"), I("hare_portrait")],
"38": [T("CHRISTMAS EVE IN THE HIGH COURT", "24 December 1828"), I("burke_mcdougal_trial"), D("HIGH COURT OF JUSTICIARY", ["Wednesday 24 December 1828 · 10 a.m.", "300 extra police"], hi="300 extra police", foot="NBT p.47")],
"39": [D("THE COURT", ["Lord Justice-Clerk (Boyle), presiding", "for Burke: Sir James Moncreiff, Dean of Faculty", "for McDougal: Henry Cockburn"], foot="NBT"), I("hare_portrait"), D("LORD MEADOWBANK TO HARE", ["\"…you can never afterwards", "be questioned in a Court of justice…\""], hi="never afterwards", foot="NBT p.166")],
"40": [D("HARE'S ACCOUNT · GIVEN UNDER IMMUNITY", ["a stool · the chair", "the women went out to the passage"], foot="NBT"), D("HARE · EVIDENCE", ["\"a shot he had got", "for the doctors\""], hi="a shot", foot="NBT p.51"), I("burkes_room")],
"41": [D("HENRY COCKBURN · CROSS-EXAMINING HARE", ["Q. Was this the first murder", "that you had been concerned in?", "(witness declined to answer)"], circle="(witness declined to answer)", foot="NBT"), I("mrs_hare_portrait"), D("MARGARET HARE", ["\"I have seen such tricks before.\""], hi="such tricks", foot="as reported, NBT p.53")],
"42": [I("christison_litho_a"), D("CHRISTISON · EVIDENCE", ["\"…death by violence is very probable.", "I do not think that the medical circumstances", "could justify a more certain opinion.\""], circle="very probable", foot="NBT p.195")],
"43": [D("COCKBURN · CROSS-EXAMINATION", ["Q. …would they justify more than a probability?", "A. Nothing more.", "I have stated that distinctly."], hi="Nothing more.", foot="NBT p.196"), I("christison_photo_a")],
"44": [B("ANALYSIS", "what the science could carry"), D("THE GAP", ["the body alone → suspicion", "body + circumstances → probability", "a capital verdict needs → Hare"], circle="Hare", foot="our analysis"), I("hare_portrait")],
"45": [D("SIR JAMES MONCREIFF · DEAN OF FACULTY", ["speech began at 3 a.m.", "\"If a man's life and liberty were to hang", "upon the breath of such witnesses,", "who would be safe?\""], hi="who would be safe?", foot="as summarised, NBT p.56"), I("burke_mcdougal_bar")],
"46": [D("THE LORD JUSTICE-CLERK · CHARGE", ["\"The public faith has been pledged to these persons,", "wicked and criminal as they may be…", "and it must at all hazards be kept sacred.\""], hi="pledged", foot="as quoted, NBT p.58"), I("burke_mcdougal_trial")],
"47": [D("THE VERDICT · 25 DECEMBER 1828", ["jury out 50 minutes", "William Burke — GUILTY", "Helen McDougal — NOT PROVEN"], hi="GUILTY", circle="NOT PROVEN", foot="NBT p.58 · not proven: a Scottish acquittal"), I("verdict_page_a"), D("SENTENCE", ["to be hanged · 28 January 1829", "body to be publicly dissected"], foot="NBT p.58")],
"48": [T("THE ONE WHO WALKED FREE", "1829"), I("burke_execution"), B("20,000–25,000", "the crowd · 28 January 1829 · NBT p.64"), I("burke_dissection_a")],
"49": [B("ANALYSIS", "two confessions"), D("TWO CONFESSIONS", ["first victim: a lodger (Burke) · Joseph the miller (Hare)", "who did what: Hare (Burke) · Burke (Hare)", "\"…agree wonderfully.\" — Sir Walter Scott"], hi="agree wonderfully", foot="NBT"), I("burke_execution_nbt")],
"50": [I("daft_jamie_a"), D("MRS AND MISS WILSON v. WILLIAM HARE", ["private prosecution · High Court · 2 February 1829", "4–2: Hare cannot be tried"], circle="cannot be tried", foot="NBT p.73")],
"51": [D("5 FEBRUARY 1829", ["released · travelling as \"Mr Black\"", "Edinburgh → Noblehouse → Dumfries", "→ Annan road → Carlisle → …"], hi="\"Mr Black\"", foot="NBT pp.74–76"), I("hare_portrait"), I("castle_grassmarket")],
"52": [I("mcdougal_portrait"), I("mrs_hare_portrait"), D("AFTERWARDS", ["Helen McDougal · not proven · mobbed in Edinburgh and Newcastle", "Margaret Hare · never charged · sailed for Belfast, 12 Feb 1829"], foot="NBT pp.60–62")],
"53": [I("knox_lecturing_a"), D("COMMITTEE REPORT · MARCH 1829", ["…no evidence that Dr. Knox or his assistants", "knew that murder was committed…", "…in a very incautious manner"], hi="no evidence", circle="incautious", foot="NBT pp.277–279"), I("knox_bill_b")],
"54": [B("ANALYSIS", "contested"), D("DR KNOX · CONTESTED", ["questions: bodies fresh, no marks", "Paterson's pamphlet (1829): Jamie recognised", "Committee: no evidence he knew", "Burke: \"docter Knox never incoureged him\""], hi="no evidence he knew", foot="NBT p.270"), I("knox_lecturing")],
"55": [D("BURKE, v.", ["to kill secretly by suffocation,", "to sell the body for dissection", "later: to hush up quietly"], circle="suffocation", foot="dictionary sense, paraphrased"), I("christison_photo_a"), D("EDINBURGH MEDICAL JOURNAL · APRIL 1829", ["vol. xxxi, pp. 236–250", "Christison on bruises after death"], foot="our reference card")],
"56": [D("ANATOMY ACT 1832", ["2 & 3 Will. 4 c. 75", "royal assent 1 August 1832", "bodies from lawful custody"], hi="lawful custody", foot="our typed summary"), I("anatomy_theatre_a"), B("CASE CLOSED", "Edinburgh · 1828"), I("castle_grassmarket")],
}
CH = {"01": "The straw at the foot of the bed", "04": "The price of a body", "10": "Sixteen, by confession", "19": "Halloween in the West Port",
      "27": "A body that would not speak", "33": "The bargain", "38": "Christmas Eve in the High Court", "48": "The one who walked free", "55": "A word and a law"}
FOG = {"01", "04", "07", "09", "12", "14", "19", "20", "23", "51"}
vdir = os.path.dirname(os.path.abspath(__file__))
FOOT_MAP = {"04": ("horse_cart.mp4", "a horse and cart, 1897 · illustrative · Library of Congress"),
            "06": ("canal_labour.mp4", "labourers at work on the ice, 1902 · illustrative · Library of Congress"),
            "48": ("crowd.mp4", "a crowd lines a wet street, 1901 · illustrative · Library of Congress")}
FCAP = {F + "horse_cart.mp4": "a horse and cart, 1897 · illustrative · Library of Congress"}
footage = os.listdir(f"{vdir}/assets/footage") if os.path.isdir(f"{vdir}/assets/footage") else []
beats = []
for b in json.load(open(f"{vdir}/beats.json")):
    i = b["id"]; shots = list(S[i])
    have = lambda v: isinstance(v, dict) or os.path.exists(f"{vdir}/{v}")
    missing = [v for v in shots if not have(v)]
    if missing: print("missing", i, missing)
    shots = [v for v in shots if have(v)] or [I("burke_portrait")]
    caps = {v: CAP[os.path.basename(v)[:-4]] for v in shots if isinstance(v, str) and os.path.basename(v)[:-4] in CAP}
    caps.update({k: v for k, v in FCAP.items() if k in shots})
    if i in FOOT_MAP and FOOT_MAP[i][0] in footage and F + FOOT_MAP[i][0] not in shots:
        f = F + FOOT_MAP[i][0]; shots.insert(1, f); caps[f] = FOOT_MAP[i][1]
    first_img = next((v for v in shots if isinstance(v, str) and v.startswith("assets/img")), I("burke_portrait"))
    e = {"id": i, "visual": first_img, "motion": ["in", "left", "out", "right"][int(i) % 4], "fallback": I("burke_portrait"),
         "shots": shots, "captions": caps}
    if i in CH and i != "01": e["pause_before"] = 1.4
    if i in FOG: e["fog"] = 0.5
    beats.append(e)
json.dump({"music_db": -23, "chapters": CH, "beats": beats}, open(f"{vdir}/edit.json", "w"), indent=1)
print(len(beats), "beats;", sum(isinstance(v, dict) and v["anim"]["kind"] == "doc" for b in beats for v in b["shots"]), "docs;",
      sum(isinstance(v, str) and "footage" in v for b in beats for v in b["shots"]), "footage shots;",
      len({v for b in beats for v in b["shots"] if isinstance(v, str) and "img" in v}), "distinct images")
