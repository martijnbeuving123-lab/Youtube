"""Builds edit.json for Maybrick (v2 live style). Run: python3 videos/maybrick/make_edit.py"""
import json, os
I = lambda n: f"assets/img/{n}.jpg"
def D(head, lines, hi="", circle="", foot="NBT = Trial of Mrs. Maybrick, ed. H. B. Irving (1912) · our typed transcription"):
    return {"anim": {"kind": "doc", "head": head, "lines": lines, "hi": hi, "circle": circle, "foot": foot}}
def B(text, sub=""): return {"anim": {"kind": "big", "text": text, "sub": sub}}
def T(text, sub): return {"anim": {"kind": "title", "text": text, "sub": sub}}
F = "assets/footage/"
CAP = {
 "florence_portrait": "Florence Maybrick · from A. W. MacDougall, The Maybrick Case (1891) · Wellcome Collection",
 "florence_1904": "Florence Maybrick, c.1904 · My Fifteen Lost Years (1904)",
 "james_portrait": "James Maybrick · Wikimedia Commons",
 "battlecrease_house": "Battlecrease House, Aigburth · Wikimedia Commons",
 "letter_p1": "Her letter to Alfred Brierley, page 1 · facsimile, NBT (1912)",
 "letter_p2": "Her letter to Alfred Brierley, page 2 · facsimile, NBT (1912)",
 "st_georges_hall": "St George's Hall, Liverpool, where she was tried · My Fifteen Lost Years (1904)",
 "justice_stephen": "Mr Justice Stephen · NBT (1912)",
 "stephen_oval": "Mr Justice Fitzjames Stephen · My Fifteen Lost Years (1904)",
 "russell": "Sir Charles Russell QC, for the defence · My Fifteen Lost Years (1904)",
 "addison": "John Addison QC MP, for the Crown · NBT (1912)",
 "mcconnell": "W. R. M'Connell, for the Crown · NBT (1912)",
 "pickford": "William Pickford, for the defence · NBT (1912)",
 "stevenson": "Dr Thomas Stevenson, Home Office analyst · lithograph, 1899 · Wellcome Collection",
 "arsenic_demo": "a chemist demonstrates arsenic · period lithograph · illustrative · Wellcome Collection",
 "von_roques": "Baroness von Roques, her mother · My Fifteen Lost Years (1904)",
 "woking_solitary": "Woking Convict Invalid Prison, women's wing · period print · illustrative · Wellcome Collection",
 "woking_women": "Woking Convict Invalid Prison · period print · illustrative · Wellcome Collection",
 "woking_pump": "women prisoners at Woking · period print · illustrative · Wellcome Collection",
 "aylesbury": "Aylesbury Prison · My Fifteen Lost Years (1904)",
 "akers_douglas": "A. Akers-Douglas, Home Secretary in 1904 · My Fifteen Lost Years (1904)",
 "treatise_title": "A. W. MacDougall, The Maybrick Case (1891) · Wellcome Collection",
}
S = {
"01": [I("letter_p1"), B("THE LETTER", "Aigburth, near Liverpool · May 1889")],
"02": [D("ALICE YAPP · NURSE · CROSS-EXAMINED", ["Q. Why did you open that letter?", "A. I opened the letter to put it in a clean envelope.", "Q. Why not put it in a clean envelope without opening it?", "(No reply.)"], hi="clean envelope", circle="(No reply.)", foot="NBT pp. 94–95 · our typed transcription"), I("letter_p2")],
"03": [D("HOME OFFICE · 22 AUGUST 1889", ["administered arsenic · with intent to murder", "caused his death?  — reasonable doubt"], hi="with intent to murder", circle="reasonable doubt", foot="the Home Secretary's decision, NBT introduction · our summary"), T("PRECINCT ARCHIVE", "Aigburth · 1889")],
"04": [T("THE COTTON BROKER", "and the girl from Mobile"), I("florence_portrait"), B("24 YEARS", "between them")],
"05": [I("battlecrease_house"), D("BATTLECREASE HOUSE · SPRING 1889", ["James · Florence · two children", "nurse: Alice Yapp · cook · housemaid · waitress"], circle="Alice Yapp", foot="our household chart · NBT introduction"), I("battlecrease_house")],
"06": [I("james_portrait"), D("HIS OWN MEDICINE CHEST", ["strychnine", "arsenic", "patent medicines", "\"…you will go on till they carry you off.\""], hi="arsenic", foot="NBT introduction, pp. 1–2, 15"), I("james_portrait")],
"07": [D("FLORENCE TO MICHAEL MAYBRICK · MARCH 1889", ["a white powder…", "which might account for the pains in his head"], hi="white powder", foot="as summarised, NBT introduction p. 4"), I("florence_portrait"), B("THE MARRIAGE", "was failing")],
"08": [D("FLATMAN'S HOTEL · LONDON · 21 MARCH 1889", ["rooms booked for", "\"Mr. and Mrs. Thomas Maybrick\"", "22–24 March"], circle="Thomas", foot="NBT introduction"), I("letter_p1"), I("florence_portrait")],
"09": [D("AFTER THE GRAND NATIONAL · AS HEARD BY ALICE YAPP", ["\"Florie, I never thought you could come to this.\"", "\"If you once cross this threshold", "you shall never enter these doors again.\""], hi="threshold", foot="NBT p. 89"), I("battlecrease_house"), I("james_portrait")],
"10": [D("APRIL 1889", ["reconciled", "the family doctor called", "debts paid"], circle="reconciled", foot="NBT introduction"), I("arsenic_demo")],
"11": [T("FLYPAPERS", "in a basin"), D("WOKES · CHEMIST · c. 24 APRIL", ["a dozen fly-papers", "\"the flies were beginning to get", "troublesome in the kitchen\""], hi="a dozen fly-papers", circle="kitchen", foot="NBT · evidence of the chemist"), I("arsenic_demo")],
"12": [D("HANSON · CHEMIST · CRESSINGTON · 29 APRIL", ["two dozen fly-papers", "one shilling", "from one to two and a half grains", "of arsenic in each"], hi="two dozen fly-papers", circle="one shilling", foot="NBT · evidence of Christopher Hanson"), I("arsenic_demo"), B("24 FLYPAPERS")],
"13": [D("THE WASHSTAND · FROM THE NURSE'S EVIDENCE", ["a towel over a basin", "a plate lifted", "fly-papers soaking in liquid"], hi="fly-papers soaking", foot="NBT · evidence of Alice Yapp · reconstruction in words"), I("battlecrease_house"), I("florence_portrait")],
"14": [D("LIVERPOOL · 1884", ["Flanagan and Higgins", "arsenic from \"infallible fly-papers\"", "prosecuted: W. R. M'Connell", "defended: William Pickford"], hi="fly-papers", foot="NBT introduction"), I("mcconnell"), I("pickford")],
"15": [D("MRS MAYBRICK'S STATEMENT · 5 AUGUST 1889", ["a slight eruption on the face…", "a solution of arsenic could be", "obtained from fly-papers"], hi="eruption on the face", foot="as summarised, NBT introduction p. 15"), I("florence_portrait"), B("30 APRIL", "a fancy dress ball")],
"16": [B("ANALYSIS", "what the prescription can prove"), D("DR BAY · NEW YORK · FACE WASH", ["contains arsenic", "made up in Paris, 17 July 1878", "patient: —"], hi="contains arsenic", circle="patient: —", foot="NBT introduction"), I("treatise_title")],
"17": [D("27 APRIL 1889", ["sick in the morning · blames strychnine", "Wirral races · a wet day", "dinner · his hand shaking"], hi="blames strychnine", foot="NBT introduction"), I("james_portrait"), I("battlecrease_house")],
"18": [D("THE SICKROOM", ["28 Apr · Dr Humphreys · \"chronic dyspeptic\"", "1–3 May · at the office · lunch in a jug", "3 May · Turkish bath · pain in the legs", "traces of arsenic later found in the jug"], hi="lunch in a jug", circle="the jug", foot="NBT introduction p. 8"), I("james_portrait")],
"19": [D("FOWLER'S SOLUTION · 3 DOSES", ["about 1/250 of a grain of arsenic", "7 May · a second doctor, William Carter", "\"at Mrs. Maybrick's suggestion\""], hi="Mrs. Maybrick's suggestion", circle="1/250", foot="NBT introduction p. 5"), I("arsenic_demo")],
"20": [D("TELEGRAM · 8 MAY 1889", ["MRS BRIGGS TO MICHAEL MAYBRICK", "COME AT ONCE", "STRANGE THINGS GOING ON HERE"], hi="STRANGE THINGS", foot="NBT introduction p. 5"), I("battlecrease_house"), I("von_roques")],
"21": [T("THE LETTER", "at the garden gate"), D("8 MAY · ABOUT 3 P.M.", ["\"to send by the 3.45 post\"", "A. Brierley, Esq."], circle="A. Brierley", foot="NBT p. 90"), I("letter_p1")],
"22": [I("letter_p1"), D("FLORENCE TO ALFRED BRIERLEY · 8 MAY 1889", ["\"…he is sick unto death…\"", "\"…Dearest…\"", "\"…your own darling Florie\""], hi="sick unto death", circle="darling", foot="NBT facsimile facing p. 93 · our typed excerpt"), I("letter_p2")],
"23": [D("8–9 MAY 1889", ["5.30 p.m. · the letter goes to Edwin", "evening · Michael arrives", "9 May · Michael tells the doctors"], hi="tells the doctors", foot="NBT introduction p. 7"), B("\"MORE OR LESS ASSUMED\"", "her guilt, says the editor"), I("florence_portrait")],
"24": [B("ANALYSIS", "the witness and the envelope"), D("ALICE YAPP · CROSS-EXAMINED BY SIR CHARLES RUSSELL", ["Q. Why did you open that letter?", "A. To put it in a clean envelope.", "Q. Was it a wet day?", "A. No."], hi="clean envelope", circle="No.", foot="NBT pp. 94–95"), I("russell"), I("letter_p2")],
"25": [D("MY FIFTEEN LOST YEARS · 1904", ["\"sick unto death\"", "— an American colloquialism,", "especially of the South"], hi="American colloquialism", foot="quoted NBT introduction p. 16"), I("florence_1904"), B("MOTIVE")],
"26": [T("THE BOTTLE", "of meat juice"), D("9 MAY 1889", ["\"Do you know I am blamed for this?\"", "\"For what?\"", "\"For Mr. Maybrick's illness.\""], hi="blamed", foot="NBT p. 91"), I("stevenson")],
"27": [D("NURSE ELLEN ANN GORE", ["professional nurse", "on duty 11 p.m., 9 May", "a bottle of Valentine's meat juice"], circle="meat juice", foot="NBT pp. 160–161"), I("battlecrease_house")],
"28": [D("12.20 A.M. · ABOUT TWO MINUTES", ["she took the bottle", "into the dressing-room", "and came back"], hi="dressing-room", foot="from Nurse Gore's evidence, NBT p. 161"), I("florence_portrait")],
"29": [D("NURSE GORE", ["\"She had her hand by her side,", "and while speaking to me she raised it", "and put the bottle on the table.\""], hi="put the bottle on the table", foot="NBT p. 161"), I("battlecrease_house")],
"30": [I("stevenson"), D("EDWARD DAVIES · ANALYST", ["meat-juice bottle: arsenic", "about half a grain", "in solution, not in powder", "second bottle: free from arsenic"], hi="half a grain", circle="solution", foot="NBT · evidence of Edward Davies"), I("arsenic_demo")],
"31": [D("STATEMENT OF THE ACCUSED", ["not on oath · no cross-examination", "\"about as much as would lie on", "a threepenny bit; I put it all in.\""], hi="a threepenny bit", foot="affidavit, NBT introduction p. 20"), I("florence_portrait"), I("st_georges_hall")],
"32": [B("ANALYSIS", "two readings of one bottle"), D("ONE BOTTLE · TWO READINGS", ["Crown: why not tell the doctors?", "Defence: never given to him", "\"It was never administered to him.\""], hi="never administered", foot="Crown's closing speech, NBT p. 267"), I("addison"), I("russell")],
"33": [D("AS HEARD BY NURSE WILSON · 10 MAY", ["\"Oh, Bunny, Bunny, how could you do it?", "I did not think it of you.\"", "what he meant: not recorded"], hi="not recorded", foot="NBT p. 171"), B("11 MAY 1889", "8.30 p.m.")],
"34": [T("HOW MUCH ARSENIC?", "the search of the house"), D("FOUND IN THE HOUSE", ["packet: \"Arsenic — Poison for cats\"", "a chocolate box · bottles", "hatboxes · three bottles · a glass · a rag"], hi="Poison for cats", foot="NBT · police and analysts' evidence"), B("ENOUGH FOR 50", "at two grains a fatal dose")],
"35": [D("VALENTINE BLAKE · AFFIDAVIT, 1894", ["\"about 150 grains\" supplied to James", "\"I take it when I can get it.\"", "never tested in court"], hi="never tested in court", foot="NBT introduction p. 25"), I("james_portrait"), B("HIS ARSENIC", "or hers?")],
"36": [D("POST-MORTEM · ANALYSIS", ["liver · arsenic", "kidneys · trace · intestines · trace", "stomach · none · heart · none", "total: about 1/10 of a grain"], hi="about 1/10 of a grain", circle="none", foot="inquest, NBT introduction p. 9"), I("stevenson")],
"37": [I("stevenson"), D("DR THOMAS STEVENSON · HOME OFFICE ANALYST", ["·049 of a grain… from eight ounces", "·29 … for the whole liver", "\"I have no doubt that this man", "died from the effects of arsenic.\""], hi="for the whole liver", circle="no doubt", foot="NBT · evidence of Dr Stevenson"), I("arsenic_demo")],
"38": [D("DR CHARLES TIDY · FOR THE DEFENCE", ["\"…I should have said it was", "undoubtedly not arsenical poisoning.\""], hi="undoubtedly not", foot="NBT p. 211"), B("1 GRAIN", "\"a good big pin's head\" · Dr Paul, NBT p. 223"), I("russell")],
"39": [B("ANALYSIS", "what the numbers could mean"), D("TAYLOR'S MEDICAL JURISPRUDENCE · ED. STEVENSON, 1883", ["\"the finding of a small quantity does not prove", "that the dose actually taken was small\""], hi="does not prove", foot="quoted at the trial, NBT"), I("stevenson"), I("arsenic_demo")],
"40": [I("russell"), D("SIR CHARLES RUSSELL · TO THE JURY", ["\"no safe resting-place…\"", "both sides: gastro-enteritis", "cause: disputed"], hi="cause: disputed", foot="NBT introduction p. 14"), I("st_georges_hall")],
"41": [T("TWO DAYS", "of summing up"), I("justice_stephen"), D("CHARGE TO THE GRAND JURY · 26 JULY 1889", ["\"…a very strong motive why she should", "wish to get rid of her husband.\""], hi="a very strong motive", foot="NBT introduction p. 10"), I("stephen_oval")],
"42": [D("THE EDITOR'S JUDGEMENT · NOT A FACT FROM THE FILE", ["1885 · a slight stroke", "1891 · retires from the bench", "\"scrupulous anxiety to be fair\""], hi="the editor's judgement", foot="NBT introduction p. 11"), I("stephen_oval"), I("justice_stephen")],
"43": [I("st_georges_hall"), D("SUMMING-UP · DAY ONE · 6 AUGUST 1889", ["\"It is a necessary step —", "it is essential to this charge —", "that the man died of poison…\""], hi="essential", circle="poison", foot="NBT p. 299"), I("justice_stephen")],
"44": [D("SUMMING-UP · DAY TWO · 7 AUGUST 1889", ["\"…one horrible and lamentable result", "of a connection of that sort…\""], hi="horrible and lamentable", foot="NBT p. 322"), D("DAY TWO · LATER", ["\"…supposing you find a man dying of arsenic,", "and it is proved that a person", "put arsenic in his plate…\""], hi="supposing", foot="NBT p. 346"), I("stephen_oval")],
"45": [B("ANALYSIS", "this is interpretation"), D("DAY ONE → DAY TWO", ["day one: did he die of arsenic?", "day two: \"supposing you find a man", "dying of arsenic…\""], hi="did he die of arsenic?", circle="supposing", foot="our comparison · NBT pp. 299, 346"), I("justice_stephen"), I("st_georges_hall")],
"46": [D("THE JURY · 7 AUGUST 1889", ["out 3.18 p.m.", "back 3.56 p.m.", "GUILTY"], hi="GUILTY", circle="3.56", foot="NBT p. 347 · the introduction says 'nearly three-quarters of an hour'"), I("st_georges_hall")],
"47": [D("FLORENCE MAYBRICK · 7 AUGUST 1889", ["\"Although I have been found guilty,", "with the exception of my intimacy with Mr. Brierley,", "I am not guilty of this crime.\""], hi="I am not guilty of this crime", foot="NBT p. 347"), I("florence_portrait"), I("st_georges_hall")],
"48": [T("A MURDER", "the state would not say happened"), D("THE TIMES · AUGUST 1889", ["\"…the public are not thoroughly", "convinced of the prisoner's guilt…\"", "petitions: \"nearly half a million\""], hi="not thoroughly convinced", foot="quoted NBT introduction p. 19"), I("von_roques")],
"49": [D("THE HOME OFFICE · AUGUST 1889", ["conferences: Home Secretary Henry Matthews", "and Mr Justice Stephen", "16 August · Lord Chancellor present · four hours"], hi="four hours", foot="NBT introduction"), I("stephen_oval"), I("woking_solitary")],
"50": [D("THE HOME SECRETARY'S DECISION · 22 AUGUST 1889", ["the evidence leads clearly to the conclusion", "that she administered and attempted to administer arsenic", "…with intent to murder…", "there is ground for reasonable doubt whether", "the arsenic was in fact the cause of death"], hi="reasonable doubt", circle="attempted", foot="NBT introduction p. 22 · our typed excerpt"), I("woking_women")],
"51": [B("ANALYSIS", "reading the reprieve"), D("TRIED FOR · SENTENCED FOR", ["jury: murder", "Home Office: attempt, with intent", "\"an offence for which she was never tried\""], hi="never tried", circle="attempt", foot="NBT introduction"), I("woking_solitary"), I("florence_portrait")],
"52": [D("COUNSEL'S OPINION · 1892", ["\"…no possibility of procuring a re-hearing", "in the case of felony…\""], hi="no possibility", foot="NBT introduction p. 24"), B("NO COURT OF APPEAL", "in 1889 there was none"), I("woking_pump")],
"53": [I("russell"), D("LORD RUSSELL TO THE HOME SECRETARY", ["\"…there was in fact no murder…\""], hi="no murder", foot="NBT introduction p. 27"), D("STEPHEN · A GENERAL VIEW OF THE CRIMINAL LAW, 1890", ["\"…the only case in which there could be", "any doubt about the facts.\""], hi="any doubt about the facts", foot="quoted NBT introduction p. 19"), I("stephen_oval")],
"54": [I("aylesbury"), D("FIFTEEN YEARS", ["1889 · Woking", "1896 · Aylesbury", "25 January 1904 · released", "1907 · Criminal Appeal Act · 1908 the court sits"], hi="released", circle="1907", foot="NBT introduction · the Beck case, not hers, finally moved Parliament"), I("akers_douglas"), I("florence_1904")],
"55": [B("ANALYSIS", "what the file shows"), D("WHAT THE FILE SHOWS", ["a death the experts could not agree was poisoning", "a bottle never drunk", "a verdict the state would not stand behind"], hi="could not agree", foot="our summary of the trial volume"), I("letter_p2"), I("st_georges_hall")],
"56": [I("florence_portrait"), I("james_portrait"), B("CASE CLOSED", "Aigburth · 1889")],
}
CH = {"01": "The letter in the dirt", "04": "The cotton broker and the girl from Mobile", "11": "Flypapers in a basin",
      "18": "The letter at the garden gate", "26": "The bottle of meat juice", "33": "How much arsenic?",
      "41": "Two days of summing up", "48": "A murder the state would not say happened"}
FOG = {"05", "09", "17", "20", "27", "29"}
import itertools
_cyc = {"letter_p1": itertools.cycle(["letter_p1a", "letter_p1b", "letter_p1c"]), "letter_p2": itertools.cycle(["letter_p2a", "letter_p2b", "letter_p2c"])}
for k in S:
    S[k] = [I(next(_cyc[os.path.basename(v)[:-4]])) if isinstance(v, str) and os.path.basename(v)[:-4] in _cyc else v for v in S[k]]
for n in list(CAP):
    if n in ("letter_p1", "letter_p2"):
        for k in "abc": CAP[n + k] = CAP[n]
vdir = os.path.dirname(os.path.abspath(__file__))
footage = sorted(f for f in os.listdir(f"{vdir}/assets/footage") if f.endswith(".mp4")) if os.path.isdir(f"{vdir}/assets/footage") else []
FOOT_MAP = {"04": ("ship_harbor.mp4", "a transatlantic steamer, 1897 · illustrative · Library of Congress"),
            "06": ("ship_loading.mp4", "a steamer loading cargo, 1897 · illustrative · Library of Congress"),
            "08": ("train.mp4", "an express train arriving, 1897 · illustrative · Library of Congress")}
fcap = json.load(open(f"{vdir}/assets/footage/captions.json")) if os.path.exists(f"{vdir}/assets/footage/captions.json") else {}
beats = []
for b in json.load(open(f"{vdir}/beats.json")):
    i = b["id"]; shots = list(S[i])
    have = lambda v: isinstance(v, dict) or os.path.exists(f"{vdir}/{v}")
    shots = [v for v in shots if have(v)] or [I("florence_portrait")]
    caps = {v: CAP[os.path.basename(v)[:-4]] for v in shots if isinstance(v, str) and os.path.basename(v)[:-4] in CAP}
    if i in FOOT_MAP and FOOT_MAP[i][0] in footage:
        f = F + FOOT_MAP[i][0]
        shots.insert(1, f); caps[f] = FOOT_MAP[i][1]
    first_img = next((v for v in shots if isinstance(v, str) and v.startswith("assets/img")), I("florence_portrait"))
    e = {"id": i, "visual": first_img, "motion": ["in", "left", "out", "right"][int(i) % 4], "fallback": I("florence_portrait"),
         "shots": shots, "captions": caps}
    if i in CH and i != "01": e["pause_before"] = 1.4
    if i in FOG: e["fog"] = 0.5
    beats.append(e)
json.dump({"music_db": -23, "chapters": CH, "beats": beats}, open(f"{vdir}/edit.json", "w"), indent=1)
print(len(beats), "beats;", sum(isinstance(v, dict) for b in beats for v in b["shots"]), "anims;", len(footage), "footage")
