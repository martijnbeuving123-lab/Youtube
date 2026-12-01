#!/usr/bin/env python3
"""Script source for the Cream video: writes beats.json and script.md.

    python3 videos/cream/make_script.py

Each beat: (id, on-screen description, narration, visual, motion, caption, visual2).
All quotes are from the Old Bailey record t18921017-962 unless marked otherwise.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
I = lambda n: f"assets/img/{n}.jpg"
C = lambda n: f"assets/cards/{n}.png"

B = [
# ---------- COLD OPEN ----------
("01", "card: 'ONLY ONE PERSON KNEW' · Matilda Clover, 27 Lambeth Road · died 21 October 1891", C("c01_onlyone"), "in", None, None,
 "In the last week of November 1891, only one person in London knew that Matilda Clover had been murdered."),
("02", "card: the death certificate wording, 'primarily, delirium tremens, secondly, syncope'", C("c02_certificate"), "in", None, None,
 "Her doctor did not know. He had signed her death certificate a month before: delirium tremens, and a failing heart. She was twenty-seven, he had been treating her for drink, and nobody asked any more questions. She was buried in a parish grave at Tooting."),
("03", "archive: Sir William Broadbent (Vanity Fair, 1902). Slow push-in.", I("broadbent"), "in", "Sir William Broadbent · Vanity Fair, 1902", None,
 "Then, at the end of November, a letter arrived for one of the most eminent physicians in London, Dr William Broadbent. It said that Miss Clover, of 27 Lambeth Road, had died \"through being poisoned by strychnine\". It said that Broadbent had done it. And it offered to keep quiet for two thousand five hundred pounds."),
("04", "letter card: excerpt of the Broadbent letter, 26 November 1891, typewriter, red underline on 'strychnine'", C("c04_letter"), "in", None, None,
 "Broadbent had never heard of Matilda Clover. He did the sensible thing, and handed the letter to the police. Whoever wrote it was the only person alive who knew what was in her body. He had put a murder in writing, and posted it."),
("05", "timeline card: 30 Nov 1891 letter to police → 11 Apr 1892 two more deaths → 5 May exhumation → June arrest", C("c05_gap"), "in", None, None,
 "And for about six months, nothing came of it. The inspector in charge of the Lambeth poisonings would tell the Old Bailey that he never heard of that letter until after the arrest. By then two more women were dead. And the writer had named, among his victims, a woman who was still alive. She would come to court to say so."),
("06", "title card: PRECINCT ARCHIVE · Case file: Dr Thomas Neill Cream · Lambeth, 1892", C("c06_title"), "still", None, None,
 "This is Precinct Archive. Case file: Dr Thomas Neill Cream, Lambeth, 1892. The poisoner who could not stop writing it down."),
# ---------- ACT 1: LAMBETH ----------
("07", "archive photo: St Thomas's Hospital seen across the Thames. Slow pan left.", I("st_thomas_river"), "left", "St Thomas's Hospital, Lambeth · period photograph", None,
 "Lambeth in 1891 sat on the south bank of the Thames, facing the Houses of Parliament across the water. Along the river stood the long blocks of St Thomas's Hospital, one of the great teaching hospitals of London. Behind them ran streets of lodging houses, pubs and music halls: the Westminster Bridge Road, the Waterloo Road, Stamford Street."),
("08", "archive: Westminster and Lambeth seen from a balloon (lithograph). Slow zoom to the south bank.", I("balloon_view"), "in", "Westminster and Lambeth from a balloon · period lithograph", None,
 "This was the poorer side of the river. Many of the young women in its rented rooms earned their living on the streets around the bridges. The newspapers had harder words for them. The record calls them by their names, and so will this file."),
("09", "archive: Thomas Neill Cream, about 1890. Slow push-in on the eyes and spectacles.", I("cream_portrait"), "in", "Thomas Neill Cream, about 1890 · public domain", None,
 "On the 7th of October 1891, a new lodger took the second-floor front room at 103 Lambeth Palace Road, a few minutes from the hospital. He called himself Dr Neill. He was in his early forties, balding, with a heavy moustache and spectacles. His optician noted that month that his left eye \"turned inwards towards the nose, giving him a decided squint\"."),
("10", "archive photo: Illinois State Penitentiary, Joliet, about 1890. Pan right.", I("joliet"), "right", "Illinois State Penitentiary, Joliet · about 1890 · Library of Congress", None,
 "His full name was Thomas Neill Cream. Born in Glasgow in 1850, raised in Canada, he had qualified in medicine at McGill University in Montreal and studied for a time at St Thomas's, the hospital down the road. He had landed at Liverpool a week earlier. Three months before that, he had walked out of the Illinois State Penitentiary at Joliet."),
("11", "card: ILLINOIS, 1881 · convicted: murder of Daniel Stott, strychnine · life sentence · commuted 1891", C("c11_illinois"), "in", None, None,
 "In 1881 an Illinois court had convicted him of murdering a man named Daniel Stott with strychnine, sent as a medicine for epilepsy. He was given life. After ten years, the governor of Illinois commuted the sentence. There had been other deaths around his practices in Canada and Chicago, but those are suspicions that were never tested in court, and this file leaves them there."),
("12", "card: 'HOLD ON TO THAT' · Stott's death first put down to natural causes; Cream wrote to the coroner", C("c12_hold"), "in", None, None,
 "There was one more thing about that Illinois case that matters to this story. Daniel Stott's death had first been put down to natural causes. It was Cream himself who wrote to the authorities, blaming the chemist who had made up the medicine. By his own letters, he drew attention to a death no one was investigating. Hold on to that."),
("13", "archive: Canterbury music hall handbill, Westminster Bridge Road, 1886. Slow tilt down.", I("canterbury_bill"), "in", "Canterbury music hall, Westminster Bridge Road · handbill, 1886", None,
 "Within days of arriving, the new lodger was out at night. Witnesses would place him at the King Lud on Ludgate Circus, at Gatti's music hall, at the Alhambra in Leicester Square. He told the women he met that he was a doctor from America, that he had studied at St Thomas's, that he had come to London to claim some property."),
("14", "map (ours): Lambeth, 1891 · 103 Lambeth Palace Road, 8 Duke Street, 27 Lambeth Road, 118 Stamford Street", C("m14_lambeth"), "in", None, None,
 "On the night of Tuesday the 13th of October, Ellen Donworth, who was nineteen and lived at 8 Duke Street, off the Westminster Bridge Road, was taken ill with violent fits. She died before she could tell anyone much. The coroner's inquest heard she had been poisoned with strychnine."),
("15", "card: THE LETTERS, I · 19 Oct 1891 'A. O'Brien, Detective' to the coroner · 5 Nov 1891 to Frederick Smith, 186 Strand", C("c15_letters1"), "in", None, None,
 "Then the letters began. On the 19th of October the Donworth coroner received one signed \"A. O'Brien, Detective\". If the coroner and his \"satellites\" failed to find the murderer, the writer would do it for them, provided the government paid him three hundred thousand pounds. \"No pay unless successful.\" On the 5th of November, Frederick Smith, of W. H. Smith and Son on the Strand, opened a letter accusing him of the murder, and offering to sell him the evidence."),
("16", "analysis card: 'Every letter names the poison' · an inference, not a fact from the file", C("c16_analysis"), "in", None, None,
 "Read now, these letters look ridiculous. But look at what they share. Every one of them names the poison. Every one of them knows things about the death that had not been widely reported. That is an inference, not a fact from the file, but it is exactly the pattern the prosecution would build its case on, a year later."),
# ---------- MATILDA CLOVER ----------
("17", "archive: Lambeth street scene, period photograph (not the house). Slow push-in.", I("villiers_chemist"), "in", "A London street of the period · not 27 Lambeth Road", None,
 "Matilda Clover lived in two rooms on the top floor of 27 Lambeth Road with her little boy, who was about two. The house was kept by a Mrs Phillips, and the servant was a young woman named Lucy Rose."),
("18", "quote card: 'tall and broad … a heavy moustache … a high silk hat' · Lucy Rose", C("c18_rose"), "in", None, None,
 "On the evening of Tuesday the 20th of October, Lucy Rose let Matilda in with a man. In the light of a small paraffin lamp in the hall, she saw that he was \"tall and broad\", with \"a heavy moustache\", a cape, and \"a high silk hat\". In court she looked at the man in the dock and said she did not recognise him. The defence would make the most of that."),
("19", "archive: St Thomas's Hospital from upstream, at dusk (watercolour). Very slow zoom.", I("st_thomas_upstream"), "in", "St Thomas's Hospital from upstream · period watercolour", None,
 "At about three in the morning, Lucy Rose was woken by screams from the room above. She found Matilda lying across the foot of the bed, her head fixed between the bedstead and the wall. The fits came and went. Between them, she was calm, and quite clear."),
("20", "quote card: 'I think I am going to die, and I should like to see my baby.' · Matilda Clover, 21 October 1891", C("c20_baby"), "still", None, None,
 "In one of those calm moments she said: \"I think I am going to die, and I should like to see my baby.\" She died at a quarter to nine that morning."),
("21", "card: the certificate again, with 'I only saw her when she was dead' (Dr Robert Graham)", C("c21_graham"), "in", None, None,
 "Her doctor, Robert Graham, had been treating her for drink. He was at a confinement that morning and did not see her alive. He came afterwards, looked at the body, and wrote: \"primarily, delirium tremens, secondly, syncope\". The judge asked him about the form, which said he had attended her last illness. He had not. In his own words: \"I only saw her when she was dead.\""),
("22", "analysis card: 'Nobody had put strychnine in his mind' · interpretation", C("c22_analysis"), "in", None, None,
 "It is easy to blame Graham. But look at what was in front of him: a young woman he had been treating for drink, a night of fits and sweating, and a household that told him the same story. Strychnine was not in his mind, because nobody had put it there. Only one person could have."),
("23", "letter card: the Broadbent letter, full excerpt, 'London, November 26th, 1891'", C("c23_letterfull"), "in", None, None,
 "Five weeks later, that person did. \"Miss Clover, who until a short time ago lived at 27, Lambeth Road, died at the above address on the 20th October, through being poisoned by strychnine. After her death a search of her effects was made, and evidence was found which showed that you not only gave her the medicine which caused her death, but that you had been hired for the purpose of poisoning her.\""),
("24", "card: '20th October' vs 'died 21st, 8.45 a.m.' side by side", C("c24_dates"), "in", None, None,
 "There is one more detail in that letter. It gives the date of death as the 20th of October. Matilda Clover died on the morning of the 21st. The writer seems to have counted from the evening she was given something, not the morning she died. Again, that is an inference, not a fact from the file."),
("25", "archive photo: the Thames Embankment, about 1890 (photochrom). Pan left.", I("embankment_1890"), "left", "The Thames Embankment, about 1890 · Library of Congress", None,
 "Broadbent gave the letter to Scotland Yard on the 30th of November. By later accounts, detectives watched the place where the money was to be handed over. Nobody came. And the letter was filed."),
("26", "map (ours): 103 Lambeth Palace Road to 27 Lambeth Road, a short walk", C("m26_walk"), "in", None, None,
 "Meanwhile, at 103 Lambeth Palace Road, the lodger had asked his landlady's daughter, Emily Sleaper, for a favour. Would she take a letter round to a house in the Lambeth Road? He knew a young lady there, he said, and \"he thought she had been poisoned; he wanted to find out if she was dead or not\". She had a child."),
("27", "quote card: 'he said he knew who poisoned the young lady … it was Lord Russell' · Emily Sleaper", C("c27_russell"), "in", None, None,
 "Emily Sleaper agreed, then thought better of it, and did not go. Later he told her he knew who had poisoned the young lady. It was Lord Russell, he said, whose divorce case was then in all the newspapers."),
# ---------- LOO HARVEY ----------
("28", "archive: the Embankment near Charing Cross, 1890s stereograph. Slow push-in.", I("embankment_1897_crop"), "in", "The Thames Embankment · stereograph, 1897 · Library of Congress", None,
 "In those same days, in late October, a young woman named Louisa Harris, who went by Loo Harvey, met a doctor at the Alhambra. He spent the night with her, and in the morning noticed some spots on her forehead. He would bring her some pills for them, he said. They arranged to meet that evening on the Embankment, near Charing Cross station."),
("29", "card: 'I pretended to take them … I threw the pills away behind me' · Louisa Harris", C("c29_harvey"), "in", None, None,
 "Her partner, Charles Harvey, followed on the other side of the road. The doctor took two long, pale pills out of his waistcoat pocket, wrapped in tissue paper, and told her to swallow them there and then, without biting them. She pretended to. She slipped them into her other hand. He asked to see her right hand, then her left. By then, she said, \"I threw the pills away behind me\"."),
("30", "archive photo: Westminster Bridge and St Thomas's Hospital, 1887 stereograph. Pan right.", I("westminster_bridge_crop"), "right", "Westminster Bridge and St Thomas's Hospital · stereograph, 1887 · Library of Congress", None,
 "He gave her five shillings for the music hall, promised to meet her at eleven, and walked off towards St Thomas's and Westminster Bridge. He never came. About a month later she saw him at the corner of Piccadilly and Regent Street. He did not seem to know her. When she told him her name, Loo Harvey, he said nothing more, and walked sharply away. Could a man who had forgotten her face still remember her name?"),
# ---------- ACT 2: SPRING 1892 ----------
("31", "archive photo: Château Frontenac and Dufferin Terrace, Quebec, about 1890", I("quebec"), "left", "Quebec, about 1890 · Library of Congress", None,
 "In January 1892 he sailed for Canada. Before leaving he had become engaged to a young woman from Berkhamsted, Laura Sabbatini, and made a will in her favour. At Blanchard's Hotel in Quebec, a travelling salesman named John McCulloch had the room next to his."),
("32", "quote card: 'That is poison' · and false whiskers 'to prevent identification' · John McCulloch", C("c32_mcculloch"), "in", None, None,
 "McCulloch told the Old Bailey that the doctor opened a tin trunk, took out a cash box, and from it a small, wide-mouthed bottle of white crystals. \"That is poison,\" he said. He showed him a box of capsules, and a pair of false whiskers, \"to prevent identification\"."),
("33", "map (ours): 118 Stamford Street · PC Cumley's beat, 1.45 a.m., 12 April 1892", C("m33_stamford"), "in", None, None,
 "On the 2nd of April he was back in the same room in Lambeth Palace Road. Nine days later, two young women who shared rooms at 118 Stamford Street had a visitor: Alice Marsh, who was twenty-one, and Emma Shrivell, who was eighteen. At about a quarter to two in the morning, Police Constable George Cumley, walking his beat, saw a man let out of number 118 by Emma Shrivell."),
("34", "quote card: 'he had glasses; he had a moustache, no whiskers' · PC George Cumley", C("c34_cumley"), "in", None, None,
 "By the street lamp opposite the door, Cumley saw a dark overcoat, a high silk hat, and glasses. \"He had a moustache, no whiskers.\" The man walked away briskly. It was a cold morning."),
("35", "archive photo: Fleet Street, 1890s stereograph (the newspapers)", I("fleet_street_crop"), "in", "Fleet Street · stereograph, 1896 · Library of Congress", None,
 "Within the hour both women were in agony. Constables carried them out to a cab. Alice Marsh died on the way to hospital, and Emma Shrivell soon after. At first the inquest thought of food poisoning. Then strychnine was named. Now the papers had a story, and a name for it: the Lambeth poisoner."),
("36", "card: THE LETTERS, II · 25 Apr 1892 to Dr Joseph Harper, Barnstaple · 2 May 1892 'Wm. H. Murray' to the coroner", C("c36_letters2"), "in", None, None,
 "And the letters began again. On the 25th of April, a doctor in Barnstaple, Joseph Harper, received one accusing his son Walter, a medical student, of the Stamford Street murders, with newspaper cuttings enclosed. On the 2nd of May, a letter signed \"Wm. H. Murray\" reached the coroner, for the jury: \"one of my operators has positive proof that Walter Harper\" was \"responsible for the death\"."),
("37", "quote card: 'I had never spoken to the prisoner — I knew him by sight.' · Walter Harper", C("c37_harper"), "in", None, None,
 "Walter Harper had lodged at 103 Lambeth Palace Road too. He told the court: \"I had never spoken to the prisoner. I knew him by sight.\" The poisoner had picked, as his scapegoat, a young man from under his own roof."),
# ---------- THE INVESTIGATION ----------
("38", "archive photo: the Houses of Parliament from Lambeth Bridge. Slow pan.", I("parliament_lambeth"), "left", "Westminster from the Lambeth side · period photograph", None,
 "Inspector George Harvey of L Division, the Lambeth police, had charge of all four deaths. What he did next was not clever. It was thorough. He sent his officers \"to all parts of London to make inquiries\" among the women of the streets. On the 28th of April, one of those reports gave him a name he had never heard: Matilda Clover. He went to see Lucy Rose."),
("39", "analysis card: 'The letter was not forwarded to me' · half a year in the file", C("c39_analysis"), "in", None, None,
 "Pause on those dates. The Broadbent letter, naming Clover and naming strychnine, had been with the police since the 30th of November. Inspector Harvey told the court plainly that it \"was not forwarded to me\". He first heard of it at Bow Street, after the arrest. Why it lay unconnected is not explained in the record. What the record does show is the gap: about half a year, and two more women dead."),
("40", "card: EXHUMATION · Tooting cemetery · 5 May 1892 · coffin plate 'M. Clover, 27 years'", C("c40_exhume"), "in", None, None,
 "Harvey went to the Home Office. On the 5th of May, a coffin with the plate \"M. Clover, 27 years\" was lifted from a dry grave in the parish cemetery at Tooting. The next day it was opened for Dr Thomas Stevenson of Guy's Hospital, one of the government's analysts."),
("41", "archive: Sir Thomas Stevenson (Vanity Fair, 1899). Slow push-in.", I("stevenson"), "in", "Dr (later Sir) Thomas Stevenson · Vanity Fair, 1899", None,
 "Stevenson found the body, in his words, \"for the most part in a very good state of preservation\". He could find no disease in the brain, the heart, the stomach or the kidneys that would explain her death. He took the organs back to his laboratory, looking for alkaloid poisons, of which strychnine is one."),
("42", "diagram (ours): the frog test · extract injected → 'tetanic convulsions', forelegs 'clasped across the chest'", C("c42_frog"), "in", None, None,
 "Chemistry could pull the alkaloid out of the tissue. The final check was still a living one. Stevenson injected his extract under the skin of a frog's back. It went rigid, with \"tetanic convulsions\", its forelegs \"clasped across the chest\". The classic picture of strychnine."),
("43", "card (ours): 1/16 grain found · 1/12 grain = maximum medicinal dose · ~1 grain usually fatal", C("c43_dose"), "in", None, None,
 "Then he weighed it. From about two pounds of material, one sixteenth of a grain. On its own, that is close to a medicinal dose. But she had vomited again and again, and her stomach was empty. A fatal dose, he said, was usually about one grain. Everything he found pointed \"to a much larger dose\"."),
("44", "analysis card: DELIRIUM TREMENS vs STRYCHNINE · 'no real intermission' vs 'perfectly sensible'", C("c44_dt"), "in", None, None,
 "Stevenson also answered the certificate. In delirium tremens, he said, \"there is no real intermission\"; the patient stays confused and agitated throughout. In strychnine poisoning the spasms pass, and the patient is \"perfectly sensible\" until the next. Lucy Rose had described exactly that: the fits, the calm, and in the calm, a request to see her baby."),
# ---------- ACT 3: THE MAN WHO KEPT TALKING ----------
("45", "archive photo: Westminster Bridge and St Thomas's, 1887 (detail). Slow push-in.", I("westminster_bridge"), "in", "Westminster Bridge · stereograph, 1887 · Library of Congress", None,
 "By May, Dr Neill had two new friends, both met through a photographer on the Westminster Bridge Road. One was John Haynes, an engineer out of work, who by later accounts had done detective work in his time. The other was Patrick McIntyre, a sergeant in the Criminal Investigation Department."),
("46", "card: Haynes's notes · 'Walter J. Harper … student at St. Thomas's' · Café Paris, Ludgate Hill", C("c46_haynes"), "in", None, None,
 "He told Haynes he was being followed. Not because of anything he had done, he said, but because the police were watching another man in his house: Walter Harper. Then, over dinner at a café on Ludgate Hill, he set out a whole case against Harper, and Haynes wrote it down. He was, he told the court, \"always provided with pencil and paper\"."),
("47", "quote card: 'as he would serve them as he had done the girls Clover and Harvey' · Sgt McIntyre", C("c47_mcintyre"), "in", None, None,
 "On the 24th of May, ill in bed, he told Sergeant McIntyre a story. A detective named Murray had stopped him in the street and shown him a letter sent to the two girls in Stamford Street. It warned them to beware of Dr Harper, \"as he would serve them as he had done the girls Clover and Harvey\"."),
("48", "card: CLOVER — certified as drink · HARVEY — alive", C("c48_names"), "in", None, None,
 "McIntyre had never heard of a detective called Murray. But he heard the names. Clover: the woman almost nobody knew had been poisoned. And Harvey. Loo Harvey, who had thrown the pills away on the Embankment, and was very much alive."),
("49", "card: handwriting · 'the same person' · Walter de Grey Birch, British Museum", C("c49_hand"), "in", None, None,
 "McIntyre asked for a sample of his handwriting. A manuscripts expert from the British Museum, Walter de Grey Birch, would compare it with the letter to Broadbent and judge them \"in the handwriting of the same person\". In early June 1892, Dr Neill was arrested, first on a charge of blackmail. In July, the inquest on Matilda Clover found that she had died of strychnine, given by \"Thomas Neill\"."),
# ---------- THE TRIAL ----------
("50", "archive engraving: a trial in the Justice Hall of the Old Bailey (earlier period). Slow push-in.", I("old_bailey_court"), "in", "The Old Bailey courtroom · earlier engraving", None,
 "The trial opened at the Old Bailey on the 17th of October 1892, before Mr Justice Hawkins. The Attorney-General himself, Sir Charles Russell, led for the Crown. The charge was one murder: Matilda Clover's."),
("51", "analysis card: WHAT THE JURY DID NOT HEAR · the vanished letter · her words about the pills", C("c51_kept"), "in", None, None,
 "Two things were kept from the jury. A letter Lucy Rose had read on Matilda's table the day before, which then vanished, because nothing tied it to the prisoner. And Matilda's own words, that she had been poisoned by pills. The judge was not satisfied that she believed she was dying, the test for a dying declaration. But the Crown was allowed to bring in the other deaths, and the attempt on Loo Harvey, to show who had done this, and how."),
("52", "quote card: 'Loo Harvey' · 'he did not speak again, but walked sharp away' · Louisa Harris", C("c52_witness"), "in", None, None,
 "So Louisa Harris stood in the witness box and described him: the cross-eyed doctor with a moustache and spectacles, an old-fashioned gold watch, and pills for the spots on her forehead. She was alive because she had not trusted him."),
("53", "card: GUILTY — DEATH · commended: Inspectors Tunbridge, Harvey, McIntyre, Sgt Ward, PCs Cumley and Eversfield", C("c53_verdict"), "in", None, None,
 "On the 21st of October the jury was out, reportedly, for about twelve minutes. Guilty. The sentence was death. The court and the grand jury commended the officers by name: Inspectors Tunbridge, Harvey and McIntyre, Sergeant Ward, and Constables Cumley and Eversfield."),
("54", "archive engraving: Newgate Gaol, the front. Slow pan.", I("newgate"), "left", "Newgate Gaol · period engraving", None,
 "Thomas Neill Cream was hanged at Newgate on the 15th of November 1892."),
# ---------- LEGEND AND LEGACY ----------
("55", "contested card: 'I am Jack the…' · source: the hangman only · Cream in prison in Illinois in 1888", C("c55_legend"), "in", None, None,
 "Then came the legend. The hangman, James Billington, later claimed that as the trap opened, Cream said, \"I am Jack the…\". No one else at the execution recorded it. And the Whitechapel murders happened in 1888, when Cream was in prison in Illinois. The story survives because it is a neater ending than the truth. The record does not need it."),
("56", "analysis card: WHAT CAUGHT HIM · his own words · police legwork · a frog and a balance", C("c56_caught"), "in", None, None,
 "So what caught the Lambeth poisoner? Not new science; Stevenson's methods were decades old. Not a flash of deduction, either; the most important letter lay in a file for months. He was caught by what he could not stop doing: writing, and talking, about deaths that only the killer could know were murders. And police work turned that into proof: an inspector's door-to-door inquiries, a constable who remembered a silk hat under a street lamp, a sergeant who listened."),
("57", "card: the names, remembered with respect", C("c57_names"), "still", None, None,
 "Remember them with respect. Ellen Donworth, nineteen. Matilda Clover, twenty-seven. Alice Marsh, twenty-one. Emma Shrivell, eighteen. And Louisa Harris, who threw the pills away, and lived to say so in court."),
("58", "end card: PRECINCT ARCHIVE · case file closed", C("c58_end"), "still", None, None,
 "This case file is closed. New case files arrive every day on Precinct Archive."),
]

ANGLE = ("The Lambeth poisonings were solved less by forensic science than by the poisoner's own words. "
         "On 26 November 1891 he told a famous physician in writing that Matilda Clover had been poisoned with "
         "strychnine, when her death was certified as drink and nobody else knew; the police held that letter for "
         "about six months before the inspector in charge heard of it. The break came because Cream kept talking: to "
         "his landlady's daughter, to a lodger, to a CID sergeant, and in listing his 'victims' he named Louisa Harris "
         "('Loo Harvey'), who was alive and testified against him. The video shows, from the verbatim Old Bailey "
         "record, what the jury heard and did not hear, and refutes the 'I am Jack the…' legend on the dates.")

V2 = {"04": "strychnine_paper", "11": "strychnine_page", "15": "fleet_street_crop", "16": "st_thomas_north",
      "21": "st_thomas_river", "22": "villiers_chemist", "23": "broadbent", "26": "balloon_view",
      "29": "embankment_1890", "32": "quebec", "33": "st_thomas_north", "36": "fleet_street_crop",
      "38": "st_thomas_north", "39": "embankment_1897_crop", "41": "strychnine_page", "44": "stevenson",
      "46": "westminster_bridge_crop", "47": "embankment_1897_crop", "49": "cream_portrait",
      "51": "old_bailey_court", "53": "newgate", "56": "cream_portrait", "03": "strychnine_paper"}
beats = [{"id": b[0], "screen": b[1], "text": b[6]} for b in B]
json.dump(beats, open(os.path.join(HERE, "beats.json"), "w"), indent=1, ensure_ascii=False)
edit = {"music_db": -23,
        "chapters": {"01": "The letter only the killer could write", "07": "Lambeth, 1891",
                     "17": "Matilda Clover", "28": "Loo Harvey", "31": "Spring 1892: Stamford Street",
                     "38": "Six months in a file", "45": "The man who kept talking",
                     "50": "The trial", "55": "The legend and the record"},
        "beats": []}
act_starts = {"07", "17", "28", "31", "38", "45", "50", "55"}
for b in B:
    e = {"id": b[0], "visual": b[2], "motion": b[3]}
    if b[4]:
        e["caption"] = b[4]
    if b[5] or b[0] in V2:
        e["visual2"] = b[5] or I(V2[b[0]])
    if b[0] in act_starts:
        e["pause_before"] = 1.4
    edit["beats"].append(e)
json.dump(edit, open(os.path.join(HERE, "edit.json"), "w"), indent=1, ensure_ascii=False)

words = sum(len(b[6].split()) for b in B)
with open(os.path.join(HERE, "script.md"), "w") as f:
    f.write("# The Thomas Neill Cream case — script\n\n")
    f.write("Working title: **Dr Thomas Neill Cream: The Poisoner Who Wrote It Down (1892)** (final title in metadata.md)\n")
    f.write("Format: one video, about 20 minutes. Narrator: Kokoro bm_george (local). British spelling.\n")
    f.write("Each beat = one visual block. `[ON SCREEN: …]` is the image or graphic; the lines under it are the narration exactly as voiced. "
            "Period images that are not of the actual people or places are captioned as period images; nothing generic is presented as case evidence.\n\n")
    f.write(f"**Angle (originality rule 1):** {ANGLE}\n\n")
    f.write("**Analysis passages (rule 2):** beat 16 (what the letters share), 22 (Dr Graham's certificate), 24 (the date in the "
            "Broadbent letter), 39 (six months in a file), 44 (delirium tremens vs strychnine), 51 (what the jury did not hear), "
            "56 (what caught him). Contested points hedged: 'by later accounts' (the watch for the blackmailer; Haynes's detective "
            "past), 'reportedly' (twelve minutes), the Billington legend.\n\n")
    f.write("**Opening (rule 3):** a 'hidden knowledge' cold open (only one person knew), unlike the last openings "
            "(quote, question, jury/microscope, date-and-place, reconstruction, telegram). Hook scores (hookscore.py, 5 options): "
            "'only one person in London knew' 45, 'one of them was not dead' 47 (used as the flash-forward in beat 05), "
            "'could not stop telling people' 42, 'caught by 7 letters' 42, 'six months to read a confession' ~40. ADDRESS is "
            "low by design (voice.md).\n\n")
    f.write(f"Words: {words}. Beats: {len(B)}.\n\n---\n\n")
    for b in B:
        f.write(f"**{b[0]}** [ON SCREEN: {b[1]}]\n\n{b[6]}\n\n")
print("beats", len(B), "words", words)
