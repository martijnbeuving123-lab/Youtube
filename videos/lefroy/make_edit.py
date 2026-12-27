"""Builds edit.json for Percy Lefroy Mapleton (v2 live style). Run: python3 videos/lefroy/make_edit.py"""
import json, os
I = lambda n: f"assets/img/{n}.jpg"
SRC = "Brighton railway tragedy: notes in court, 1881 · Wellcome Collection"
def D(head, lines, hi="", circle="", foot="our card"):
    return {"anim": {"kind": "doc", "head": head, "lines": lines, "hi": hi, "circle": circle, "foot": foot}}
def B(text, sub=""): return {"anim": {"kind": "big", "text": text, "sub": sub}}
def T(text, sub): return {"anim": {"kind": "title", "text": text, "sub": sub}}
F = "assets/footage/"
CAP = {
 "lefroy_trial": SRC, "lefroy_dock": f"Percy Lefroy Mapleton in the dock · {SRC}", "lefroy_face": f"Percy Lefroy Mapleton · {SRC}",
 "mrs_gold": f"Mrs Gold, the widow, in the witness box · {SRC}", "mr_hall": f"Mr Hall, surgeon · {SRC}",
 "carriage_sketch": f"'The Carriage' · {SRC}", "judge": f"the judge, Lord Coleridge · {SRC}",
 "defence": f"Montagu Williams, for the defence · {SRC}", "prosecution": f"for the prosecution · {SRC}",
 "prosecution2": f"for the prosecution · {SRC}", "jury": f"the jury · {SRC}", "court": f"the court at Maidstone · {SRC}",
 "croydon_train": "a train on the London and Croydon Railway · lithograph · illustrative · Wellcome Collection",
 "summit_tunnel": "a locomotive leaving a tunnel · lithograph · illustrative · Wellcome Collection",
 "foxwood_tunnel": "a railway tunnel mouth · lithograph · illustrative · Wellcome Collection",
 "constables_telegraph": "police constables sending a telegraph report · engraving · Wellcome Collection",
 "station_porters": "porters on a railway platform · wood engraving · illustrative · Wellcome Collection",
 "pullman_interior": "a railway carriage interior, c. 1880 · photograph · illustrative · Wellcome Collection",
 "brighton_beach": "Brighton beach · lithograph · Wellcome Collection",
 "southwark_bridge": "Southwark and London Bridge · etching · illustrative · Wellcome Collection",
 "express_loco": "an express locomotive · lithograph · illustrative · Wellcome Collection",
 "two_trains": "passenger trains · engraving · illustrative · Wellcome Collection",
 "pawnbroker": "a London pawnbroker's counter · engraving · illustrative · Wellcome Collection",
 "wentworth_st": "an East End street · illustrative · Wellcome Collection",
 "newgate": "a London gaol · engraving · illustrative · Wellcome Collection",
}
FCAP = {F + "tunnel.mp4": "a train in a tunnel, 1898 · illustrative · Library of Congress",
        F + "line.mp4": "a railway line, 1898 · illustrative · Library of Congress",
        F + "train_pass.mp4": "a passing train, 1898 · illustrative · Library of Congress",
        F + "train_arrive.mp4": "a train arriving, 1897 · illustrative · Library of Congress",
        F + "london_crowd.mp4": "a London crowd, 1910 · illustrative · Library of Congress",
        F + "london_carriage.mp4": "a London street, 1910 · illustrative · Library of Congress"}
WM = "Montagu Williams, Leaves of a Life (1890) · our typed transcription"
FW = "L. Forbes Winslow, Recollections of Forty Years (1910) · our typed transcription"
S = {
"01": [D("THE DAILY TELEGRAPH · 1 JULY 1881", ["a drawing of one man's face", "printed so a whole country could hunt him"], circle="one man's face", foot="our card"), I("lefroy_face"), I("station_porters")],
"02": [I("station_porters"), D("PRESTON PARK · 27 JUNE 1881", ["\"he had placed it there for safety\""], hi="for safety", foot=WM), I("foxwood_tunnel")],
"03": [I("summit_tunnel"), I("lefroy_trial"), T("PRECINCT ARCHIVE", "The Brighton line · 1881")],
"04": [F + "train_arrive.mp4", D("LONDON, BRIGHTON AND SOUTH COAST RAILWAY", ["London Bridge · East Croydon · Merstham", "Redhill · Horley · Three Bridges · Balcombe", "Hassocks · Preston Park · Brighton"], circle="Preston Park", foot="our map card"), I("croydon_train")],
"05": [D("MONDAY 27 JUNE 1881", ["Mr Gold leaves home 8.05 a.m.", "receives £38 5s 6d", "pays £38 into the bank"], hi="£38 5s 6d", foot="our card · " + WM.split(" ·")[0]), I("southwark_bridge")],
"06": [F + "train_pass.mp4", I("pullman_interior"), D("ONE CARRIAGE", ["second · first (smoking) · first · second"], circle="first (smoking)", foot="our diagram"), I("carriage_sketch")],
"07": [I("lefroy_face"), D("PERCY LEFROY MAPLETON", ["aged 21", "called himself Arthur Lefroy", "wrote stories for the magazines"], circle="Arthur Lefroy", foot="our name card"), I("wentworth_st")],
"08": [I("pawnbroker"), D("A REVOLVER", ["pawned for five shillings", "name given: William Lee", "redeemed Monday 27 June 1881"], hi="William Lee", circle="27 June 1881")],
"09": [D("THE 2 P.M. EXPRESS", ["3 first-class tickets to Brighton", "2 → a lady", "1 → No. 3,181"], circle="No. 3,181", foot="our card"), I("two_trains"), B("No. 3,181", "the third ticket")],
"10": [F + "tunnel.mp4", D("MERSTHAM TUNNEL", ["four explosions…", "taken for fog signals"], hi="four explosions", foot=WM), I("summit_tunnel")],
"11": [I("croydon_train"), D("NEAR HORLEY", ["\"two persons standing up", "and struggling together\""], hi="struggling together", foot=WM), I("express_loco")],
"12": [F + "line.mp4", I("foxwood_tunnel"), D("THE LINE SOUTH", ["Balcombe Tunnel", "Preston Park"], circle="Preston Park", foot="our map card")],
"13": [I("station_porters"), D("PRESTON PARK", ["\"in a dishevelled condition,", "and smothered with gore\""], hi="smothered with gore", foot=WM), I("lefroy_dock")],
"14": [D("LEFROY'S STORY", ["\"one of them an elderly man…", "the other a countryman of about fifty\"", "\"he became insensible\""], hi="countryman of about fifty", foot=WM), I("lefroy_face"), I("summit_tunnel")],
"15": [D("IN HIS SHOE", ["a watch chain", "a watch · white face · Griffiths", "No. 16,261"], circle="No. 16,261", foot="our card"), B("A WATCH IN A SHOE", "Preston Park · 27 June 1881"), I("lefroy_dock")],
"16": [I("brighton_beach"), D("BRIGHTON", ["the station master", "the Town Hall: a formal complaint"], hi="a formal complaint", foot="our card"), I("station_porters")],
"17": [I("mr_hall"), D("BRIGHTON · THE SURGEON", ["wounds: superficial"], circle="superficial", foot="our card"), I("lefroy_face")],
"18": [B("ANALYSIS", "why was he believed?"), D("WHAT THEY SAW · WHAT THEY HAD", ["saw: blood · no collar · chain in shoe", "had: no body · no one missing", "had: a gentleman's story"], circle="no body", foot="our summary"), I("carriage_sketch")],
"19": [I("carriage_sketch"), D("THE CARRIAGE · IN THE SIDING", ["blood on footboard, mat, door handle", "marks like bullet holes", "three Hanoverian medals"], hi="blood on footboard", circle="Hanoverian medals", foot="our card"), I("two_trains")],
"20": [F + "tunnel.mp4", I("foxwood_tunnel"), D("BALCOMBE TUNNEL", ["about 3.45 – 4 p.m.", "a platelayer finds a man by the line"], circle="3.45 – 4 p.m.", foot="our card")],
"21": [D("TELEGRAM · BALCOMBE", ["\"Man found dead this afternoon in tunnel here.", "Name on papers 'I Gold'.", "He is now lying here. Reply quick.\""], circle="I Gold", foot="as quoted · our typed card"), I("constables_telegraph")],
"22": [I("lefroy_face"), D("BRIGHTON → WALLINGTON", ["home, by train, with a detective", "Detective Sergeant George Holmes"], hi="George Holmes", foot="our card"), I("croydon_train")],
"23": [I("pullman_interior"), D("ON THE WAY NORTH", ["\"a body had been found in the tunnel\""], hi="a body had been found", foot=WM), I("station_porters")],
"24": [I("wentworth_st"), D("WALLINGTON", ["the watch: No. 16,261", "the number Lefroy gave: wrong"], circle="wrong", foot="our card"), I("lefroy_dock")],
"25": [D("THE SERVANT", ["\"he was going out in order", "to visit a surgeon\""], hi="visit a surgeon", foot=WM), I("wentworth_st"), B("GONE", "Wallington · 27 June 1881")],
"26": [B("ANALYSIS", "who let him go?"), D("WHO WAS TO BLAME?", ["the inquest: officers criticised", "the defence: \"it would have been a mercy", "… if Holmes had taken him\""], hi="a mercy", foot=WM), I("defence")],
"27": [F + "london_carriage.mp4", D("SCOTLAND YARD", ["C. E. Howard Vincent", "Director of Criminal Investigation"], foot="our name card"), I("southwark_bridge")],
"28": [D("DAILY TELEGRAPH · 1 JULY 1881", ["Age 22, middle height, very thin,", "sickly appearance, scratches on throat,", "wounds on head… teeth much discoloured"], hi="very thin", circle="wounds on head", foot="as quoted · our typed card"), I("lefroy_face")],
"29": [B("A FACE IN THE PAPER", "1 July 1881"), I("lefroy_face"), D("THE LIKENESS", ["a drawing of the wanted man", "made, later accounts say,", "from a description"], hi="a drawing", foot="our card · the drawing itself is not shown")],
"30": [D("A FIRST?", ["widely described as the first likeness", "of a wanted man in a British newspaper", "⚠ contested in detail"], circle="⚠ contested in detail", foot="our card"), I("lefroy_trial")],
"31": [F + "london_crowd.mp4", D("SIGHTINGS", ["London · the provinces", "trains · lodging houses", "one town, then another 100 miles away"], hi="100 miles away", foot="our card"), I("two_trains")],
"32": [I("jury"), D("THE INQUEST ON ISAAC GOLD", ["coroner: Wynne Edwin Baxter", "opened 29 June 1881", "verdict: wilful murder · against Lefroy"], circle="wilful murder", foot="our card")],
"33": [F + "london_crowd.mp4", I("wentworth_st"), D("SMITH STREET, STEPNEY", ["a room taken Thursday 30 June", "a false name", "the blind kept down"], hi="the blind kept down", foot="our card")],
"34": [D("TELEGRAM · TO MR SEAL, GRESHAM STREET", ["\"Please send my wages to-night", "without fail about eight o'clock.\"", "signed: Clarke"], circle="wages", hi="without fail", foot=WM), I("constables_telegraph")],
"35": [D("SCOTLAND YARD", ["Inspector Donald Swanson", "the arrest · Friday 8 July 1881"], hi="8 July 1881", foot="our name card"), I("wentworth_st"), B("SMITH STREET", "8 July 1881")],
"36": [D("THE ARREST", ["\"I am not obliged to say anything…\"", "\"I will qualify that by saying I am not guilty.\"", "in the room: a false beard"], circle="a false beard", foot="as reported · our typed card"), I("lefroy_dock")],
"37": [B("ANALYSIS", "what caught him?"), D("WHAT CAUGHT HIM?", ["the printed face: hundreds of false sightings", "a telegram for wages: one address"], circle="one address", foot="our summary"), I("constables_telegraph")],
"38": [I("court"), I("lefroy_trial"), T("MAIDSTONE ASSIZES", "November 1881")],
"39": [I("judge"), D("THE TRIAL", ["Lord Coleridge · Lord Chief Justice", "Sir Henry James · Attorney-General", "Montagu Williams · for the defence"], foot="our name card"), I("prosecution2"), I("defence")],
"40": [I("lefroy_dock"), D("IN THE DOCK", ["\"he made a low bow to the Chief Justice\"", "\"a brand-new silk hat\""], hi="a low bow", foot=WM), I("court")],
"41": [I("lefroy_face"), D("FOR THE ARTISTS", ["\"he suddenly brightened up, and…", "assumed a studied pose\""], hi="a studied pose", foot=WM), I("lefroy_trial")],
"42": [D("THE CROWN'S EVIDENCE", ["watch No. 16,261 · Mr Gold's", "revolver redeemed 27 June", "ticket No. 3,181", "collar found on the line"], circle="16,261", foot="our card"), I("prosecution"), I("carriage_sketch")],
"43": [I("mrs_gold"), D("MRS GOLD", ["\"he left home in his usual health\"", "\"a tall, powerful man\""], hi="a tall, powerful man", foot="as summarised by the defence · " + WM), I("defence")],
"44": [B("ANALYSIS", "the picture in the witness box"), D("WHICH HAT?", ["the ticket collector: \"a low felt hat\"", "other witnesses: \"a high hat\""], circle="a low felt hat", foot="our summary"), I("defence")],
"45": [D("A LIKENESS", ["can find a man —", "and can shape what a witness remembers"], hi="shape what a witness remembers", foot="our analysis"), I("jury"), I("lefroy_face")],
"46": [I("prosecution2"), D("THE LAST EVENING", ["\"You have won your verdict;", "that fellow will be acquitted.\"", "\"Lefroy is a doomed man.\""], hi="a doomed man", foot=WM), I("defence")],
"47": [I("jury"), D("THE VERDICT", ["\"Some day you will learn, when too late,", "that you have murdered me.\""], hi="murdered me", foot=WM), I("lefroy_dock")],
"48": [I("judge"), D("LORD COLERIDGE", ["\"a murder perpetrated on a harmless old man,", "who had done you no wrong\""], hi="a harmless old man", foot=FW), I("newgate")],
"49": [D("A LETTER TO ANNIE", ["\"a saw file… in a common meat pie\"", "\"Dear P., Captain Lefroy has returned.\""], circle="meat pie", foot=WM), I("lefroy_face")],
"50": [B("ANALYSIS", "mad or bad?"), D("WAS HE SANE?", ["Forbes Winslow: \"not responsible for his actions\"", "a petition · about 2,000 names", "the Home Office: no examination"], hi="no examination", foot="our summary"), I("mr_hall")],
"51": [D("STATEMENT · BEFORE EXECUTION", ["looked into all the carriages… a lady", "\"the finding of the jury was just and right\""], hi="just and right", foot="as reported · " + WM), I("lefroy_dock")],
"52": [I("newgate"), D("LEWES PRISON", ["Tuesday 29 November 1881", "executioner: William Marwood"], foot="our card"), B("29 NOVEMBER 1881", "Lewes")],
"53": [D("WHAT THE FACE DID", ["the face → false sightings · a hat in a memory", "the telegram → one address → arrest"], circle="one address", foot="our diagram"), I("lefroy_trial")],
"54": [I("lefroy_face"), D("A FACE CAN FIND A MAN", ["and it can mislead an honest witness"], hi="mislead an honest witness", foot="our card"), I("court")],
"55": [D("ISAAC FREDERICK GOLD", ["aged 64", "killed on the 2 o'clock express", "27 June 1881"], foot="in memory"), I("mrs_gold"), I("brighton_beach"), T("PRECINCT ARCHIVE", "in memory of Isaac Frederick Gold")],
}
CH = {"01": "Cold open", "04": "The two o'clock express", "13": "Preston Park", "22": "The man who walked away",
      "27": "A face in the paper", "33": "Smith Street", "38": "Maidstone", "48": "Lewes", "53": "What caught him"}
FOG = {"02", "10", "12", "20", "25", "33", "52"}
vdir = os.path.dirname(os.path.abspath(__file__))
DEF = I("lefroy_face")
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
