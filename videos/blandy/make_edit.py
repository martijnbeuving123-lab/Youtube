"""Builds edit.json for Mary Blandy (v2 live style). Run: python3 videos/blandy/make_edit.py"""
import json, os, sys
sys.path.insert(0, "/tmp/claude-0")
I = lambda n: f"assets/img/{n}.jpg"
NBT = "Trial of Mary Blandy (NBT 1914) · Internet Archive"
NB = "NBT 1914 · our typed transcription"
def D(head, lines, hi="", circle="", foot=NB):
    return {"anim": {"kind": "doc", "head": head, "lines": lines, "hi": hi, "circle": circle, "foot": foot}}
def B(text, sub=""): return {"anim": {"kind": "big", "text": text, "sub": sub}}
def T(text, sub): return {"anim": {"kind": "title", "text": text, "sub": sub}}
F = "assets/footage/"
CAP = {
 "cell_oxford": f"Miss Blandy in her cell in Oxford Castle · sepia drawing · {NBT}",
 "cell_oxford_wide": f"Miss Blandy in her cell in Oxford Castle · sepia drawing · {NBT}",
 "letter_facsimile": f"her intercepted letter to Cranstoun · facsimile · {NBT}",
 "letter_wide": f"her intercepted letter to Cranstoun · facsimile · {NBT}",
 "letter_wide2": f"her intercepted letter to Cranstoun · facsimile · {NBT}",
 "blandy_mezzotint": f"Miss Blandy · mezzotint by T. Ryley after L. Wilson · {NBT}",
 "mezzotint_face": f"Miss Blandy · mezzotint by T. Ryley after L. Wilson · {NBT}",
 "gaol_tea": f"Mary Blandy in Oxford Castle gaol, 1752 · engraving · {NBT}",
 "gaol_tea_wide": f"Mary Blandy in Oxford Castle gaol, 1752 · engraving · {NBT}",
 "gaol_tea_window": f"Oxford Castle gaol, 1752 · engraving (detail) · {NBT}",
 "cranstoun_and_blandy": f"Captain Cranstoun and Miss Blandy · engraving · {NBT}",
 "cranstoun_blandy_wide": f"Captain Cranstoun and Miss Blandy · engraving · {NBT}",
 "blandy_cole": f"Mary Blandy, from a drawing she sat for in Oxford Castle · B. Cole · {NBT}",
 "cole_face": f"Mary Blandy, from a drawing she sat for in Oxford Castle · B. Cole · {NBT}",
 "execution_scene": f"Mary Blandy, with a scene of her execution · B. Cole · {NBT}",
 "execution_portrait": f"Mary Blandy · engraving by B. Cole (detail) · {NBT}",
 "execution_crowd": f"the execution at Oxford, 6 April 1752 · B. Cole (detail) · {NBT}",
 "cranstoun_funeral": f"Captain William Henry Cranstoun · engraving by B. Cole · {NBT}",
 "cranstoun_face": f"Captain William Henry Cranstoun · B. Cole (detail) · {NBT}",
 "funeral_procession": f"Cranstoun's funeral procession in Flanders · B. Cole (detail) · {NBT}",
 "blandy_etching": "Mary (Molly) Blandy before her execution · etching, 1752 · Wellcome",
 "arsenic_furnace": "a furnace for processing arsenic · 18th-century etching · illustrative · Wellcome",
 "apothecary_shop": "an eighteenth-century apothecary's shop · illustrative · Wellcome",
 "chemist_demo": "a chemist demonstrates arsenic to an audience · lithograph · illustrative · Wellcome",
 "addington_essay": "Anthony Addington, An Essay on the Sea-Scurvy (Reading, 1753) · Wellcome",
 "tryal_titlepage": "The Tryal of Mary Blandy, Spinster (London, 1752) · Internet Archive",
 "tryal_page1": "The Tryal of Mary Blandy, Spinster (London, 1752) · Internet Archive",
}
FCAP = {F + "horse_cab.mp4": "a horse and carriage, 1897 · illustrative · Library of Congress",
        F + "crowd.mp4": "a crowd, 1901 · illustrative · Library of Congress",
        F + "carriage.mp4": "a carriage in the street, 1910 · illustrative · Library of Congress"}
GRUEL = D("SUSAN GUNNELL · EVIDENCE", ["Miss Blandy had been in the pantry", "stirring her father's water gruel"], hi="stirring", circle="pantry")
S = {
"01": [I("blandy_etching"), B("NOT HIGH", "Oxford · 6 April 1752"), I("execution_crowd")],
"02": [I("cell_oxford"), D("NAME CARD", ["Mary Blandy · only child of", "Francis Blandy, attorney, Henley"], foot="our name card"), D("INDICTMENT · OXFORD ASSIZES 1752", ["Mary Blandy, spinster", "for the wilful murder", "of Francis Blandy, her father"], circle="wilful murder")],
"03": [I("tryal_titlepage"), I("addington_essay"), T("PRECINCT ARCHIVE", "Henley-upon-Thames · 1751")],
"04": [F + "horse_cab.mp4", D("HENLEY-UPON-THAMES · 1740s", ["a market town on the Thames", "Oxford · Reading · London"], foot="our card"), I("tryal_page1")],
"05": [F + "carriage.mp4", D("MARY BLANDY", ["baptised Henley, 15 July 1720"], foot="our name card · NBT 1914"), I("mezzotint_face")],
"06": [I("blandy_mezzotint"), D("HER FORTUNE", ["£10,000 — \"the figure at which", "public opinion put it\""], circle="£10,000"), B("£10,000", "the rumour")],
"07": [I("cranstoun_blandy_wide"), D("CAPT. THE HON. W. H. CRANSTOUN", ["son of a Scottish peer", "about 32 in 1746"], foot="our name card"), I("cranstoun_face")],
"08": [D("COMMISSARY COURT · EDINBURGH", ["marriage of W. H. Cranstoun", "and Anne Murray", "upheld, 1 March 1748"], hi="upheld", circle="Anne Murray"), D("ANNE MURRAY", ["married 22 May 1744", "a daughter born February 1745"], foot="our card · NBT 1914"), I("cranstoun_and_blandy")],
"09": [I("cranstoun_and_blandy"), D("THE VISITS", ["1747 · six months at Henley", "1748 · six months", "1749 · Mrs Blandy dies", "1750 · another long visit"], circle="Mrs Blandy dies", foot="our timeline · NBT 1914")],
"10": [I("cranstoun_face"), D("HER ACCOUNT", ["\"love-powders\"", "to make her father approve"], hi="love-powders", foot=NB + " · her account")],
"11": [I("apothecary_shop"), D("AUGUST 1750", ["powder in Mr Blandy's tea", "— her own account"], hi="her own account", foot="our card · NBT 1914")],
"12": [I("mezzotint_face"), B("ANALYSIS", "a trial run?"), D("TWO READINGS", ["a harmless love charm?", "or a test of her nerve?"], foot="our analysis · interpretation")],
"13": [I("letter_wide"), D("NOVEMBER 1750", ["Cranstoun leaves Henley", "for the last time"], foot="our card")],
"14": [D("CRANSTOUN'S LETTER · 1751", ["he had seen Mrs. Morgan", "and will send powder", "with pebbles"], hi="pebbles", circle="powder", foot=NB + " · her account"), I("letter_wide2"), I("cranstoun_face")],
"15": [I("gaol_tea_wide"), D("JUNE 1751", ["Mr Blandy unwell", "Susan Gunnell and Ann Emmet", "ill after his tea"], circle="ill after his tea", foot="our card · NBT 1914")],
"16": [D("ELIZABETH BINFIELD · EVIDENCE", ["\"Who would grudge to send", "an old father to hell", "for £10,000?\""], hi="£10,000", circle="grudge"), I("blandy_cole")],
"17": [I("cole_face"), B("ANALYSIS", "memory vs denial"), D("WHO TO BELIEVE?", ["a servant's memory", "her denial on oath"], foot="our analysis · interpretation")],
"18": [F + "horse_cab.mp4", D("AUGUST 1751", ["Sun 4 · Mon 5 · Tue 6 · Wed 7"], foot="our timeline"), I("cell_oxford_wide")],
"19": [GRUEL, I("gaol_tea_wide"), I("apothecary_shop")],
"20": [I("gaol_tea"), D("TUESDAY 6 AUGUST", ["the same pan, warmed again"], foot="our card · NBT 1914")],
"21": [D("ANN EMMET", ["charwoman · \"Dame\"", "Wed 7 Aug · eats the leftover gruel"], circle="leftover gruel", foot="our name card · NBT 1914"), I("gaol_tea_window")],
"22": [D("SUSAN GUNNELL · EVIDENCE", ["I observed some whiteness", "at the bottom", "white and gritty"], hi="gritty", circle="whiteness"), I("apothecary_shop")],
"23": [D("AS SUSAN GUNNELL RECALLED", ["\"What oatmeal is this?", "I think it looks", "as white as flour.\""], hi="white as flour"), B("GRITTY", "not oatmeal")],
"24": [F + "carriage.mp4", D("MRS MARY MOUNTENEY", ["Mary Blandy's godmother"], foot="our name card"), D("BENJAMIN NORTON · APOTHECARY", ["I laid it on white paper", "and delivered it", "to Mrs. Mounteney"], hi="white paper")],
"25": [I("cell_oxford"), D("THURSDAY 8 AUGUST", ["the evidence in a locked drawer", "the master still drinking", "from the same kitchen"], circle="locked drawer", foot="our card")],
"26": [F + "horse_cab.mp4", D("SATURDAY 10 AUGUST 1751", ["the kitchen fire"], foot="our card")],
"27": [D("SUSAN GUNNELL · EVIDENCE", ["I saw her put a paper", "into the fire", "and stir it down with a stick"], hi="into the fire", circle="stick"), I("gaol_tea_window")],
"28": [B("PEBBLES", "the label"), D("THE BURNT PAPER", ["\"The powder to clean", "the pebbles with\""], hi="pebbles", foot="our card · NBT 1914")],
"29": [D("DR ANTHONY ADDINGTON · EVIDENCE", ["The superscription was", "\"The powder to clean", "the pebbles with.\""], hi="pebbles", circle="powder"), I("addington_essay")],
"30": [I("addington_essay"), D("DR ANTHONY ADDINGTON", ["physician, Reading", "1713–1790"], foot="our name card")],
"31": [I("cole_face"), D("AS ADDINGTON REPORTED HER", ["\"he was at peace with all the world,", "and all the world", "was at peace with him\""], hi="at peace")],
"32": [I("blandy_mezzotint"), B("ANALYSIS", "why send for him?"), D("TWO READINGS", ["to save him?", "or to look innocent?"], foot="our analysis · interpretation")],
"33": [I("letter_facsimile"), D("MARY BLANDY TO CRANSTOUN · 11 AUG 1751", ["Lest any accident should happen", "to your letters,", "take care what you write"], hi="take care", circle="accident"), I("letter_wide")],
"34": [I("letter_wide2"), D("FRANCIS BLANDY · AS REPORTED", ["\"Poor love-sick girl!", "What won't a girl do", "for a man she loves?\""], hi="love-sick")],
"35": [I("cell_oxford_wide"), D("MONDAY 12 AUGUST 1751", ["Mr Blandy's bedroom", "present: Susan Gunnell, Mr Norton"], foot="our card · NBT 1914")],
"36": [D("SUSAN GUNNELL · EVIDENCE", ["I have put powder into water gruel", "it was given me", "with another intent"], hi="another intent", circle="water gruel"), I("cole_face")],
"37": [I("cranstoun_face"), D("FRANCIS BLANDY · AS REPORTED", ["\"Oh, such a villain!", "come to my house, ate of the best,", "and drank of the best\""], hi="villain")],
"38": [D("AUGUST 1751", ["Tue 13 · confined to her room", "Wed 14 · about 2 p.m.", "Francis Blandy dies"], circle="Francis Blandy dies", foot="our timeline · NBT 1914"), I("cell_oxford")],
"39": [D("CORONER'S INQUEST · HENLEY", ["15 August 1751", "Francis Blandy was poisoned", "Mary Blandy did poison", "and murder him"], hi="murder", circle="Mary Blandy", foot="verdict as summarised in NBT 1914"), I("cell_oxford")],
"40": [I("cranstoun_funeral"), D("CRANSTOUN'S FLIGHT", ["Coldstream → Calais, 4 Sept 1751", "→ France → Flanders", "never tried"], circle="never tried", foot="our card · NBT 1914")],
"41": [I("tryal_titlepage"), D("OXFORD · 3 MARCH 1752", ["Tuesday · Divinity School", "8 a.m."], foot="our card · NBT 1914"), F + "crowd.mp4"],
"42": [I("addington_essay"), D("ADDINGTON · THE BODY", ["the symptoms · the post-mortem", "\"not the least trace", "of a natural decay\""], hi="natural decay")],
"43": [I("letter_wide2"), D("THE FIRE PAPER", ["\"the quantity was too small\""], circle="too small")],
"44": [I("arsenic_furnace"), D("DR ADDINGTON · EVIDENCE", ["thrown on red-hot iron", "does not flame", "but rises in thick white fumes", "the stench of garlic"], hi="thick white fumes", circle="garlic")],
"45": [I("apothecary_shop"), D("THE COMPARISON", ["gruel powder → boiled, filtered, 5 glasses", "druggist's arsenic → the same, 5 glasses"], circle="the same", foot="our diagram · NBT 1914"), I("chemist_demo")],
"46": [I("arsenic_furnace"), D("DR ADDINGTON · EVIDENCE", ["white arsenic, bought of Mr. Wilcock,", "druggist in Reading"], hi="bought", circle="Wilcock")],
"47": [I("addington_essay"), D("DR ANTHONY ADDINGTON", ["\"I never saw any two things", "in Nature more alike\""], hi="more alike"), B("ALIKE", "1752")],
"48": [D("CHAIN OF CUSTODY", ["Susan Gunnell → Mrs Mounteney", "→ Mr Norton → Dr Addington", "→ Mr King, chemist", "sealed with two lords' seals"], circle="sealed", foot="our diagram · NBT 1914"), I("tryal_page1")],
"49": [B("ANALYSIS", "how strong was it?"), D("WHAT ADDINGTON PROVED", ["the powder behaved like arsenic", "the body showed no natural cause"], foot="our analysis · interpretation"), D("WHAT HE COULD NOT", ["arsenic in the body itself", "the Marsh test: 1836"], circle="1836", foot="our analysis · interpretation")],
"50": [I("tryal_titlepage"), D("C. AINSWORTH MITCHELL", ["\"the first … in which", "convincing scientific proof", "of poisoning was given\""], hi="the first", foot=NB + " · often cited · contested")],
"51": [I("blandy_cole"), D("THE PRISONER'S DEFENCE · 1752", ["some hasty expressions", "might have dropped", "I own I am passionate"], hi="passionate", circle="hasty")],
"52": [I("cell_oxford"), D("MR BARON LEGGE · CHARGE", ["whether the prisoner, at the time", "she gave it to her father,", "knew that it was poison"], circle="knew")],
"53": [I("tryal_page1"), B("GUILTY", "five minutes"), D("THE VERDICT", ["about 9 p.m. · trial of 13 hours", "the jury out five minutes"], circle="five minutes", foot="our card · NBT 1914")],
"54": [I("gaol_tea"), I("gaol_tea_window"), I("cole_face")],
"55": [I("execution_scene"), D("6 APRIL 1752 · A CONTEMPORARY ACCOUNT", ["\"I am afraid I shall fall.\""], hi="fall", foot=NB + " · appendix"), I("execution_crowd")],
"56": [I("execution_crowd"), D("HENLEY PARISH CHURCH", ["buried about 1 a.m., 7 April 1752", "between her father and mother"], foot="our card · her last words vary between accounts"), F + "crowd.mp4"],
"57": [I("cranstoun_funeral"), I("funeral_procession"), D("CAPTAIN CRANSTOUN", ["died Furnes, Flanders", "2 December 1752 · never tried"], circle="never tried", foot="our card · NBT 1914")],
"58": [I("addington_essay"), D("HENRY ADDINGTON", ["son of Anthony", "Prime Minister 1801–1804"], foot="our name card")],
"59": [I("blandy_mezzotint"), D("IN MEMORY", ["Francis Blandy, d. 14 August 1751", "Ann Emmet · Susan Gunnell", "Elizabeth Binfield"], foot="in memory"), T("PRECINCT ARCHIVE", "this case file is closed")],
}
CH = {"01": "The ladder", "04": "Henley's heiress", "10": "Love powders", "15": "The summer of 1751",
      "18": "The gruel", "26": "The fire", "33": "The letter", "38": "Death and flight",
      "41": "Oxford, March 1752", "44": "The red-hot iron", "49": "How strong was the proof?", "54": "Two endings"}
FOG = {"01", "04", "18", "26", "56"}
vdir = os.path.dirname(os.path.abspath(__file__))
DEF = I("cell_oxford")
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
assert len(beats) == len(S), (len(beats), len(S))
json.dump({"music_db": -23, "chapters": CH, "beats": beats}, open(f"{vdir}/edit.json", "w"), indent=1)
print(len(beats), "beats;", sum(isinstance(v, dict) and v["anim"]["kind"] == "doc" for b in beats for v in b["shots"]), "docs;",
      sum(isinstance(v, str) and "footage" in v for b in beats for v in b["shots"]), "footage shots;",
      len({v for b in beats for v in b["shots"] if isinstance(v, str) and "img" in v}), "distinct images")
