"""Source of truth for the Ames script: writes beats.json, script.md and chapters.json (run from repo root)."""
import json, os

D = os.path.dirname(os.path.abspath(__file__))

HEAD = """# Script — Aldrich Ames, the mole the CIA could have seen in its own paperwork (The Defector Files)

**Angle (originality rule 1):** the usual telling is "the CIA's worst traitor, caught after a
nine-year hunt". The record shows the hunt was not lost in the shadows but in plain sight: the
evidence was money, recorded on forms, bank statements and a colleague's report in 1989, and
the case was finally made by a handful of veteran analysts laying two columns side by side —
his lunches with a Soviet diplomat and his cash deposits. The question this file asks is why an
agency built to read secrets did not read its own paperwork.

**Analysis passages (rule 2):** beats 22-23 (why the CIA looked outward, not inward), 31-33
(the polygraphs: what they can and cannot do), 37-38 (why the money was ignored for four years),
48-50 (how many died, the Gordievsky question and Bagley's dissent, marked contested), 53-54
(the verdict of the file).

**Opening (rule 3):** a cost-first ledger opening (two columns of dates, then the cost in lives
and dollars in the first 20 seconds). Not the assignment contradiction of Hanssen, the object of
Abel, the scene behind glass of Duquesne, the evidence problem of Fuchs or the date lead of the
Rosenberg pilot.

**Experiment (L3, 2 Dec):** first-30-seconds structure = cost first (deaths and dollars in the
first two sentences). Judged by average % viewed and views at 48 h / 7 d against the channel's
other long videos when YouTube returns them.

## Hooks (yt-script hookscore.py; the scorer rewards "you", which this channel avoids)
See hooks.txt for scores. Kept: the ledger hook.

## Script
"""

B = [
# --- cold open
("Card: two ledger columns, 'LUNCH' and 'DEPOSIT', dates appearing one by one.",
 "Two columns of dates. In the first, the days a CIA officer had lunch with a diplomat from the Soviet embassy in Washington. In the second, the days he paid large sums of cash into his bank."),
("Card: 'AT LEAST TEN EXECUTED · $4.6 MILLION'.",
 "The dates line up. Behind them are at least ten men executed in the Soviet Union, more than a hundred American operations exposed, and about four point six million dollars paid by Moscow to one man."),
("Aldrich Ames FBI mugshot, 1994, slow push.",
 "His name was Aldrich Ames. For nine years he was the most damaging spy ever to work inside the Central Intelligence Agency, and for most of those nine years the evidence against him was sitting in ordinary paperwork."),
("Arlington house card: '$540,000 · PAID IN CASH'.",
 "A house bought for cash. A new Jaguar. Phone bills of more than five thousand dollars a month. On a salary of about sixty thousand a year."),
("CIA headquarters, Langley, aerial (archive), slow pan.",
 "The question in this file is not how he did it. It is why an agency built to read other people's secrets took so long to read its own records. Hold on to that."),
("Card: title — THE DEFECTOR FILES.",
 "This is The Defector Files."),
# --- Act 1: the recruit
("Ames's portrait, 1958 McLean High School yearbook.",
 "Aldrich Hazen Ames was born on May twenty-sixth, 1941, in River Falls, Wisconsin. Everyone called him Rick. His father, Carleton, joined the CIA's operations directorate in 1952 and took the family to Burma the following year."),
("Card: 'A CIA FAMILY'.",
 "The father's career did not go well. According to the record, he received a particularly negative appraisal, in part because of serious drinking, and spent the rest of his service at headquarters. Hold on to that detail, too. It will come back."),
("CIA Original Headquarters Building (archive).",
 "The son came to the agency young. From 1957, as a high school student, he spent three summers as a low-grade records clerk, in a program that gave temporary jobs to the children of CIA employees. His work was marking classified documents for filing."),
("Card: 'FIRST POLYGRAPH · A STOLEN BICYCLE'.",
 "In 1962 he joined full time, still as a clerk. During his first polygraph examination he admitted a crime: drunk, with a friend, he had taken a delivery boy's bicycle for a joyride. It was not judged serious enough to cost him his clearance."),
("Card: 'CAREER TRAINEE · 1967'.",
 "He finished a history degree at George Washington University and was accepted into the Career Trainee Program, despite several alcohol-related brushes with the police. In 1969 he married a fellow officer, Nancy Segebarth."),
("Map: Washington, Ankara, New York, Mexico City.",
 "His first field posting was Ankara, in Turkey, targeting Soviet intelligence officers. He had some success, but his evaluation came back only satisfactory, with a line that would follow him: unsuited for field work."),
("Card: 'NEW YORK · 1976'.",
 "New York went better. From 1976 he handled important Soviet sources at the United Nations, among them a nuclear weapons expert named Sergey Fedorenko, and he helped Arkady Shevchenko, a United Nations under-secretary-general, defect to the West in 1978. His ratings were excellent."),
("Card: 'BRIEFCASE · NEW YORK SUBWAY'.",
 "There were warning signs even then. Once he left a briefcase of classified operational material on the New York subway. The FBI recovered it. Ames later said he received a verbal reprimand, and nothing in writing."),
("Map: Mexico City.",
 "In 1981 he was posted to Mexico City, alone. His evaluations there were mediocre at best. In October 1982 he began an affair with María del Rosario Casas Dupuy, the cultural attaché at the Colombian embassy, who was also a CIA informant. He did not report the relationship, as the rules required."),
("Card: 'SEPTEMBER 1983 · SOVIET COUNTERINTELLIGENCE'.",
 "And then, in September 1983, the CIA brought him home and put him in one of the most sensitive offices it had: the branch responsible for counterintelligence against the Soviet Union. From there he could see the agency's plans and operations against the KGB and the GRU."),
# --- Act 2: the work
("Card: '$46,000 · THE DIVORCE'.",
 "His marriage was ending. The settlement committed him to about forty-six thousand dollars in debts and support. Rosario, by the record's account, spent freely, and her calls home to Colombia alone came to thousands of dollars a month."),
("Card: 'HIS OWN ACCOUNT'.",
 "Ames later said that this financial pressure was what first made him think of selling secrets. That is his own explanation, and it is the only one in the file. Whether it is the whole truth, nobody can test."),
("Russian embassy, 16th Street, Washington (archive).",
 "Part of his job was to meet Soviet embassy officials as possible recruits, with the knowledge of the CIA and the FBI. In April 1985 he turned that cover around. He offered the KGB the names of two CIA sources he believed were of little value, and asked for fifty thousand dollars."),
("Card: '$50,000 · PAID'.",
 "Moscow paid quickly. Ames would later describe it as a con game to clear his debts, and say that once he had crossed that line he could never step back."),
("Card: 'JUNE 1985 · MORE THAN TEN NAMES'.",
 "Within weeks he gave the KGB something far larger: the identities of more than ten of the most important CIA and FBI sources reporting from inside the Soviet services. His reasoning, in his own words afterwards, was simple. The money would be more than he could ever use, and with those sources gone, no one would be left in Moscow to betray him."),
("Russian embassy antennas, Washington, 1975 (archive).",
 "The man he met was Sergey Chuvakhin, an official at the Soviet embassy. To the CIA and the FBI, Ames described the lunches as an attempt to recruit him. According to the record, each lunch was worth twenty to fifty thousand dollars."),
# analysis: the roll-up
("Kremlin, Moscow (archive, 1959).",
 "Then Moscow did something that, by the rules of the trade, made no sense. It arrested almost everyone at once. One CIA officer said the Soviets were wrapping up our cases with reckless abandon."),
("Card: 'ANALYSIS · WHY SO FAST?'.",
 "Here is the first puzzle. Rolling up every source at the same moment is the surest way to tell your enemy that you have a mole. Ames's own handlers, he later said, apologized to him for it, and told him the decision had been taken at the highest political level. That is his account, but it fits what happened next: the CIA knew, within months, that something had gone badly wrong."),
("Card: 'THE MEN HE NAMED'.",
 "Among the names were Valery Martynov and Sergei Motorin, two KGB officers at the Washington embassy who had been working for the FBI. Martynov was ordered home to Moscow on a pretext; Motorin was already back there. Both were arrested, tried and shot. Martynov was executed on May twenty-eighth, 1987."),
("Card: 'MAJOR GENERAL DMITRI POLYAKOV · GRU'.",
 "And there was Dmitri Polyakov, a major general of Soviet military intelligence who had helped the Americans for about two decades, asking almost nothing in return. Sandy Grimes, one of the CIA officers who knew his file best, called him the best source American intelligence had ever had. He was arrested in 1986 and executed on March fifteenth, 1988."),
("Card: 'THEY BLAMED HOWARD'.",
 "At first the CIA blamed another traitor. Edward Lee Howard, a former officer who had fled to Moscow in 1985, had betrayed operations. But the agency then lost sources Howard could never have known about. The leaks had to come from somewhere else."),
("Card: 'THE BUG · THE BROKEN CODE · THE MOLE'.",
 "There were three possible explanations: the Soviets had bugged the CIA, broken its communications, or recruited someone inside. The agency looked hardest at the first two."),
# analysis: looking outward
("Card: 'ANALYSIS · LOOKING OUTWARD'.",
 "This is an inference, not a fact from the file, but it is the one most historians draw. The CIA had torn itself apart in the 1960s and 1970s hunting a mole who was never found, and careers had been wrecked by suspicion. A generation later, the institution was reluctant to suspect its own people. A technical leak was easier to accept than a colleague."),
("Card: 'WARRENTON · 90 EMPLOYEES'.",
 "The KGB helped that instinct along. In 1986 a Soviet officer told a CIA contact that the mole was at the Warrenton Training Center, a secret communications site in Virginia. Investigators worked through about ninety employees there for almost a year. They found plenty of difficult personalities, and no spy."),
("Map: Rome.",
 "In 1986 the CIA sent Ames to Rome. His performance there, once again, ranged from mediocre to poor, and his drinking was noted again. He kept meeting his Soviet handlers."),
# --- Act 3: the hunt
("CIA mole-hunt team, around 1990 (archive).",
 "Back at headquarters, a small team had been formed late in 1986 to find out what had gone wrong. It was led by Paul Redmond. Its lead investigator was Jeanne Vertefeuille, who had joined the agency as a typist in 1954. With her were Sandy Grimes, Diana Worthen and Dan Payne."),
("Jeanne Vertefeuille (archive).",
 "Vertefeuille kept the team deliberately small, so that the mole, if there was one, would not hear of it. Ames knew her. At one point, according to the record, he even suggested to the KGB that she was someone who could be framed."),
# polygraph analysis
("Card: 'POLYGRAPH · 1986 · 1991'.",
 "Twice while he was spying, in 1986 and 1991, Ames had to take the polygraph. He was terrified the first time. The KGB's advice was to relax."),
("Card: 'ANALYSIS · WHAT THE MACHINE MEASURES'.",
 "He passed both. The CIA later found that some of his answers had shown signs of deception, and concluded the examiners had been overly friendly. Ames himself said there was no special magic. Confidence, he said, and a friendly relationship with the examiner."),
("Card: 'A TEST OF NERVES, NOT TRUTH'.",
 "A polygraph measures stress, not lies. That is the lesson the case file draws, and it is still argued over. What is not in dispute is that the CIA leaned on it as a safety net, and in this case the net held nothing."),
# the money
("Card: 'NOVEMBER 1989 · A COLLEAGUE REPORTS'.",
 "The money was the thing that should have caught him. In November 1989 a fellow employee reported that Ames was living far beyond the means of a CIA officer, and that his wife's family in Colombia was not as rich as he claimed."),
("Card: 'THE DRAPES'.",
 "Diana Worthen had known Rosario before the marriage. When the two women talked about curtains for the Ames house, Worthen, who had just paid for her own, asked which room to start with. Rosario laughed and said not to worry about the price; they were going to have the whole house done at once."),
("Card: '$540,000 HOUSE · JAGUAR · $99,000 REMODEL'.",
 "The house in Arlington, Virginia, had cost five hundred and forty thousand dollars, paid in cash. There was a Jaguar, ninety-nine thousand dollars of remodeling, tailored suits, capped teeth. The minimum monthly payments on his credit cards were larger than his monthly salary."),
# analysis: why ignored
("Card: 'ANALYSIS · WHY NOBODY ADDED IT UP'.",
 "So why did it take years? The record gives ordinary answers. The investigator assigned to look at his finances went on a two-month training course, and nobody replaced him. Another false lead claimed the mole had been born in the Soviet Union. And the story of the wealthy Colombian in-laws was accepted for longer than it should have been."),
("Card: 'NOT A SECRET · A RECORD'.",
 "None of this required spycraft. It required someone to compare a salary with a bank account. The evidence was never hidden. It was simply never put side by side."),
("Card: two ledger columns, dates filling.",
 "Until Sandy Grimes did exactly that. She took the dates of Ames's lunches with Chuvakhin, which he had dutifully reported himself, and laid them against the dates of large cash deposits into his bank accounts in 1985 and 1986."),
("Card: '\"A GODDAMN RUSSIAN SPY\"'.",
 "They matched. Lunch, then deposit. Lunch, then deposit. Grimes, who had worked on Polyakov's case for years, told her colleagues that Ames was a goddamn Russian spy. The team's own accounts date that breakthrough to 1991 or 1992; the sources differ on the year."),
# arrest
("FBI, mailbox at 37th and R Streets, chalk mark, October 13, 1993.",
 "In March 1993 the FBI opened a full investigation. Agents watched his house, searched his trash and tracked his car. On October thirteenth, 1993, they photographed a horizontal chalk mark on a mailbox at Thirty-Seventh and R Streets in Washington. It was Ames's signal to the Russians that he wanted a meeting."),
("Replacement mailbox at 37th and R Streets.",
 "The original mailbox is now in the International Spy Museum. From November 1993 he was under almost constant surveillance."),
("Card: 'MOSCOW CONFERENCE · FEBRUARY 1994'.",
 "Then he was scheduled to travel to Moscow for a conference. The FBI decided it could not risk letting him go."),
("Card: 'FEBRUARY 21, 1994 · PRESIDENTS' DAY'.",
 "February twenty-first, 1994, was Presidents' Day, a holiday. Ames was at home. His supervisor called him in for an urgent meeting. Shortly after he drove off, his car was stopped in what looked like a routine traffic stop."),
("Card: '\"YOU MUST HAVE THE WRONG MAN\"'.",
 "According to the record, he told the agents they were making a big mistake; they must have the wrong man. Inside the house, an agent told Rosario, in Spanish, that she was under arrest too."),
("U.S. Courthouse, Alexandria, Virginia, figure of Justice (archive).",
 "On April twenty-eighth, 1994, Ames pleaded guilty in federal court in Alexandria, Virginia. Judge Claude Hilton sentenced him to life in prison without parole. As part of his plea deal, Rosario received five years for tax evasion and conspiracy to commit espionage."),
("Card: '\"VIRTUALLY ALL SOVIET AGENTS ... KNOWN TO ME\"'.",
 "In court he admitted he had compromised virtually all Soviet agents of the CIA and other American and foreign services known to him. Because his crimes came before the 1994 federal death penalty law, execution was never an option."),
# --- the cost, contested
("Card: 'ANALYSIS · HOW MANY?'.",
 "How many people died? The usual figure is at least ten sources executed, and more than a hundred operations compromised. The true number may never be known, because some of the names overlapped. In October 1985 an FBI agent named Robert Hanssen, a separate mole working alone, gave the KGB some of the same men."),
("Card: 'GORDIEVSKY · CONTESTED'.",
 "Then there is Oleg Gordievsky, the KGB officer in London who had worked for British intelligence for eleven years. He was recalled to Moscow in May 1985 and later escaped across the Finnish border. Ames was long suspected of betraying him, but by one FBI account he did not name Gordievsky until June thirteenth, weeks after the recall. Who warned Moscow first is still unresolved."),
("Card: 'A DISSENTING VIEW'.",
 "And there is a minority view. Tennent Bagley, a senior CIA counterintelligence officer, argued that some of the men Ames betrayed may have been working for the KGB all along. Most historians do not accept that, and the men's executions argue against it. But it is in the record, and it belongs in the file."),
("Card: 'FEED MATERIAL · 1986–1993'.",
 "One more cost came out later. With Ames inside, the KGB was able to run controlled sources that fed the CIA a mix of genuine intelligence and disinformation from 1986 to 1993. Some of that material reached three American presidents."),
# --- aftermath and verdict
("Card: '\"SORRY, THAT'S NOT MY WAY\"'.",
 "In Washington the anger was considerable. When the CIA director, James Woolsey, decided that no one would be fired or demoted over the case, Congress was furious. Some have clamored for heads to roll, he said. Sorry, that's not my way. He resigned under pressure."),
("Card: 'THE VERDICT OF THE FILE'.",
 "So what does the file say? It says Aldrich Ames was not a brilliant spy. He drank, he was careless, and he spent money in plain sight. It says the CIA had the warnings, the forms and the reports, and for years did not put them together."),
("Card: 'TWO COLUMNS'.",
 "And it says the case was not broken by a defector or a codebreaker, but by a few veteran analysts with long memories, who did the simplest thing in counterintelligence: they compared what a man said with what he spent."),
("Ames FBI mugshot, 1994, slow pull out.",
 "Aldrich Ames spent the rest of his life in federal prison. He died at the Federal Correctional Institution in Cumberland, Maryland, on January fifth, 2026, at the age of eighty-four. Sandy Grimes had died the summer before. Jeanne Vertefeuille died in 2012."),
("Card: 'IN MEMORY'.",
 "The men he named, Polyakov, Martynov, Motorin and the others, have no such records of their final years. Their files, on the other side, remain closed."),
("Card: sign-off.",
 "This file is closed. New files are declassified every day on The Defector Files."),
]

CHAPTERS = {}
_CH = [("Two columns of dates", "Two columns"), ("Aldrich Hazen Ames was born", "A CIA family"),
       ("New York went better", "The field years"), ("His marriage was ending", "Fifty thousand dollars"),
       ("Then Moscow did something", "The roll-up"), ("At first the CIA blamed", "Looking outward"),
       ("Back at headquarters", "The mole hunters"), ("Twice while he was spying", "The polygraph"),
       ("The money was the thing", "The money"), ("Until Sandy Grimes", "Lunch, then deposit"),
       ("In March 1993", "The chalk mark"), ("February twenty-first, 1994", "Presidents' Day"),
       ("How many people died", "What it cost"), ("So what does the file say", "The verdict of the file")]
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
