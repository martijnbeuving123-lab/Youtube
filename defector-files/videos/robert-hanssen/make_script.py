"""Source of truth for the Hanssen script: writes beats.json, script.md and chapters.json (run from repo root)."""
import json, os

D = os.path.dirname(os.path.abspath(__file__))

HEAD = """# Script — Robert Hanssen, the man who hunted himself (The Defector Files)

**Angle (originality rule 1):** the usual telling is "the FBI caught its mole". The file says the
opposite: for years the Bureau's mole hunt looked everywhere but inside the FBI, while the mole
sat in the unit asked to find him; four separate warnings were filed and never put side by side;
an innocent CIA officer was hunted instead; and Hanssen was found not by detection but because
the FBI bought the KGB's own file on him. The Justice Department Inspector General's 2003 review
is the backbone of that argument.

**Analysis passages (rule 2):** beats 17-18 (why money is the only motive the record supports,
and what others have argued), 31-32 (why the 1985 losses were blamed on Ames and what that
hid), 37-39 (four warnings laid side by side, marked as our inference; no polygraph in 25
years), 45 and 49 (the bought file: what is confirmed and only reported; detection or purchase?),
59-61 (the verdict of the Inspector General and the Webster Commission; what remains classified).

**Opening (rule 3):** a contradiction opening on an assignment ("find the spy"; the man
given the job is the spy). Not object-first like Abel, not a scene behind glass like Duquesne,
not a date lead like the Rosenberg pilot.

## Hooks (yt-script hookscore.py; the scorer rewards "you", which this channel avoids)
1. In 1987 the FBI asked one of its own agents to find the spy inside the Bureau. He was the spy. — 41
2. Every Sunday he went to Mass. On February 18, 2001 he drove from the airport to a footbridge in a Virginia park... — 40
3. He sold Moscow the names of men working for America. At least three were executed... — 34
4. The FBI paid a former KGB officer a reported seven million dollars for one file... — 32
5. For two years the FBI was sure it knew who the mole was. It had the wrong man... — 31
Kept: 1 as the opening (beats 01-03), with 3's cost (beat 04) and 5's wrong man (beat 05) inside
the first 45 seconds.

## Script
"""

B = [
# --- cold open
("Card (title): 'ASSIGNMENT · 1987' over the FBI headquarters building, slow push.",
 "The assignment, in 1987, was simple to write down and very hard to do. Somewhere inside the Federal Bureau of Investigation, someone had been selling secrets to the KGB. Find him."),
("FBI portrait of Robert Hanssen, slow push in.",
 "The agent given a large part of that job was a quiet, careful analyst in his forties named Robert Philip Hanssen. He was good with computers. He knew the Soviet files better than almost anyone in the building."),
("Close crop: Hanssen's eyes from the FBI portrait.",
 "And he was the man he had been asked to find. He wrote the study. He made sure it did not point at him. Then, according to the FBI's own account, he gave a copy to the KGB."),
("Card: three names, two crossed through — 'MARTYNOV · MOTORIN · YUZHIN'.",
 "By then he had already handed Moscow the names of men secretly working for America. Two of them were shot. Before he was finished, the Justice Department would call his betrayal possibly the worst intelligence disaster in the country's history."),
("Card (quote): 'The real one sat in the unit that hunted him.'",
 "And for years, while the Bureau searched for its mole, it watched the wrong man. An innocent officer of the CIA was followed, tested and nearly charged. The real one went to Mass every morning and drove home to Virginia every night."),
("Map: Washington, D.C. and Vienna, Virginia; marker on Foxstone Park.",
 "It ended under a wooden footbridge in a suburban park, on a Sunday evening in February 2001. How it took twenty-two years to get there is the real story in this file."),
("Card: brand title.",
 "This is The Defector Files."),

# --- Act 1: Chicago
("Chicago street scene, 1950s (archive), slow pan.",
 "Robert Hanssen was born in Chicago on April eighteenth, 1944. His father was a Chicago police officer. Later accounts, including those of people close to the family, describe a hard, belittling father. That is what they say; the file itself is silent on his childhood."),
("Card (timeline): 1962 high school · 1966 Knox College, chemistry · 1971 MBA · 1972 Chicago police.",
 "He studied chemistry at Knox College, tried dentistry, switched to business, and earned an M-B-A in accounting and information systems in 1971. He applied to the National Security Agency to work on codes. He was turned down."),
("Chicago police headquarters / city view (archive).",
 "Instead he joined the Chicago Police Department, in internal affairs, investigating other officers. His specialty was money: following it, through accounts and ledgers, to the person who was hiding it. Hold on to that."),
("Card (quote): 'Special Agent · January 12, 1976'.",
 "In January 1976 he became a special agent of the FBI. By then he had married Bernadette Wauck, known as Bonnie, and converted to her Catholic faith. They would have six children."),
("New York skyline, late 1970s (archive).",
 "In 1978 the Bureau sent him to New York. A year later he moved into counterintelligence, building a database on Soviet intelligence officers in the city. He was, in other words, given a map of the enemy."),

# --- the first betrayal
("Map: New York; marker 'Soviet trade mission' (approximate, labelled as such).",
 "In 1979, three years after joining the FBI, he walked into the orbit of the G-R-U, Soviet military intelligence, and offered to sell. He would later tell the FBI that he did it for the money. He never claimed a political cause."),
("Card (document style): 'POLYAKOV, Dmitri — GRU general — CIA/FBI source since 1961'.",
 "The most valuable thing he sold in that first round was a name. Dmitri Polyakov was a general in the G-R-U who had been secretly working for American intelligence for nearly two decades. Hanssen identified him."),
("Card: 'POLYAKOV · arrested 1986 · executed 1988'.",
 "Moscow did not act at once. Polyakov was arrested in 1986, after a second American spy, the CIA's Aldrich Ames, also gave him up, and he was executed in 1988. For years the loss was put down to Ames alone. Hanssen's part in it only came out after 2001."),
("Card (quote): 'He stopped. For a while.' over a Virginia church exterior (archive).",
 "Around 1980, according to later accounts from the family, Bonnie Hanssen came across him with papers she did not understand. He told her he had been feeding the Soviets worthless information, and went to a priest. He stopped. For a while. That episode rests on their word; it was never tested in court."),
("Card (analysis): 'WHY?'",
 "So why did he do it? The only motive in the record is the one he gave: money. He was a junior agent on a government salary with a large family in an expensive city, and that is a real pressure."),
("Card (analysis): 'MONEY · EGO · THE GAME' — interpretation.",
 "But here the file and the commentators part company. Several writers who studied him, including the journalist David Wise, argue that money was never enough to explain twenty-two years: that he wanted to be the cleverest man in the room, and that fooling both services was the reward. That is an interpretation, not a finding. What the record can show is simpler. He kept the money. And he kept going."),

# --- Act 2: the work, 1985
("FBI headquarters exterior, Washington (archive), slow pan.",
 "In 1981 the FBI brought him to headquarters in Washington, and the family settled in Vienna, Virginia, a quiet suburb across the Potomac. His jobs gave him a view across the Bureau's most secret work: its wiretaps, its electronic surveillance, its files on Soviet agents."),
("Card (document): 'October 1, 1985 · anonymous letter · \"B\"'.",
 "On October first, 1985, a letter arrived at the home of a KGB officer in the Washington suburbs. Inside was a second, sealed envelope for the KGB's top man in the city. The writer did not give his name. He asked for one hundred thousand dollars."),
("Card: three names — 'BORIS YUZHIN · VALERY MARTYNOV · SERGEI MOTORIN'.",
 "As proof of what he could deliver, he named three KGB officers who were secretly working for the FBI: Boris Yuzhin, Valery Martynov and Sergei Motorin. It was, according to the FBI affidavit, the opening move of a relationship that would last until 2001."),
("Card: 'MARTYNOV · executed 1987 · MOTORIN · executed 1987 · YUZHIN · prison'.",
 "Martynov and Motorin were recalled to Moscow, tried and executed. Yuzhin was sent to prison and released years later in an amnesty. What Hanssen did not know was that Ames, at the CIA, had already given Moscow the same three names a few months earlier."),
("Diagram (ours): 'RAMON' — dead drop routine: signal, drop, pick-up, signal.",
 "The KGB never learned who he was. He signed himself B, and later Ramon, or Ramon Garcia. He refused to meet anyone. He refused the drop sites the KGB proposed and chose his own: places in the parks of northern Virginia that he could check on the way home."),
("Diagram (ours): date code — 'month + 6 · day + 6 · hour + 6'.",
 "He even set the calendar. Every date in their messages was shifted by six: six added to the month, six to the day, six to the hour. A drop meant for January sixth at one in the afternoon would be written as July twelfth at seven in the evening."),
("ELLIS drop site photograph (FBI), slow push on the footbridge.",
 "One of his favorite sites was a wooden footbridge over a creek in Foxstone Park, a short drive from his house. The code name for it was ELLIS. A package went under the bridge, taped to a beam. Cash came back by another route."),
("Card (document): 'Payment · cash and diamonds'.",
 "And the money came. According to the FBI's affidavit, over the years he received more than six hundred thousand dollars in cash and diamonds, and was told that eight hundred thousand more was waiting for him in a bank account in Moscow. That is where the often-quoted figure of one point four million comes from: paid and promised together."),

# --- Act 2b: searching for himself
("FBI headquarters, corridor-scale crop (archive).",
 "In 1987 the Bureau called him back to Washington. And there it handed him the assignment this file began with: to study every known and suspected penetration of the FBI, to work out how Martynov and Motorin had been lost."),
("Card (quote): 'In effect, he was asked to look for himself.'",
 "In effect, he was asked to look for himself. He did the work. It did not lead to him. And in 1988, according to the FBI, he passed the whole study to the KGB, including the list of Soviets who had offered to help the FBI find moles."),
("Card (document): '1989 · BLOCH · warned'.",
 "In 1989 the FBI began investigating a State Department official, Felix Bloch, on suspicion of spying. Bloch suddenly found the KGB had cut contact. Hanssen had warned them. Bloch lost his job; he was never charged with any crime. Hold on to that case. It is the thread that would, years later, start to unravel."),
("Soviet embassy, Washington (archive or map), slow push.",
 "The same year he gave away something the FBI had spent years and a great deal of money on: a tunnel dug beneath the new Soviet embassy in Washington, meant for eavesdropping. A month later, according to the record, fifty-five thousand dollars was waiting for him."),

# --- analysis: why nobody looked
("Card (analysis): 'THE AMES EXPLANATION'.",
 "Why did nobody look inside the FBI? Part of the answer is that the Bureau already had an explanation. When Aldrich Ames was arrested in 1994, his confession explained most of the disasters of 1985: the lost agents, the executions. It was a relief, and it was mostly true."),
("Card (analysis): 'BLOCH? THE TUNNEL? — NOT AMES'.",
 "But two losses did not fit. Ames was stationed in Rome when Bloch was warned. And Ames, a CIA man, had no way to know about an FBI tunnel. Those two cases pointed somewhere else. The Justice Department's Inspector General would later conclude that the FBI had been slow to accept that the somewhere else might be the FBI itself."),

# --- Act 3: the warnings
("Card: '1990 · brother-in-law reports cash'.",
 "Meanwhile the warnings were piling up. In 1990, Bonnie Hanssen's brother, Mark Wauck, himself an FBI agent, told a supervisor about a pile of unexplained cash his family had seen in the Hanssen house, and about talk of retiring to Poland. Nothing followed."),
("Russian embassy, Washington; card: '1993 · parking garage · \"Ramon Garcia\"'.",
 "In 1993, after the Soviet Union had collapsed and he had gone silent for a time, he walked up to a Russian military intelligence officer in a parking garage, gave the name Ramon Garcia, and offered his services. The officer, who did not know the name, drove away. Russia protested to the State Department about a provocation. The FBI's inquiry went nowhere."),
("Card: '1993 · a colleague's computer'.",
 "That same year he broke into a colleague's computer, printed a classified document from it, and carried it to the colleague to show, he said, how insecure the system was. His superiors accepted the explanation."),
("Card: '1997 · named by Earl Pitts'.",
 "In 1997 a different FBI agent, Earl Pitts, convicted of spying for Moscow, told investigators that he suspected Hanssen, because of that computer episode. Again, no action was taken."),
("Card (analysis): four warnings laid out side by side, 1990 · 1993 · 1993 · 1997.",
 "Lay those four warnings side by side and they look damning. But they were never laid side by side. Each was handled alone, in a different office, on a different day, and each had an innocent explanation if it was viewed alone. This is our reading of the record, not a finding from it."),
("Card (quote): 'never took a polygraph'.",
 "The Inspector General's review makes the deeper point. In about twenty-five years at the FBI, Hanssen never took a polygraph test. He went through a single background reinvestigation. A man who had once followed money for a living for internal affairs knew exactly how little the Bureau was following his."),
("Card (analysis): 'A SYSTEM, NOT A GENIUS'.",
 "This is why the case matters. Hanssen was careful, but he was also reckless. In one letter he urged the KGB to copy the management style of Chicago's Mayor Daley, a clue that could have pointed straight at a Chicago man. He walked up to a Russian officer in person. What protected him was less his tradecraft than a system that did not look at its own people."),

# --- the wrong man
("Card: 'GRAYSUIT · joint FBI–CIA mole hunt · 1994'.",
 "In 1994 the FBI and the CIA set up a joint team to find the second mole. The FBI's code name for the unknown spy was GRAYSUIT. They drew up a list of everyone with access to the compromised cases."),
("CIA headquarters, Langley (archive), slow push.",
 "The hunt focused on the CIA. By 1998 it had settled on one man: a CIA counterintelligence officer who had worked on the Bloch case. He was innocent. His name is left out of this file deliberately; he was never charged with anything."),
("Card (quote): 'searched · followed · questioned'.",
 "His house was searched. His phone was tapped. His family was followed. One night, a stranger with a foreign accent came to his door, warned him that the FBI knew he was a spy, and told him to flee the next day. It was a test staged by the investigators. He reported the stranger to the FBI. He was placed on leave anyway, and stayed under suspicion until Hanssen's arrest cleared him."),
("FBI headquarters at dusk (archive).",
 "All this time, the man who could have told them they were wrong was a few floors away. In the autumn of 1999, after eight years of silence, Robert Hanssen contacted Russian intelligence again."),

# --- the bought file
("Card (document): 'FILE: \"B\"'.",
 "What broke the case was not a clue found in America. It was a file bought from Russia. In 2000, through a long operation to recruit former Soviet intelligence officers, the FBI obtained the KGB's own file on its unnamed American source, B."),
("Card (analysis): 'REPORTED: $7 MILLION · NOT OFFICIALLY CONFIRMED'.",
 "The price was reportedly seven million dollars, and the seller has been named in books and news reports. Neither the sum nor the seller has been officially confirmed by the US government. What is in the record is what the file contained."),
("Card (document): 'TAPE · July 21, 1986'.",
 "There was no name in it. But there was a recording: a telephone call made on July twenty-first, 1986, between the source and a KGB officer. An FBI agent, Michael Waguespack, listened and knew the voice, but could not place it."),
("Card (quote): 'a line from General Patton'.",
 "In the letters, an analyst spotted a quotation from General George Patton's wartime speech to his troops, in a coarse turn of phrase that a colleague remembered Hanssen using. Waguespack played the tape again. This time he knew the voice."),
("LEWIS drop: cash recovered (FBI photograph), slow push.",
 "Then the forensic proof. Among the KGB's materials was a plastic bag from one of the old drops. The FBI lab found two fingerprints on it. They were Robert Hanssen's."),
("Card (analysis): 'DETECTION — OR PURCHASE?'",
 "It is worth being precise about this. The FBI did not find Hanssen by working out the pattern of losses. It found him because someone in Moscow sold it the answer. Investigators' persistence in recruiting that source was real work. But the file is clear that, without it, the hunt was still pointed at the wrong man."),

# --- the last weeks
("FBI portrait, cropped wide (archive).",
 "Now the Bureau had to catch him in the act. In January 2001 it promoted him, to a new job at headquarters supervising computer security, with an office where he could be watched and nothing to steal. He was given an assistant: a young surveillance specialist named Eric O'Neill."),
("Card: 'Palm III'.",
 "O'Neill's task was to watch him. At one point he managed to take Hanssen's personal organizer, a Palm Three, long enough for agents to copy what was on it. What they found, according to O'Neill's account, tied Hanssen to a coming drop."),
("Card (quote): 'Something has aroused the sleeping tiger.'",
 "Hanssen sensed something. He thought he heard noises on his car radio. In his last letter to the Russians, found when he was arrested, he complained that he had been given a do-nothing job, and wrote: Something has aroused the sleeping tiger."),
("Foxstone Park (photograph), slow pan.",
 "On Sunday, February eighteenth, 2001, he drove a friend to Dulles Airport. Then he drove to Foxstone Park. He put a piece of white tape on a park sign, the signal that a package was waiting."),
("ELLIS footbridge (FBI photograph), slow push.",
 "He walked into the woods to the footbridge and taped a package under it, as he had so many times before. According to the FBI's affidavit, about nine minutes later he walked back out of the wooded area. Agents were waiting, and he was placed under arrest."),
("Mugshot (FBI), slow push.",
 "According to FBI officials, his first words were: What took you so long? Whether that was bravado or relief, the record does not say. At the other drop site, LEWIS, agents found fifty thousand dollars the Russians had left for him."),

# --- trial
("Card: 'May 16, 2001 · indicted · 21 counts'.",
 "On May sixteenth, 2001, he was indicted on twenty-one counts. Prosecutors could seek the death penalty. His lawyer, Plato Cacheris, negotiated a deal: a full guilty plea, and years of debriefing about everything he had given away, in exchange for his life."),
("Card (quote): 'I apologize for my behavior. I am shamed by it.'",
 "On July sixth, 2001, he pleaded guilty to fifteen counts of espionage, attempted espionage and conspiracy. On May tenth, 2002, Judge Claude Hilton sentenced him to life without parole. He told the court: I apologize for my behavior. I am shamed by it."),
("Prison photograph (archive).",
 "He was sent to the federal supermax prison at Florence, Colorado, where he spent twenty-three hours a day alone in his cell. He died there on June fifth, 2023, at the age of seventy-nine."),

# --- verdict / legacy
("Card (document): 'Inspector General · August 2003'.",
 "In August 2003 the Justice Department's Inspector General published a summary of a review that runs to hundreds of classified pages. Its central conclusion is the angle of this file: Hanssen's long career as a spy owed less to brilliant tradecraft than to long-standing weaknesses in the FBI's own security and oversight."),
("Card (quote): 'pervasive inattention to security' — Webster Commission, 2002.",
 "A year earlier, a commission led by William Webster, the former head of both the FBI and the CIA, had reached the same place by another road. It found a pervasive inattention to security inside the Bureau, and recommended polygraph tests and an independent security office. The FBI expanded polygraph testing and created a security division."),
("Card (analysis): 'STILL CLASSIFIED'.",
 "Declassified does not mean complete. The full damage assessment remains secret, and so does much of what Hanssen told his debriefers. How many people were exposed through his material, and what became of them, is not fully known from the public record."),
("Card: names in memory — 'Polyakov · Martynov · Motorin'.",
 "What is known is the cost to the men he named. Dmitri Polyakov, Valery Martynov and Sergei Motorin were executed by their own government after working for the West; Boris Yuzhin spent years in prison. And an innocent CIA officer and his family lived under suspicion for more than two years."),
("FBI portrait, slow pull back.",
 "Robert Hanssen spent much of his career studying how spies are caught. In the end, he was not caught by the system he knew so well. He was caught because that system finally paid for the one thing it could not find on its own: the other side's file."),
("Card: sign-off.",
 "This file is closed. New files are declassified every day on The Defector Files."),
]

CHAPTERS = {}
_CH = [("The assignment, in 1987", "The assignment"), ("Robert Hanssen was born in Chicago", "Chicago"),
       ("In 1979, three years after", "The first betrayal"), ("In 1981 the FBI brought him", "Ramon"),
       ("In 1987 the Bureau called him back", "Looking for himself"), ("Meanwhile the warnings", "Four warnings"),
       ("In 1994 the FBI and the CIA", "The wrong man"), ("What broke the case", "The bought file"),
       ("Now the Bureau had to catch", "Foxstone Park"), ("On May sixteenth, 2001", "Plea and sentence"),
       ("In August 2003", "The verdict of the file")]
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
print(len(beats), "beats,", words, "words")
json.dump(CHAPTERS, open(f"{D}/chapters.json", "w"), indent=1)
