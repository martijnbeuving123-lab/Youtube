"""Builds edit.json for Henry Wainwright (v2 live style). Run: python3 videos/wainwright/make_edit.py"""
import json, os
I = lambda n: f"assets/img/{n}.jpg"
OB = "Old Bailey Proceedings, t18751122-1 · our typed transcription"
NB = "Trial of the Wainwrights (Notable British Trials, 1920) · our typed transcription"
def D(head, lines, hi="", circle="", foot=OB):
    return {"anim": {"kind": "doc", "head": head, "lines": lines, "hi": hi, "circle": circle, "foot": foot}}
def B(text, sub=""): return {"anim": {"kind": "big", "text": text, "sub": sub}}
def T(text, sub): return {"anim": {"kind": "title", "text": text, "sub": sub}}
F = "assets/footage/"
NBT = "Trial of the Wainwrights, 1920 · Internet Archive"
SK = "The Wainwright trial: pen and ink sketches in court, 4 Dec 1875 · Wellcome Collection"
CAP = {
 "nbt_wainwright_oval_crop": f"Henry Wainwright · {NBT}",
 "nbt_wainwright_seated_crop": f"Henry Wainwright · {NBT}",
 "nbt_215_whitechapel_crop": f"No. 215 Whitechapel Road, Wainwright's warehouse · {NBT}",
 "nbt_plan": f"plan of Whitechapel Road, nos. 84 and 215 · {NBT}",
 "nbt_poland_crop": f"Harry Bodkin Poland, for the Crown · {NBT}",
 "wainwright_trial": SK, "trial_spectators": SK, "trial_medical": f"'some medical evidence' · {SK}",
 "trial_dock_police": SK, "trial_waiting_verdict": f"'waiting for the verdict' · {SK}", "trial_counsel": SK,
 "trial_books": SK, "trial_witnesses": SK,
 "wentworth_st": "Wentworth Street, Whitechapel · illustrative · Wellcome Collection",
 "whitechapel_road": "the Whitechapel Road by the London Hospital · engraving · Wellcome Collection",
 "whitechapel_road2": "across the Whitechapel Road · engraving · Wellcome Collection",
 "newgate_gaol": "Newgate Gaol · engraving · Wellcome Collection",
 "newgate_yard": "Newgate Prison: the exercise yard · wood engraving, 1873 · Wellcome Collection",
 "newgate_visitors": "Newgate Prison: visitors at the grille · wood engraving · Wellcome Collection",
 "old_bailey_court": "a court sitting at the Old Bailey · engraving · illustrative · Wellcome Collection",
 "thames_london_bridge": "the Thames by London Bridge · engraving · illustrative · Wellcome Collection",
 "southwark_panorama": "Southwark and London Bridge · etching · illustrative · Wellcome Collection",
}
S = {
"01": [B("FIVE MINUTES", "outside Whitechapel Church · Saturday 11 September 1875"), I("whitechapel_road2"), D("ALFRED STOKES · EVIDENCE", ["two parcels · black American cloth", "\"Oh for God's sake don't drop them\"", "he unties the larger one", "a human hand"], hi="don't drop them", circle="a human hand", foot=OB + " (\"hand\": his evidence)")],
"02": [I("nbt_wainwright_oval_crop"), D("HARRIET LOUISA LANE", ["last seen 11 September 1874"], circle="11 September 1874", foot="our name card"), B("1 YEAR TO THE DAY", "11 Sept 1874 → 11 Sept 1875")],
"03": [F + "carriage.mp4", D("CHARING CROSS HOTEL", ["a letter signed \"E. Frieake\""], circle="E. Frieake", foot="our card"), I("trial_waiting_verdict"), T("PRECINCT ARCHIVE", "Whitechapel · 1874–1875")],
"04": [T("MR AND MRS KING", "Whitechapel Road · 1872"), I("whitechapel_road"), I("nbt_plan"), D("THE WHITECHAPEL ROAD", ["no. 84 · the shop, by the Pavilion Theatre", "no. 215 · the warehouse, across the road"], circle="no. 215", foot="our map card")],
"05": [D("HARRIET LOUISA LANE", ["youngest of nine daughters", "trained as a milliner and dressmaker", "about 23 in 1874"], hi="milliner and dressmaker", foot="our name card · trial record"), I("wentworth_st"), D("A NOTICE", ["\"…Percy King, Esq., of Chelsea,", "to Harriet, ninth daughter of John Lane…\""], circle="Percy King", foot="our typed card · trial record")],
"06": [D("MR AND MRS KING", ["Aug 1872 · first daughter born", "Dec 1873 · second daughter born", "May 1874 · 3 Sidney Square, Mile End"], hi="3 Sidney Square", foot="our timeline"), I("nbt_wainwright_oval_crop"), D("ELLEN WILMORE", ["dressmaker", "Harriet's friend since their apprenticeship"], foot="our name card")],
"07": [D("HENRY WAINWRIGHT · 1874", ["debts over £3,000", "creditors accept 12s in the pound", "July 1874 · tries to pawn a revolver"], hi="debts over £3,000", foot=NB), D("BAYLIS · EVIDENCE", ["10 September 1874", "an order for chloride of lime", "half a hundredweight · packed in a box", "to 84 · it came to 7s. 6d."], hi="chloride of lime", circle="half a hundredweight"), I("nbt_215_whitechapel_crop")],
"08": [I("wentworth_st"), D("3 SIDNEY SQUARE", ["landlady: Mrs Jemima Foster", "notice to leave: Wed 9 Sept", "extended to Fri 11 Sept 1874"], circle="Fri 11 Sept 1874", foot="our card · trial record"), I("nbt_wainwright_seated_crop")],
"09": [D("ELLEN WILMORE · EVIDENCE", ["a grey dress, a black bonnet,", "and a black cape trimmed with lace and velvet", "black jet buttons down the front", "a large pad at the back… a great number of hair-pins"], hi="black jet buttons", circle="hair-pins"), I("wentworth_st")],
"10": [B("4 O'CLOCK", "Friday 11 September 1874"), D("ELLEN WILMORE · EVIDENCE", ["\"she took leave of her children very affectionately\"", "\"she was in very good health and very good spirits\""], hi="very affectionately"), I("whitechapel_road2")],
"11": [T("THE MAN CALLED FRIEAKE", "215 Whitechapel Road"), I("nbt_215_whitechapel_crop"), D("NO. 215 · THE WAREHOUSE", ["about 40 yards deep", "a raised paint room at the far end", "a wooden floor", "a back door to Vine Court"], circle="paint room", foot="our diagram · from the Old Bailey model"), I("nbt_plan")],
"12": [I("whitechapel_road"), D("JAMES KAY · EVIDENCE", ["\"three loud reports of pistol shots\"", "\"about six seconds between the shots\""], hi="three loud reports"), I("nbt_215_whitechapel_crop")],
"13": [B("ANALYSIS", "weighing a memory"), D("THE SHOTS NEXT DOOR", ["for: a work book dated 11 Sept", "for: shots matched the bullets later found", "against: recalled a year later", "against: remembered after the newspapers"], circle="recalled a year later", foot="our summary"), I("trial_witnesses")],
"14": [D("84 WHITECHAPEL ROAD · TUE 15 SEPT 1874", ["\"Where is Mrs. King?\"", "\"I sent her down to Brighton on Saturday morning\"", "\"Oh, I gave her money to buy new ones\""], hi="Brighton", foot=OB + " · Ellen Wilmore"), I("nbt_wainwright_oval_crop")],
"15": [D("MRS ELIZABETH TAYLOR", ["Harriet's sister"], foot="our name card"), D("ELLEN WILMORE · EVIDENCE", ["\"Oh, is it; how like you look\"", "\"she has gone off with my friend Frieake\""], hi="my friend Frieake"), I("whitechapel_road2")],
"16": [D("LETTER · CHARING CROSS HOTEL", ["\"She is now quite content and has solemnly promised", "not to speak to King or any of his friends", "and family again… If her promise is kept", "I intend to marry her in a few weeks…", "E. Frieke. We are just off to Dover.\""], hi="solemnly promised", circle="E. Frieke"), F + "carriage.mp4", I("nbt_wainwright_seated_crop")],
"17": [D("TELEGRAM · 17 OCTOBER 1874", ["From E. Frieake, Dover Pier", "To Miss Wilmore, 6 The Grove, Stratford", "\"We are just off to Paris,", "and mean to have a jolly spree.\""], hi="jolly spree", circle="Dover Pier"), I("thames_london_bridge")],
"18": [D("EDWARD WILLIAM FRIEAKE", ["auctioneer, Whitechapel Road", "friend of Henry Wainwright"], foot="our name card"), D("ASKING QUESTIONS", ["John Lane · Harriet's father", "Ernest Eeles · Charity Organisation Society"], foot="our name card"), I("whitechapel_road")],
"19": [D("E. W. FRIEAKE · EVIDENCE", ["\"Oh, it is not you; it is another Frieake\"", "\"a young fellow about 23 or 24,", "with a slight, black moustache\""], hi="another Frieake"), D("FRIEAKE TO WAINWRIGHT", ["\"Teddy, old man, this is only a get up", "to extort money from me\""], hi="a get up"), I("nbt_wainwright_oval_crop")],
"20": [B("ANALYSIS", "who wrote the letter?"), D("LETTER E · \"FRIEKE\"", ["compared with Thomas Wainwright's letters, 1874–75", "'I am' · 'Wednesday' · the 'r' · the final 'y'"], circle="Thomas Wainwright's", foot="our summary of the handwriting evidence"), I("trial_witnesses")],
"21": [I("whitechapel_road"), D("27 NOVEMBER 1874", ["84 Whitechapel Road destroyed by fire", "insurance claim £3,000 · disputed"], hi="destroyed by fire", foot="our card · trial record"), D("FOR THE CHILDREN", ["£5 a month · paid to Miss Wilmore", "then 5s… then 3s…"], circle="3s", foot="our ledger card")],
"22": [T("A YEAR UNDER THE FLOOR", "1875"), D("1875", ["June · declared bankrupt", "14 July · mortgagee takes no. 215", "in the window: \"The lease of these premises to be sold\""], hi="to be sold", foot="our timeline · Old Bailey evidence"), I("nbt_215_whitechapel_crop")],
"23": [D("AT NO. 215", ["\"a very strong smell\"", "\"…said that the drains were out of order\"", "\"I always put it down to the rubbish\" · Stokes"], hi="a very strong smell"), F + "horse_cab.mp4", I("nbt_plan")],
"24": [D("TWO KINDS OF LIME", ["quicklime → what he expected: destroy", "chloride of lime → retards decomposition", "preserves the surface"], hi="retards decomposition", circle="preserves", foot="our diagram"), D("MR LARKIN · SURGEON", ["\"It retards the decomposition of those parts", "with which it comes in contact\""], hi="retards the decomposition", foot=NB), I("nbt_215_whitechapel_crop")],
"25": [D("10 SEPTEMBER 1875", ["12–1 pm · Pettigrew, ironmonger", "a spade and an axe · 3s · to Thomas Wainwright", "1–2 pm · Rowlandson's, upholsterers", "two yards of black American cloth · to Henry"], hi="black American cloth", circle="a spade and an axe"), I("nbt_wainwright_seated_crop")],
"26": [T("MIND THOSE PARCELS", "Saturday 11 September 1875"), F + "london_crowd.mp4", D("ALFRED PHILIP STOKES", ["brushmaker", "worked for the Wainwrights 17–18 years", "\"Will you carry a parcel for me, Stokes?\""], hi="carry a parcel", foot="our name card · Old Bailey evidence"), I("whitechapel_road2")],
"27": [D("NO. 215 · THE FLOOR", ["straw in a corner", "two parcels · a spade · an axe · a hammer"], circle="two parcels", foot="our plan · from the Old Bailey model"), D("ALFRED STOKES · EVIDENCE", ["\"What is this, sir, it stinks?\"", "\"It is only cat's or dog's dirt\""], hi="it stinks"), I("nbt_plan")],
"28": [D("VINE COURT → WHITECHAPEL CHURCH", ["about a quarter of a mile"], circle="a quarter of a mile", foot="our map card"), D("ALFRED STOKES · EVIDENCE", ["\"I shall have to rest, sir, it is too heavy for me\"", "\"Oh for God's sake don't drop them", "or else you will break them\""], hi="don't drop them"), I("whitechapel_road")],
"29": [I("whitechapel_road2"), D("ALFRED STOKES · EVIDENCE", ["\"Mind those parcels Stokes,", "while I go and fetch a cab\""], hi="Mind those parcels"), B("HE OPENS IT", "the larger parcel")],
"30": [D("LATER ACCOUNT · NOT SWORN EVIDENCE", ["a voice, three times: \"Open that parcel\"", "then: \"Follow that cab!\""], hi="Follow that cab", foot="as reported in the NBT introduction"), F + "horse_cab.mp4", D("THE CAB", ["left into the Commercial Road", "Stokes runs behind"], circle="Stokes runs", foot="our map card")],
"31": [I("whitechapel_road2"), F + "carriage.mp4", D("ALICE DAY", ["aged 20", "ballet dancer, Pavilion Theatre", "\"Don't speak to me, I am thinking\""], hi="I am thinking", foot="our name card · Old Bailey evidence")],
"32": [D("THE ROUTE · ABOUT TWO MILES (OURS)", ["Commercial Road → Leadenhall Street", "Fenchurch Street → London Bridge", "High Street, Borough"], circle="London Bridge", foot="our map card"), D("ALFRED STOKES · EVIDENCE", ["\"they laughed at me and said", "'Man, you must be mad'\""], hi="you must be mad"), I("thames_london_bridge")],
"33": [D("HIGH STREET, BOROUGH · 5.04 PM", ["corner of St Thomas Street"], foot="our card · PC Turner's evidence"), D("ALFRED STOKES · EVIDENCE", ["\"For God's sake run after the man", "with the high hat with the parcels in his hand,", "there is something wrong\""], hi="there is something wrong", circle="high hat"), I("southwark_panorama")],
"34": [I("southwark_panorama"), D("THE HEN AND CHICKENS", ["Thomas Wainwright's ironmonger's shop", "sold up June 1875 · empty"], circle="empty", foot="our card · trial record"), I("trial_dock_police")],
"35": [D("PC TURNER AND PC COX · EVIDENCE", ["\"Do you live here?\" — \"No\"", "\"say nothing and ask no questions", "and there is 50 l. each for you\"", "\"I will give you 100 l., I will give you 200 l.\""], hi="ask no questions", circle="200 l."), D("PC COX · EVIDENCE", ["\"Don't open it, policeman,", "pray don't look at it\""], hi="pray don't look at it"), I("trial_dock_police")],
"36": [D("STONES END POLICE STATION", ["Southwark · Sat 11 Sept 1875", "\"I do not know what they contain,", "a gentleman gave them to me to carry\""], hi="a gentleman gave them", foot=OB + " · Inspector Fox"), D("ALICE DAY", ["charged on the first night", "discharged at the police court", "never tried"], circle="never tried", foot="our card"), I("nbt_wainwright_oval_crop")],
"37": [T("A WOMAN UNKNOWN", "the indictment"), D("THE INDICTMENT", ["the wilful murder of Harriet Louisa Lane", "third count:", "\"the deceased to be a woman unknown\""], circle="a woman unknown"), I("old_bailey_court")],
"38": [I("nbt_215_whitechapel_crop"), D("THE PAINT ROOM FLOOR", ["grave · 5 ft × 2 ft × 2 ft", "\"very largely mixed with chloride of lime\"", "\"human hair of a light colour\""], hi="chloride of lime", circle="5 ft × 2 ft × 2 ft", foot=OB + " · Inspector Fox"), I("nbt_plan")],
"39": [I("trial_medical"), D("THE SURGEONS", ["Frederick George Larkin · Southwark", "Thomas Bond · Westminster Hospital", "lecturer on forensic medicine"], hi="forensic medicine", foot="our name cards"), D("THE REMAINS", ["about 5 feet · slender", "small hands and feet", "aged 20–25 · a wisdom tooth still being cut"], circle="20–25", foot="our card · surgeons' evidence")],
"40": [I("trial_witnesses"), D("JOHN LANE · EVIDENCE", ["\"the scar on the leg, that I was certain of\"", "\"I was given to understand", "it was done by a poker\""], hi="the scar on the leg", circle="a poker"), I("trial_spectators")],
"41": [D("DR BOND · THE SCAR", ["about the size of a shilling", "about 3 in. below the knee", "outer side, right leg", "not visible until the surface was scraped clean"], hi="size of a shilling", circle="scraped clean"), B("A SHILLING", "the size of the scar"), I("trial_medical")],
"42": [D("ONE TOOTH", ["decayed · upper jaw · behind the eye tooth", "\"she only had one decayed,", "and it showed when she laughed and talked\""], hi="when she laughed", foot=OB + " · Larkin, Wilmore"), D("AND", ["ear pierced for an earring", "her boots · her buttons · her hair pad"], circle="hair pad", foot="our card"), I("trial_witnesses")],
"43": [D("HAIR · THREE SLIDES", ["from the spade · from the body · from the grave"], circle="from the grave", foot="our card"), D("DR BOND · EVIDENCE", ["\"they corresponded in colour and substance", "and in the marking of the medullary substance\""], hi="corresponded", foot=NB), I("trial_medical")],
"44": [B("ANALYSIS", "weighing the identification"), D("ON THE SCALES", ["for: the scar, the tooth, the hair", "for: height, hands, age · her buttons, her boots", "against: the defence surgeons' doubts"], circle="against", foot="our summary"), I("trial_counsel")],
"45": [B("ANALYSIS", "what the jury did not hear"), D("EXCLUDED", ["Harriet's words to Ellen Wilmore, 11 Sept 1874", "\"only a statement of intention,", "which might or might not have been carried out\""], hi="statement of intention", circle="EXCLUDED", foot=NB + " · ruling of the Lord Chief Justice"), I("old_bailey_court")],
"46": [D("THOMAS GEORGE WAINWRIGHT", ["aged 30 · arrested 1 October 1875", "charged as accessory"], foot="our name card"), D("SERGEANT FORSTER · EVIDENCE", ["\"I bought a spade and wood-chopper,", "on Friday the 10th September for my brother\""], hi="for my brother"), I("trial_dock_police")],
"47": [T("THE OLD BAILEY", "22 November – 1 December 1875"), I("wainwright_trial"), I("trial_counsel"), I("nbt_poland_crop"), D("THE COURT", ["Lord Chief Justice Sir Alexander Cockburn", "for the Crown: the Attorney-General · Mr Poland", "for Henry: Mr Besley · for Thomas: Mr Moody"], foot="our card · trial record"), I("trial_spectators")],
"48": [I("trial_waiting_verdict"), D("WED 1 DECEMBER 1875", ["jury out 3.45 pm · back 4.38 pm", "\"We do all say he is guilty.\"", "\"Not guilty before, but guilty after.\""], hi="he is guilty", foot=NB)],
"49": [I("nbt_wainwright_seated_crop"), D("HENRY WAINWRIGHT · FROM THE DOCK", ["\"standing as I do now upon the brink of eternity…", "I swear that I am not the murderer", "of the remains found in my possession\""], hi="I swear", circle="not the murderer", foot=NB + ", p. 233")],
"50": [D("THE LORD CHIEF JUSTICE · SENTENCE", ["\"you should have called God to witness", "the rash assertion which has just issued from your lips\"", "\"who had been the mother of your children\""], hi="rash assertion", foot=NB), B("SEVEN YEARS", "Thomas Wainwright · penal servitude"), I("trial_books")],
"51": [B("ANALYSIS", "two brothers, two stories"), D("REPORTED · NEVER TESTED IN COURT", ["Henry (Times, 21 Dec 1875): Thomas killed her", "Thomas (reported): Henry alone was the murderer"], circle="NEVER TESTED", foot="our card"), I("nbt_wainwright_oval_crop")],
"52": [I("newgate_gaol"), F + "crowd.mp4", D("NEWGATE · TUESDAY 21 DECEMBER 1875", ["spectators: about 60 by invitation (NBT)", "some accounts say about 200"], circle="about 60", foot="our card"), I("newgate_yard")],
"53": [T("THE PARCEL THAT WAS OPENED", "what the case left behind"), D("THE PLAN · WHAT HAPPENED", ["chloride of lime → no body · it preserved her", "Frieake letters → no questions · Ellen kept asking", "the parcels → no trace · Stokes opened one"], hi="Stokes opened one", foot="our diagram"), D("STOKES", ["£30, ordered by the judge"], circle="£30", foot=NB), F + "procession.mp4"],
"54": [D("IDENTIFICATION WITHOUT A FACE", ["scar · a father's memory", "tooth · a friend's description", "hair · the microscope", "height · age · hands · buttons · boots · hair pad"], hi="the microscope", foot="our card"), I("trial_books"), I("trial_medical")],
"55": [I("wentworth_st"), D("HARRIET LOUISA LANE", ["last seen 11 September 1874", "Ellen Wilmore · John Lane · Alfred Stokes", "PC Henry Turner · PC Arthur Cox", "who would not let her disappear"], hi="would not let her disappear", foot="our card"), B("CASE CLOSED", "Whitechapel · 1875")],
}
CH = {"01": "Cold open", "04": "Mr and Mrs King", "11": "The man called Frieake", "22": "A year under the floor",
      "26": "Mind those parcels", "38": "A woman unknown", "47": "The Old Bailey and Newgate", "53": "The parcel that was opened"}
FOG = {"01", "04", "08", "10", "12", "21", "28", "29", "31", "32", "33", "34", "52", "55"}
vdir = os.path.dirname(os.path.abspath(__file__))
FCAP = {F + "carriage.mp4": "a carriage in a London street, 1910 · illustrative · Library of Congress",
        F + "london_crowd.mp4": "a London crowd, 1910 · illustrative · Library of Congress",
        F + "procession.mp4": "a London procession, 1910 · illustrative · Library of Congress",
        F + "horse_cab.mp4": "horses and carriages, 1897 · illustrative · Library of Congress",
        F + "crowd.mp4": "a crowd, 1901 · illustrative · Library of Congress"}
DEF = I("nbt_wainwright_oval_crop")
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
