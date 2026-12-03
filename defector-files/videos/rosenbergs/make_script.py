"""Source of truth for the Rosenberg script: writes beats.json, script.md and chapters.json (run from anywhere)."""
import json, os

D = os.path.dirname(os.path.abspath(__file__))

HEAD = """# Script — Julius and Ethel Rosenberg: the brother's sentence and the codebreakers' cable (The Defector Files)

**Angle (originality rule 1):** the usual telling is "the atom spies who gave Stalin the bomb", or
its mirror, "an innocent couple framed". This file stays inside one family and asks a narrower
question: what did the evidence ever show about Ethel? It sets two sworn statements by her
brother, David Greenglass (August 1950: "I never spoke to my sister about this at all"; March
1951: she typed the notes), against the Soviet cables decrypted by Venona, which the jury never
heard and which say she *knew* about her husband's work but, in the codebreakers' own reading,
"does not work". The record supports a spy ring run by Julius; it does not support the one act
the jury was told Ethel performed. Our Fuchs video told the chain Fuchs → Gold → Greenglass;
this one starts where that chain ends.

**Analysis passages (rule 2):** beats 22-23 (reading the November 1944 cable), 34 (the lever:
what the officials' words show and do not show), 37 (two versions of the typing), 49 (the
President's picture vs the cable), 51-54 (what Venona proved: Haynes & Klehr, Vassiliev, Sobell,
Gardner — marked contested), 57-59 (the verdict of the file).

**Opening (rule 3):** a sworn-statement pair: the same witness, the same courthouse, two answers
seven months apart, quoted from the record; no date-and-place scene, no cost ledger. Not the
cost-first ledger of Ames, the evidence problem of Fuchs, the assignment contradiction of
Hanssen, the object of Abel, the scene behind glass of Duquesne, or the date lead of the 2.4-minute
Rosenberg pilot (which is private and is not reused).

**Experiment (weekly plan, 3 Dec):** long title formula = number + twist; Short hook = question.

## Hooks (yt-script hookscore.py; the scorer rewards "you", which this channel avoids)
See hooks.txt for scores. Kept: the two-statements hook.

## Script
"""

B = [
# --- cold open
("Card (quote): 'I never spoke to my sister about this at all.' — David Greenglass, grand jury, August 7, 1950.",
 "August seventh, 1950. A federal grand jury in New York. A twenty-eight-year-old machinist, under arrest for atomic espionage, is asked about his older sister. His answer goes into the record. I said before, and say it again, honestly, this is a fact: I never spoke to my sister about this at all."),
("Card: 'MARCH 1951 · THE SAME WITNESS'; then the Foley Square courthouses.",
 "March 1951. The same man, in the same federal court in Manhattan, under oath again. Now he tells a jury that his sister sat at a typewriter in her living room and typed up his notes on the atomic bomb."),
("Ethel Rosenberg, arrest photograph, 1950, slow push.",
 "Between those two statements, about seven months apart, the case against Ethel Rosenberg was built. On June nineteenth, 1953, she was put to death at Sing Sing prison in New York, minutes after her husband, Julius. They left two sons, aged ten and six."),
("Card: 'THE CABLES THE JURY NEVER HEARD'.",
 "Nearly fifty years later, her brother said he could not actually remember her typing anything. And the Soviet cables broken by American codebreakers, which the jury never heard, say something more complicated than either her prosecutors or her defenders claimed."),
("Julius and Ethel Rosenberg behind the wire screen of the van, 1951.",
 "This file puts the brother's words and those cables side by side. It does not ask whether there was a Rosenberg spy ring. There was. It asks a narrower question: what did the evidence ever show about Ethel? Hold on to that."),
("Card: title — THE DEFECTOR FILES.",
 "This is The Defector Files."),
# --- the family
("Lower East Side street, about 1900s (archive), slow pan.",
 "Ethel Greenglass was born on September twenty-eighth, 1915, in Manhattan, to a Jewish immigrant family on the Lower East Side. She wanted to be an actress and a singer. She took a secretarial job at a shipping company instead, became involved in a labor dispute there, and joined the Young Communist League."),
("Card: 'JULIUS ROSENBERG · CITY COLLEGE · 1939'.",
 "There, in 1936, she met Julius Rosenberg, three years younger, a leader of the League at City College. He graduated in electrical engineering in 1939. They married the same year."),
("David and Ruth Greenglass (archive photograph).",
 "Ethel's little brother, David, was born on March second, 1922, the youngest of three. In November 1942 he married Ruth Printz, a girl from the same neighborhood. She was eighteen. Shortly before David was drafted into the Army in 1943, the two of them joined the Young Communist League as well."),
("Card (quote): 'A kind of hero worship there with Julius Rosenberg…'.",
 "David looked up to his brother-in-law. Years later, on the witness stand, he put it in his own words: he had a kind of hero worship there with Julius Rosenberg, and he did not want his hero to fail. Hold on to that phrase."),
# --- the ring
("Fort Monmouth, New Jersey, Signal Corps laboratory (archive).",
 "In 1940 Julius went to work for the Army Signal Corps engineering laboratories at Fort Monmouth, New Jersey, as an engineer and inspector. The work there was radar, communications and the controls of guided weapons. He stayed until 1945, when the Army discovered his Communist Party membership and dismissed him."),
("Card: 'LABOR DAY · 1942', then 'ANTENNA · LIBERAL'.",
 "According to his later Soviet handler, Alexander Feklisov, Julius was recruited by Soviet intelligence on Labor Day, 1942. That is the handler's own account, published more than half a century afterwards. But it fits the cables. In the Soviet traffic Julius had a codename, Antenna, and later a second one, Liberal. He recruited friends from college and work: Joel Barr, Alfred Sarant, William Perl and Morton Sobell, all engineers."),
("Card: 'RADAR · JET FIGHTERS · A PROXIMITY FUZE'.",
 "What the ring delivered, by the record, was mostly electronics and aircraft. Thousands of classified reports from Emerson Radio. A complete proximity fuze. Through Perl, a full set of drawings for the first American operational jet fighter. Note what is missing from that list. At first, it was not the atomic bomb."),
("Map: New York, Oak Ridge, Los Alamos.",
 "That changed in 1944. In February, Julius recruited an engineer working on plant designs for Oak Ridge, and was paid a hundred dollar bonus for it. And by the summer, his handler learned that Ethel's brother had been sent somewhere very secret."),
# --- the brother
("Los Alamos, the Tech Area (archive).",
 "David Greenglass, an Army machinist, reached Los Alamos in August 1944. To get his clearance, by his own later account, he hid his communist ties. He was put in a shop making molds for the high explosive lenses of the implosion bomb."),
("Card (quote): Feklisov to Moscow, September 21, 1944.",
 "In September 1944 the handler reported to Moscow on the young couple. They are young, intelligent, capable, and politically developed people, strongly believing in the cause of communism. They are undoubtedly devoted to us."),
("Card (telegram): Venona, New York to Moscow, September 21, 1944 — 'RUTH GREENGLASS'.",
 "One decrypted cable from that month names Ruth in plain text. Liberal, it says, recommended the wife of his wife's brother, Ruth Greenglass, with a safe flat in view. And, according to the decrypt as released, Liberal and his wife recommend her as an intelligent and clever girl. His wife. Hold on to that, too."),
("Card (quote): 'the community project that Julius and his friends have in mind'.",
 "In November 1944 Ruth traveled to Albuquerque to see her husband and asked him to pass information about the project to Julius. David had already written to her that he would be glad to be part of the community project that Julius and his friends have in mind."),
("Card: 'KALIBR · OSA'.",
 "In the cables David became Kalibr, Russian for caliber, and Ruth became Osa, the wasp. On leave in New York in January 1945 he handed over sketches of the lens molds. In June the courier Harry Gold came to Albuquerque for more. That part of the chain has its own file on this channel."),
("Lens-mold sketch drawn by David Greenglass, trial exhibit (close-up).",
 "Then, by the account David gave in court, came September 1945: a cross-section sketch of the bomb and about twelve pages of notes, handed over in the Rosenbergs' apartment. Where those pages were written out, and by whom, is the question this whole case turns on."),
# --- the cable about Ethel
("Card (telegram): Venona, New York to Moscow, November 27, 1944 — 'INFORMATION ON LIBERAL'S WIFE'.",
 "But first, a cable from November 27, 1944. The Soviet station in New York sent Moscow a short profile of Liberal's wife. Surname that of her husband, first name Ethel, twenty-nine years old. Married five years. Sufficiently well developed politically."),
("Card (quote): 'KNOWS ABOUT HER HUSBAND'S WORK … IN VIEW OF DELICATE HEALTH DOES NOT WORK.'",
 "Then two sentences. Knows about her husband's work and the role of two other agents. In view of delicate health, does not work. Is characterized positively and as a devoted person."),
("Card: 'ANALYSIS · READING THE CABLE'.",
 "Read it slowly, because everything that follows depends on it. Knows about her husband's work: that is knowledge. Does not work: on its plainest reading, she was not doing the work herself. She had no codename. Julius had two. David and Ruth had one each. This is a reading of one cable, and the people who decrypted it read it the same way, as we will see."),
("Card: 'VENONA · KEPT OUT OF COURT'.",
 "None of this reached the courtroom. The decryption program, later known as Venona, was one of the most closely held secrets in Washington. Whatever the codebreakers had read by 1951, the trial relied entirely on the testimony of the Rosenbergs' own collaborators."),
# --- the machine shop and the arrests
("Lower East Side, Rivington Street area (archive).",
 "After the war the families stayed close, for a while. David left the Army in February 1946 and went into business with his brother Bernie and Julius: a small machine shop. It did badly. There were quarrels over money, which the defense would later present as a motive for revenge."),
("Card: 'FEBRUARY 1950 · MAY 1950'.",
 "Then the chain from Britain reached New York. Klaus Fuchs confessed in early 1950. His courier, Harry Gold, was arrested on May twenty-third. Gold could describe the soldier in Albuquerque he had collected from."),
("Trial exhibit: the brown paper wrapper (Government Exhibit 10).",
 "According to the evidence at trial, Julius gave the Greenglasses four thousand dollars, wrapped in brown paper, to leave the country. They did not go to Mexico. They went to the Catskills, and the money went to a lawyer. The wrapper became a government exhibit."),
("Card: 'JUNE 15 · JULY 17 · AUGUST 11, 1950'.",
 "David was arrested on June fifteenth, 1950. He confessed quickly, and named Julius. Julius was arrested on July seventeenth. Morton Sobell had already fled with his family to Mexico City; in August he was taken to the border and handed to the FBI."),
# --- the grand jury
("Card (quote): David Greenglass, grand jury, August 7, 1950.",
 "Before the grand jury in August, David was clear about his sister. I never spoke to my sister about this at all. That transcript stayed sealed until 2015."),
("Card (quote): Ruth Greenglass, grand jury: 'I wrote [the information] down on a piece of paper'.",
 "Ruth testified too. Asked whether she had written the information down on a piece of paper, she said: Yes, I wrote it down on a piece of paper, and Julius Rosenberg took it with him. In her own hand. That transcript was released in 2008."),
("Ethel Rosenberg, arrest photograph, profile (close-up).",
 "On August eleventh, Ethel appeared before the same grand jury. To every question she invoked her Fifth Amendment right not to answer. FBI agents arrested her as she left the courthouse. Her lawyer asked for the weekend to arrange care for her two little boys. The request was refused."),
("Card (quote): Hoover: 'proceeding against the wife will serve as a lever'.",
 "Why arrest her at all? The director of the FBI, J. Edgar Hoover, wrote it down. Proceeding against the wife, he said, will serve as a lever, to make Julius talk."),
("Card (quote): Myles Lane: 'not too strong'.",
 "In early 1951, weeks before the trial, officials discussed the case at a secret meeting in Washington. A member of the prosecution team, Myles Lane, said the case against Ethel was not too strong, but that it was very important that she be convicted too, and given a stiff sentence. The chairman of the Atomic Energy Commission spoke of the shadow of a death penalty."),
("Card: 'ANALYSIS · THE LEVER'.",
 "Be careful with what these words prove. They are the record of what officials said, not of what witnesses were told. But they establish one thing beyond argument: before the trial, the people building the case believed the evidence against Ethel was weak, and they wanted her convicted anyway, as pressure on her husband."),
# --- ten days before the trial
("Card: 'LATE FEBRUARY 1951 · THE SECOND INTERVIEWS'.",
 "Then, about ten days before the trial, David and Ruth were interviewed again. David's story changed. He had said he handed his notes to Julius on a New York street corner. Now it happened in the Rosenbergs' living room, and Ethel, at Julius's request, typed them up."),
("Card (quote): Ruth Greenglass, February 1951: 'Ethel then sat down at the typewriter…'. Then: Card: 'RUTH GREENGLASS · NEVER INDICTED'.",
 "Ruth's new statement filled in the scene. Ethel then sat down at the typewriter, which she placed on a bridge table in the living room, and proceeded to type the information that David had given to Julius. Ruth was named as a co-conspirator, but she was never indicted. She stayed at home with their two children. David pleaded guilty and would testify for the government."),
("Card: 'ANALYSIS · TWO VERSIONS'.",
 "Set the versions side by side. In August, Ruth wrote the notes down herself and David never spoke to his sister about any of it. In February, Ethel typed them. Her defenders call that a fabrication. The prosecution called it the full truth coming out. What is not in dispute is that the typewriter was the most concrete act the jury would hear Ethel had performed."),
# --- the trial
("Foley Square courthouses, New York (archive).",
 "The trial opened on March sixth, 1951, in the federal courthouse on Foley Square. Judge Irving Kaufman presided. Irving Saypol led the prosecution, with a young Roy Cohn at his side. Emanuel Bloch defended the Rosenbergs. Morton Sobell sat with them as a co-defendant."),
("Lens-mold sketch, Government Exhibit 6 (archive), slow pan.",
 "David was the star witness. He drew his sketches again from memory for the court. When he came to the bomb itself, the courtroom was briefly cleared of spectators and reporters. Scientists who later studied his testimony called it crude, and in places worthless as physics. As evidence of intent, it was devastating."),
("Trial exhibit: a console table (Government Exhibit 28).",
 "The jury saw other exhibits too. A console table, which the Greenglasses said was a gift from Julius's Soviet friends, fitted out for photographing documents. The Rosenbergs said they had bought it at Macy's. Photographs of the courier Harry Gold, and of a Soviet official named Anatoli Yakovlev."),
("Trial exhibit: the photographer's studio (Government Exhibit 32).",
 "And late in the trial, a surprise witness: a neighborhood photographer who testified that the Rosenbergs had come to his studio in 1950 for a large order of passport photographs. To the prosecution, it was a family preparing to flee."),
("Card: 'THE FIFTH AMENDMENT · USED AGAINST HER'.",
 "On the stand, Ethel denied everything. The prosecutor then read out the questions she had refused to answer before the grand jury, and invited the jury to draw its own conclusions from her silence."),
("Card (quote): Saypol's summation, as quoted.",
 "In his closing, Saypol gave the jury an image. As widely quoted, he said that Ethel had sat at that typewriter and struck the keys, blow by blow, against her own country in the interests of the Soviets."),
("Julius and Ethel Rosenberg leaving the courthouse after the verdict, March 1951 (archive).",
 "On March twenty-ninth, 1951, the jury found Julius, Ethel and Morton Sobell guilty of conspiracy to commit espionage. On April fifth, Judge Kaufman sentenced the Rosenbergs to death. He told them their conduct had, in his opinion, already caused the Communist aggression in Korea, with casualties exceeding fifty thousand. Sobell received thirty years. David, later, fifteen."),
# --- the bluff
("Card (quote): 'we will not be coerced … to bear false witness'.",
 "The government's offer stood until the end: their lives, in exchange for names and a confession. The Rosenbergs answered in a public statement. We will not be coerced, even under pain of death, to bear false witness."),
("Card: 'SHE CALLED OUR BLUFF'.",
 "Decades later, William Rogers, who had been part of the prosecution and later became Attorney General, reportedly explained the strategy: the death sentence for Ethel was meant to extract a confession from Julius. She called our bluff, he is reported to have said. Nobody blinked."),
("Card (quote): David Greenglass to the President, March 1953.",
 "Even her brother tried, late. In March 1953 David wrote a letter for his lawyer to deliver to President Eisenhower, asking that the sentences be commuted. If these two die, he wrote, I shall live the rest of my life with a very dark shadow on my conscience."),
("Eisenhower, White House portrait (archive) / clemency statement.",
 "The President refused clemency in February 1953, and again in June. In a private letter to his son, he explained why he would not spare Ethel. In this instance, he wrote, it is the woman who is the strong and recalcitrant character, the man is the weak one."),
("Card: 'ANALYSIS · TWO PICTURES OF ONE WOMAN'.",
 "Set that beside the cable of November 1944. The President saw a woman who led. The Soviet station in New York saw a wife who knew, and, in view of delicate health, did not work. Whether Eisenhower was ever told what that cable said is not known. The record shows only that the two pictures cannot both be right."),
("Sing Sing prison, Ossining, New York (archive).",
 "On June nineteenth, 1953, after a last-minute stay by Justice William O. Douglas was lifted by the full Supreme Court, the execution was moved forward to eight in the evening, before the Jewish Sabbath began. Julius died first. Ethel's execution took longer than the standard procedure. Their sons were ten and six."),
# --- what Venona proved
("Codebreaker at Arlington Hall (archive, Venona).",
 "In 1995 the United States released the Venona decrypts. On Julius, they settled the main question. In the words of the historians John Earl Haynes and Harvey Klehr, the messages clearly display his role as the leader of a productive ring of Soviet spies."),
("Card (quote): Haynes and Klehr on Ethel: 'essentially an accessory'.",
 "On Ethel, the same historians, who have long argued that Julius was guilty, wrote that the cables confirm she was a participant in her husband's espionage and in the recruitment of her brother. But they suggest that she was essentially an accessory, having knowledge of it and assisting him, but not acting as a principal."),
("Card: 'ANALYSIS · KNOWLEDGE · RECRUITMENT · TYPING'.",
 "That is the contested middle, and it is worth being exact. Notes from the KGB archives, published in 2009, describe Ethel as a supporter of Julius's work who took part in recruiting her brother. Morton Sobell, who finally admitted his own spying in 2008, said she was aware of it but took no part, though he later partly retreated from his own words. None of them settles what happened at the typewriter."),
("Card (quote): Meredith Gardner memo, 'due to ill health she did not engage in the work herself'.",
 "And in 2024 Ethel's sons were given a handwritten memo by Meredith Gardner, the codebreaker who had read the cables. It says that Ethel knew about her husband's work, but that due to ill health she did not engage in the work herself."),
# --- the brother's last word
("David Greenglass, arrest photograph, 1950.",
 "And the brother? In interviews with the New York Times reporter Sam Roberts, published in 2001, David Greenglass said: I frankly think my wife did the typing, but I don't remember. He said he had lied about his sister to protect himself and his wife, and that the prosecution had encouraged him."),
("Card (quote): 'My wife is more important to me than my sister.' Then: Card: 'RUTH · 2008 · DAVID · 2014'.",
 "He did not apologize. My wife is more important to me than my sister, he said, and he would not sacrifice his wife and his children for her. Asked whether he would do anything differently, he said one word. Never. Ruth Greenglass died in 2008. David died on July first, 2014, in a nursing home where he lived under an assumed name. His grand jury testimony, the one that said he never spoke to his sister, was released the following year."),
# --- the verdict
("Card: 'THE VERDICT OF THE FILE · JULIUS'.",
 "So what does the file say? On Julius, it says guilty: the cables, his handler's memoir and Sobell's admission all agree. How much his atomic material mattered is still argued. General Leslie Groves privately called it of minor value; Khrushchev's memoir called the couple's help very significant."),
("Card: 'THE VERDICT OF THE FILE · ETHEL'.",
 "On Ethel, the record supports knowledge, and probably a part in drawing her brother and his wife in. It does not support the act the jury heard about. Whether knowing and recommending was enough to make her a conspirator is a legal question. Whether it was enough for the electric chair is the question her sons still ask, as they campaign to clear her name."),
("Card (quote): 'I never spoke to my sister about this at all.' — fading.",
 "This file began with two sentences from one man. The first was sealed for sixty-five years. The second was spoken in open court, added about ten days before the trial, and repeated by a prosecutor until it became the case. Fifty years later, the man who said it took it back."),
("Card: 'IN MEMORY'.",
 "Ethel Rosenberg was thirty-seven. She left two sons, Michael and Robert, who grew up under another family's name, Meeropol, and spent their lives reading the same file."),
("Card: sign-off.",
 "This file is closed. New files are declassified every day on The Defector Files."),
]

CHAPTERS = {}
_CH = [("August seventh, 1950", "Two sworn statements"), ("Ethel Greenglass was born", "The Lower East Side"),
       ("In 1940 Julius went", "Antenna"), ("David Greenglass, an Army machinist", "The brother"),
       ("But first, a cable", "Knows about her husband's work"), ("After the war the families", "The arrests"),
       ("Before the grand jury in August", "The grand jury"), ("Then, about ten days", "Ten days before the trial"),
       ("The trial opened", "Foley Square"), ("The government's offer", "The bluff"),
       ("In 1995 the United States", "What the cables proved"), ("And the brother?", "The brother's last word"),
       ("So what does the file say", "The verdict of the file")]
for i, (sc, t) in enumerate(B):
    for k, name in _CH:
        if t.startswith(k):
            CHAPTERS[f"{i+1:02d}"] = name

beats = [{"id": f"{i+1:02d}", "screen": s, "text": t} for i, (s, t) in enumerate(B)]
json.dump(beats, open(f"{D}/beats.json", "w"), indent=1, ensure_ascii=False)
with open(f"{D}/script.md", "w") as f:
    f.write(HEAD + "\n")
    for b in beats:
        if b["id"] in CHAPTERS:
            f.write(f"### {CHAPTERS[b['id']]}\n\n")
        f.write(f"**[{b['id']}]** [ON SCREEN: {b['screen']}]\n\n{b['text']}\n\n")
words = sum(len(b["text"].split()) for b in beats)
print(len(beats), "beats,", words, "words", "chapters", len(CHAPTERS))
json.dump(CHAPTERS, open(f"{D}/chapters.json", "w"), indent=1)
