"""Source of truth for the Alger Hiss script: writes beats.json, script.md and chapters.json (run from anywhere)."""
import json, os

D = os.path.dirname(os.path.abspath(__file__))

HEAD = """# Script — Alger Hiss and the pumpkin papers: the prop and the typewriter (The Defector Files)

**Angle (originality rule 1):** the case is remembered by its prop. "The Pumpkin Papers" became
the name for all of Whittaker Chambers's evidence, but the pumpkin held the weakest part of it: when
the five rolls of film were finally released in 1975, one was blank and two were unclassified Navy
paperwork about life rafts and fire extinguishers. What the juries weighed was duller, and was
handed over two weeks before the pumpkin, in a lawyer's office in Baltimore: sixty-five typed pages,
four handwritten notes, and expert testimony that the pages came from the Hiss family's Woodstock
typewriter. Every serious doubt about the verdict since then lives in that dull evidence as well
(the machine's identity, the FBI's own private doubt about it, who typed), not in the pumpkin. The
film's real work was political: it put a freshman congressman, Richard Nixon, on the front pages,
and the grand jury indicted within two weeks. Our Rosenbergs file was built on Venona; this one is
built on the physical exhibits, and Venona appears only as one contested strand near the end.

**Analysis passages (rule 2):** beats 28-29 (the witness who lied; why the dates mattered), 37
(what the pumpkin added and what it did not), 45-51 (the typewriter question: what the experts
compared, the FBI's private doubt, the forgery theory against Judge Goddard's two questions,
Weinstein and Kisseloff — marked contested), 52-54 (what the 1975 release and the tapes change),
55-57 (Venona and the archives — contested, both sides), 58-60 (the verdict of the file).

**Opening (rule 3):** a researcher going to court in 1975 to see the evidence, then the inventory
of the five rolls read out — a reverse-chronology open from the archive release. Not the
two-statements open of the Rosenbergs, the roll call of Walker, the newspaper headline of Bentley,
the intercepted message of Mata Hari, the cost-first ledger of Ames, the evidence problem of Fuchs,
the assignment contradiction of Hanssen, the object of Abel, the scene behind glass of Duquesne, or
the landing of Pastorius.

**Experiment (weekly plan, 8 Dec):** long title formula = number + twist; Short hook = question.

## Hooks (yt-script hookscore.py; the scorer rewards "you", which this channel avoids)
See hooks.txt for scores. Kept: the researcher and the five rolls.

## Script
"""

B = [
# --- cold open: 1975, the inventory
("Card: 'JULY 31, 1975 · THE JUSTICE DEPARTMENT RELEASES FIVE ROLLS OF FILM'; then the NARA photograph of the film canisters.",
 "In 1975, an economist at the University of Michigan named Stephen Salant went to court to see five rolls of thirty-five millimeter film. For twenty-seven years they had been described as evidence too sensitive to show. On July thirty-first, 1975, the Justice Department released copies."),
("Card (inventory): 'ROLL 1 · BLANK · ROLLS 2–3 · NAVY: LIFE RAFTS, FIRE EXTINGUISHERS · ROLLS 4–5 · STATE DEPARTMENT, 1938'.",
 "One roll was completely blank, ruined by overexposure. Two were faint copies of unclassified Navy Department papers, on subjects like life rafts and fire extinguishers. Only the last two held what the country had been told about: photographs of State Department documents from 1938."),
("The pumpkin papers canisters (National Archives), slow push.",
 "These were the Pumpkin Papers. In December 1948 they had been pulled out of a hollowed-out pumpkin on a Maryland farm and handed to congressional investigators in the dark. Within two weeks, a former senior official of the State Department was indicted."),
("Alger Hiss before the grand jury, December 1948 (archive).",
 "His name was Alger Hiss. A Harvard lawyer who had helped run the conference that founded the United Nations. In January 1950 he was convicted of lying under oath, and he spent three years and eight months in a federal prison. He said he was innocent until the day he died, at ninety-two."),
("Card: 'THE PROP AND THE EVIDENCE'.",
 "Everyone remembers the pumpkin. This file argues that it was the least important object in the case. What convicted Alger Hiss was duller: a stack of typed pages and an old typewriter. And every serious doubt about that verdict lives in the same dull place. Hold on to that."),
("Card: title — THE DEFECTOR FILES.",
 "This is The Defector Files."),
# --- two men
("Alger Hiss, Johns Hopkins yearbook, 1926 (archive).",
 "Alger Hiss was born in Baltimore on November eleventh, 1904. His father died when he was two. He became the boy who did everything right: most popular student at Johns Hopkins, Phi Beta Kappa, Harvard Law School, where he was a favorite of Felix Frankfurter, and then a year as clerk to Justice Oliver Wendell Holmes."),
("The State, War and Navy Building, Washington, home of the State Department (Library of Congress).",
 "In the New Deal he went to Washington as a government lawyer: the agriculture program, a Senate committee investigating the arms industry, then, from 1936, the State Department, as an assistant to Assistant Secretary Francis Sayre. He was married to Priscilla, a Bryn Mawr graduate, with a stepson and a young son."),
("Yalta, February 1945: the American delegation (Library of Congress / National Archives).",
 "By 1945 he was one of the department's rising men. He went to Yalta with Secretary of State Edward Stettinius, and that spring he was Secretary-General of the San Francisco conference that wrote the United Nations Charter. In 1946 he left government to run the Carnegie Endowment for International Peace."),
("Whittaker Chambers, 1948 (archive), slow push.",
 "Whittaker Chambers was born in Philadelphia in 1901. A gifted, troubled writer, he joined the Communist Party in 1925, and by his own account went underground in 1932, as a courier for Soviet military intelligence, carrying documents from sources in Washington to handlers in New York."),
("Card: 'COURIER · CODE NAME KARL · 1932–1938'.",
 "That is not an allegation. It is his own confession, given under oath and written up in his memoir, Witness. He said that among the sources he served was a small group of officials in the government, and that one of them was Alger Hiss. So the case begins with two men who cannot both be telling the truth: a polished public servant, and a confessed former spy who, as we will see, lied under oath himself."),
# --- the life preserver
("Card: 'THE GREAT PURGE · 1936–1938'; then Chambers, bust portrait (Library of Congress).",
 "By 1937, Chambers was losing his faith. In Moscow, Stalin's purges were consuming the very people who ran agents abroad. Defectors were turning up dead. When he was ordered to travel to Moscow, he did not go."),
("Card: 'A LIFE PRESERVER'.",
 "Instead, he began to keep back some of what passed through his hands: typed copies, handwritten notes, rolls of film. He later called it a life preserver. If the Soviets came for him or his family, he would have proof of what he knew."),
("Card: 'BROOKLYN · A DUMBWAITER SHAFT'.",
 "In 1938 he broke away and took his wife and children into hiding. The envelope went to his wife's nephew, Nathan Levine, a lawyer in Brooklyn, who hid it in an unused dumbwaiter shaft. It stayed there for ten years. Nobody opened it."),
("Assistant Secretary of State Adolf Berle (archive) / Francis Sayre, 1939 (Library of Congress).",
 "In September 1939, days after Stalin signed his pact with Hitler, Chambers went to Assistant Secretary of State Adolf Berle and named names, Alger Hiss and his brother Donald among them. Berle took notes and passed them up. President Roosevelt reportedly brushed it aside. The notes went into a file."),
# --- August 1948
("The House Committee on Un-American Activities in session, Dies era, 1938 (Library of Congress).",
 "Nine years later, in the summer of 1948, the House Committee on Un-American Activities was holding hearings on Soviet spying in the government. On August third it called Chambers, by then a senior editor at Time magazine, as a witness."),
("Card (quote): 'The purpose of this group at that time was not primarily espionage.' — Chambers, HUAC, August 3, 1948.",
 "He named a secret communist group inside the New Deal, and he named Alger Hiss as a member of it. But notice what he did not say. Its purpose, he said, was not primarily espionage, but placing communists in the government. Hold on to that sentence."),
("Alger Hiss, 1950 (archive).",
 "Two days later Hiss demanded to be heard. He denied it all. He had never been a communist. And he said he had never known a man named Whittaker Chambers. Shown a photograph, he said the face might look familiar. The committee, under fire from President Truman, was ready to drop it."),
("Congressman Richard Nixon (archive), slow push.",
 "One member was not. Richard Nixon, a thirty-five-year-old freshman congressman from California, had been privately briefed on what the FBI suspected about Hiss. He found Hiss insolent, he later wrote, and he persuaded the committee to let him chair a subcommittee on one narrow question: did these two men know each other?"),
("Card: 'AUGUST 7, 1948 · EXECUTIVE SESSION'.",
 "On August seventh, in a closed session, Chambers was asked for every detail he could remember of the Hiss household: the houses, the furniture, the nicknames, the dog, the car. He gave dozens of them."),
("Card: 'A PROTHONOTARY WARBLER'.",
 "One was a bird. Hiss and his wife, Chambers said, were amateur birdwatchers, and Hiss had once been thrilled to see a rare one near the Potomac: a prothonotary warbler. On August sixteenth, Hiss was asked about his hobbies. He mentioned birds. And he mentioned, with pleasure, that he had once seen a prothonotary warbler."),
("Card: 'COMMODORE HOTEL · NEW YORK · AUGUST 17, 1948'.",
 "The next day the subcommittee brought the two men face to face in a hotel room in New York. Hiss looked at Chambers, asked him to open his mouth, and listened to him speak. Then he said he had known this man, but under another name: George Crosley, a freelance writer, to whom he had sublet an apartment and given an old car."),
("Card (quote): 'Very easily, Alger. I was a Communist and you were a Communist.'",
 "Chambers denied ever using that name. In a public session a week later, Hiss asked him how he could reconcile his answers. The reply went into the record. Very easily, Alger. I was a Communist and you were a Communist."),
# --- the libel suit and Baltimore
("Card: 'LIBEL SUIT · $75,000 · BALTIMORE'.",
 "Testimony to Congress is protected from libel suits. Hiss challenged Chambers to say it in public, and Chambers did, on a national radio program. Hiss sued him in Baltimore for seventy-five thousand dollars. It looked like the move of an innocent man."),
("Card: 'NOVEMBER 1948 · THE DUMBWAITER'.",
 "Hiss's lawyers asked Chambers to produce anything he had in writing from Alger Hiss. Chambers went to Brooklyn. In the dumbwaiter shaft, the envelope was still there, ten years old, covered in dust."),
("Card (exhibit list): 'THE BALTIMORE DOCUMENTS · 65 TYPED PAGES · 4 HANDWRITTEN NOTES'.",
 "On November seventeenth, 1948, at a deposition in a lawyer's office in Baltimore, he handed over sixty-five typed pages, copies of State Department cables and reports, the last of them dated April first, 1938. And four notes, summarizing cables, in Alger Hiss's own handwriting."),
("Card: 'TYPED AT HOME · RETYPED FROM THE ORIGINALS'.",
 "His story was now much bigger. Hiss, he said, had brought documents home from the State Department at night. Priscilla Hiss had retyped many of them on the family typewriter, and he, Chambers, had carried the copies to be photographed for the Soviets. Priscilla Hiss was never charged with anything. This was his account."),
("Card: 'ANALYSIS · THE WITNESS WHO LIED'.",
 "It was also a confession of perjury. Under oath, more than once, Chambers had said the group did not do espionage. Now he said it did. He had also given different dates for when he broke with the Party: 1937, then early 1938, and finally, at trial, April fifteenth, 1938. Hiss's defenders have never let that go."),
("Card: 'ANALYSIS · WHY DATES MATTER'.",
 "But look at what the new date does. Hiss had said he last saw Crosley in 1936. The typed pages carried dates from January to April 1938. If they came from Hiss, then he had known Chambers long after he said he had. The paper itself, not the witness, now carried the accusation. That is an interpretation of the record, and it is the prosecution's."),
# --- the pumpkin
("Chambers's farm near Westminster, Maryland (archive).",
 "There was one thing Chambers had not handed over. He had kept back the film. He took it home to his farm near Westminster, Maryland. He expected Hiss's investigators to search the house."),
("Card: 'DECEMBER 1, 1948 · A STRAWBERRY PATCH · A PUMPKIN'.",
 "On December first, he went out to an old strawberry patch where pumpkins had seeded themselves, hollowed one out, put the film inside, and replaced the top. It was a hiding place for a single night."),
("Card: 'DECEMBER 2, 1948 · AFTER DARK'.",
 "The next evening two committee investigators, with a subpoena, drove out to the farm. Chambers led them into the field in the dark, lifted the top off the pumpkin, and handed them the rolls of film wrapped in waxed paper."),
("Nixon with the pumpkin-papers microfilm (photograph of 1950, archive); then the canisters.",
 "Nixon, by his own account, was on a ship bound for Panama. He came back. Within days he and the committee's chief investigator, Robert Stripling, were holding the film up for the press photographers. Someone gave it a name that stuck forever. The Pumpkin Papers."),
("Card: 'KODAK · 1945?'.",
 "There was one terrible hour. The committee asked Eastman Kodak when that type of film had been made. The first answer, as Nixon and Chambers's biographer Sam Tanenhaus tell it, was that it had not been made before 1945. If so, Chambers could not have photographed anything with it in 1938."),
("Card: 'KODAK · 1937'.",
 "Then Kodak corrected itself. The film type had been made in the 1930s, stopped during the war, and resumed in 1945. The stock was consistent with 1937 or 1938. The accounts of that hour vary. The outcome does not: the story survived."),
("The Justice Department and grand jury: Alger Hiss testifying, December 15, 1948 (archive).",
 "There had been talk of charging Chambers with perjury. Instead, on December fifteenth, 1948, a federal grand jury in New York indicted Alger Hiss on two counts of perjury: for denying that he had given documents to Chambers, and for denying that he had seen him after January first, 1937."),
("Card: 'ANALYSIS · WHAT THE PUMPKIN ADDED'.",
 "So what did the pumpkin add? Legally, little that was new: two rolls of State Department documents, of the same kind already handed over in Baltimore. What it added was a picture. A farm, a field at night, a vegetable full of secrets. It turned a dispute about typed paper into a national story, and it made a freshman congressman famous. That is an interpretation, not a finding of any court."),
# --- the trials
("Foley Square courthouse, New York (Library of Congress).",
 "Hiss could not be charged with espionage. The time limit had run out. He was tried for lying about it. The first trial opened at the federal courthouse at Foley Square, Manhattan, on May thirty-first, 1949."),
("Card: 'CHARACTER WITNESSES · JUSTICE FRANKFURTER · JUSTICE REED · ADLAI STEVENSON'.",
 "The defense called remarkable character witnesses, among them two sitting Supreme Court justices, Felix Frankfurter and Stanley Reed, and the governor of Illinois, Adlai Stevenson. Chambers, on the stand, admitted that he had lied under oath before."),
("Card: 'WOODSTOCK · SERIAL N230099'.",
 "And then there was the typewriter. The Hisses had owned a Woodstock, bought in the 1920s by Priscilla's father. They had given it away years before, to the family of their former maid. Both sides hunted for it. In April 1949, Hiss's own side found it, through the maid's son and Alger's brother Donald, and the defense brought it into court as an exhibit."),
("Card: 'THE HISS STANDARDS'.",
 "The prosecution's experts did not need the machine itself. The FBI's document examiner compared the Baltimore pages with letters known to have been typed in the Hiss household in the 1930s, the so-called Hiss standards. Same typewriter, he testified. The same small flaws in the same letters."),
("Card: 'FIRST TRIAL · 8 TO 4 · HUNG JURY'; then 'SECOND TRIAL · NOVEMBER 1949 – JANUARY 1950'.",
 "In July 1949 the first jury deadlocked, eight for conviction, four against. The second trial ran from November 1949 into January 1950, before Judge Henry Goddard. A new witness, Hede Massing, a confessed former Soviet agent, testified that she had met Hiss in 1935 and joked with him about recruiting the same man. It was slight corroboration, and it is disputed too."),
("Card: 'GUILTY · BOTH COUNTS · JANUARY 21, 1950'.",
 "On January twenty-first, 1950, the jury found Alger Hiss guilty on both counts. He spoke two sentences in court. The first thanked the judge. The second said that one day it would be shown how forgery by typewriter had been committed. Four days later he was sentenced to five years."),
("Alger Hiss, booking photograph (archive).",
 "Two weeks later, Senator Joseph McCarthy gave his Wheeling speech about communists in the State Department. That fall Nixon won a Senate seat. In March 1951, his appeals lost, Hiss went to the federal penitentiary at Lewisburg, Pennsylvania."),
# --- the typewriter question
("Card: 'ANALYSIS · FORGERY BY TYPEWRITER'.",
 "So the verdict rested on paper and a machine. That is where the defenders went. In 1952 Hiss's new lawyer, Chester Lane, argued that the typewriter in evidence was a fake: a newer machine, he said, altered to type like the Hisses' old one, and planted where the defense would find it. This is contested, and it remains contested."),
("Card: 'TWO YEARS TO BUILD A MATCH'.",
 "To show it was possible, the defense hired a typewriter expert, Martin Tytell. He spent about two years building a Woodstock whose type matched the quirks of the Hiss machine. It proved such a forgery could be made. It did not prove that one had been."),
("Card (quote): Judge Goddard, 1952: how would Chambers have the skills, and know where to plant it?",
 "Judge Goddard denied a new trial in July 1952. He asked two questions that every later court repeated. Where was the evidence that Chambers had the skills and tools to forge a typewriter? And if he had built one, how would he have known where to plant it, so that Hiss's own people would find it?"),
("Card: 'ANALYSIS · THE FBI'S PRIVATE DOUBT'.",
 "But in the 1970s, FBI files released under the Freedom of Information Act showed something the defense had never been told. As the first trial began, the Bureau had privately doubted that the machine in court was the Hisses' typewriter at all, because its serial number seemed too late for the date the family had it. The same doubt Hiss's lawyers raised in 1952."),
("Card: 'ANALYSIS · WHAT THE DOUBT DOES AND DOES NOT DO'.",
 "The narrow point is this. The experts matched typed pages to typed pages. If the machine in court was the wrong machine, that does not by itself touch that match. It does mean that a central exhibit was not what the jury was led to believe it was, and that the government knew of a doubt it did not share."),
("Card: 'WHO FOUND THE MACHINE?'.",
 "The historian Allen Weinstein, who came to believe Hiss was guilty, turned the forgery theory around. If anyone had the chance to swap a typewriter, he wrote, it was the people who actually found it: Hiss's own side. In 2025 the writer Jeff Kisseloff argued the opposite, pointing at a private investigator who had worked for the defense while reporting to the FBI. Neither claim has been proven."),
("Card: 'THE MACHINE, NOT THE PUMPKIN'.",
 "Notice where all of this happens. Every serious argument about Hiss's guilt in court is about sixty-five typed pages and one Woodstock. None of it is about the pumpkin."),
# --- what the film was
("Card (inventory, again): 'BLANK · LIFE RAFTS · FIRE EXTINGUISHERS · STATE, 1938'.",
 "Which brings the file back to 1975. When the film was finally released, its contents were an anticlimax. A blank roll. Navy paperwork. And copies of the same kind of State Department material the juries had already seen on paper. A few days later, Massachusetts readmitted Hiss to the bar, the first lawyer there readmitted after a major criminal conviction."),
("Card (quote): 'We won the Hiss case in the papers.' — Nixon, White House tapes.",
 "Nixon himself, on his White House tapes, described how the case had been won. We won the Hiss case in the papers, he said. I leaked out the testimony. I had Hiss convicted before he ever got to the grand jury."),
("Card: 'ANALYSIS · A CASE WON TWICE'.",
 "Read that carefully. It is a boast about publicity, not a confession of fabrication. A related claim, that Nixon once said a typewriter had been built for the case, comes secondhand, was denied, and is disputed. What the tapes do show is that the man who made the pumpkin famous understood exactly what it was for."),
# --- Venona and the archives (contested)
("The Venona decrypt said to refer to Hiss, 1945 (National Security Agency).",
 "Was Hiss a Soviet agent? That question outlived everyone in this file. In 1995 the government released Venona, the decoded Soviet cables. One, sent from Washington on March thirtieth, 1945, describes an agent code-named Ales, who went to Yalta and then on to Moscow. Hiss did both. An FBI agent concluded Ales was probably Hiss."),
("Card: 'CONTESTED · ALES'.",
 "Others disagree. Hiss's lawyer argued the details did not fit, and two researchers proposed another official at Yalta. In 2009 the historians John Earl Haynes and Harvey Klehr, with the former KGB officer Alexander Vassiliev, published notes from KGB files that they say settle it. Their critics question how those notes were obtained and whether they say what is claimed."),
("Card: 'CONTESTED · THE ARCHIVES'.",
 "In 1992 a Russian general said the archives held no proof against Hiss, then admitted he had searched for only two days. Historians on both sides have read Soviet files that seem to say opposite things. Allen Weinstein called the Venona evidence persuasive but not conclusive. On this file, that is still the honest phrase."),
# --- the verdict of the file
("Card: 'THE VERDICT OF THE FILE · THE COURT'.",
 "So what does the file show? A jury, on its second try, decided that Alger Hiss lied when he said he gave no documents to Whittaker Chambers and had not seen him after the start of 1937. The handwritten notes were in his hand. The typed pages matched his family's letters. No court has ever overturned that."),
("Card: 'THE VERDICT OF THE FILE · THE DOUBT'.",
 "It also shows a star witness who had lied under oath, a key exhibit the government privately doubted, and a prosecution helped along by a congressman who later boasted of leaking his way to a conviction. Those are facts too, and they are why the case has never closed in the public mind."),
("Card: 'THE VERDICT OF THE FILE · THE PUMPKIN'.",
 "And the pumpkin? It was a hiding place for one night. It held the least important evidence in the case. It gave the case its name, gave a young politician his career, and gave the country a picture to remember instead of the paper that mattered."),
("Alger Hiss, 1965 (archive) / Whittaker Chambers (archive).",
 "Whittaker Chambers died on his farm in 1961, and was later awarded the Presidential Medal of Freedom. Alger Hiss died in New York on November fifteenth, 1996, at ninety-two, still saying he was innocent. Priscilla Hiss, never charged, died in 1984."),
("Card: sign-off.",
 "This file is closed. New files are declassified every day on The Defector Files."),
]

CHAPTERS = {}
_CH = [("In 1975, an economist", "Five rolls of film"), ("Alger Hiss was born", "Two men"),
       ("By 1937, Chambers", "The life preserver"), ("Nine years later", "August 1948"),
       ("One was a bird", "The warbler and the hotel room"), ("Testimony to Congress", "The Baltimore documents"),
       ("There was one thing", "The pumpkin"), ("There was one terrible hour", "Kodak"),
       ("Hiss could not be charged", "Foley Square"), ("So the verdict rested", "The typewriter question"),
       ("Which brings the file back", "What the film was"), ("Was Hiss a Soviet agent", "Ales"),
       ("So what does the file show", "The verdict of the file")]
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
