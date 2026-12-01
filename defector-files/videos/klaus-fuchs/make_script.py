"""Source of truth for the Fuchs script: writes beats.json, script.md and chapters.json (run from repo root)."""
import json, os

D = os.path.dirname(os.path.abspath(__file__))

HEAD = """# Script — Klaus Fuchs, the confession that was the whole case (The Defector Files)

**Angle (originality rule 1):** the usual telling is "the codebreakers caught the atom spy". The
record shows the decrypts that exposed him could never be shown in a courtroom, so the case
against the most damaging atomic spy of the war rested on one thing: his own confession, coaxed
out by an MI5 interviewer under terms that are still disputed. That same confession then became
the first link in the chain to Harry Gold, David Greenglass and the Rosenbergs.

**Analysis passages (rule 2):** beats 14-15 (the 1934 warning and why it was discounted), 34-36
(the evidence problem: why Venona could not be used), 42-44 (was the confession induced? Skardon's
report against Greenspan's reading; marked as contested), 49-51 (how much did he speed the Soviet
bomb? Fuchs's estimate, Bethe, Beria's distrust), 56-57 (the verdict of the file).

**Opening (rule 3):** an evidence-problem opening ("a spy and no evidence it could use"), told
from the investigators' side. Not the assignment contradiction of Hanssen, the object of Abel,
the scene behind glass of Duquesne or the date lead of the Rosenberg pilot.

## Hooks (yt-script hookscore.py; the scorer rewards "you", which this channel avoids)
1. In 1950 MI5 had a spy and no evidence it could use. All it had was one patient interviewer... — 40
2. He gave Moscow the design of the plutonium bomb, and the trial that ended his career lasted less than ninety minutes. — 34
3. His statement ran to several pages, and the line that mattered most was the one the interviewer left out of his report. — 34
4. Four years after he handed over the bomb, the confession of one quiet physicist sent two Americans to the electric chair. — 34
5. The proof that he was a spy sat in a locked codebreaking room. No court in Britain would ever be allowed to see it. — 28
Kept: 1 as the opening (beats 01-03), with 2's ninety-minute trial (beat 04) and 4's chain (beat 05)
inside the first 45 seconds.

## Script
"""

B = [
# --- cold open
("Card: 'A SPY · NO EVIDENCE' over the Harwell main gate, slow push.",
 "In the winter of 1949, British security had a spy and no evidence it could use. They knew his name. They knew, roughly, what he had done. They could not tell a court how they knew."),
("Los Alamos ID badge photograph of Klaus Fuchs, slow push in.",
 "The man was Klaus Fuchs, the head of theoretical physics at Britain's atomic research establishment at Harwell. A quiet, polite, chain-smoking German refugee. One of the best bomb physicists in the West."),
("Card: 'ONE INTERVIEWER' over Harwell 1957 aerial.",
 "So the case came down to one MI5 officer with a soft voice and a great deal of patience, sitting across a table from Fuchs, waiting for him to say it himself."),
("Trinity fireball, sixteen milliseconds.",
 "He did say it. He confessed to handing Moscow the design of the plutonium bomb. And the trial that followed lasted less than ninety minutes, because his own words were the only evidence the Crown would ever put in front of a judge."),
("Card: chain of names, FUCHS → GOLD → GREENGLASS → ROSENBERG.",
 "That confession did not stay in London. Within months it had led the FBI to a chemist in Philadelphia, then to a machinist in New York, and then to a couple named Julius and Ethel Rosenberg."),
("Card: 'THE CONFESSION WAS THE CASE'.",
 "This is the story of how the most damaging atomic spy of the war was caught, and why, in the end, the whole case rested on a conversation."),
("Title card: THE DEFECTOR FILES · Case file: Klaus Fuchs, 1941–1950.",
 "This is The Defector Files."),
# --- Act 1: the recruit
("Map card: Germany, Rüsselsheim, Kiel, Berlin.",
 "Klaus Emil Julius Fuchs was born on December twenty-ninth, 1911, in Rüsselsheim, in Germany, the son of a Lutheran pastor named Emil Fuchs. His father was a socialist and later a Quaker, a man who said unpopular things out loud. At school the Fuchs children were mocked for it. They were called the red foxes. Fuchs is the German word for fox."),
("Card: 'KIEL · 1932' communist party.",
 "In 1931 his mother took her own life. A year later, as a student at Kiel, Fuchs broke with the Social Democrats and joined the Communist Party of Germany. He spoke at meetings. At one Nazi gathering, according to his own later account, he was beaten and thrown into a river."),
("Card: 'FEBRUARY 28, 1933 · REICHSTAG FIRE'.",
 "On February twenty-eighth, 1933, he was on a train to Berlin for a party meeting when he read that the Reichstag had burned. He understood at once who would be blamed. He took the hammer-and-sickle pin off his lapel. He spent five months in hiding, then left Germany for good."),
("Card: 'SEPTEMBER 24, 1933 · ENGLAND'.",
 "He landed in England on September twenty-fourth, 1933, twenty-one years old, a refugee with a gift for mathematics. Hold on to that date. British security would be asked, more than once, what it knew about him from the start."),
("Poynting Physics building, University of Birmingham.",
 "Bristol gave him a doctorate. Edinburgh, under the physicist Max Born, gave him a second. In 1940 he was interned as an enemy alien and shipped to a camp in Canada. Born campaigned for his release, and in 1941 he was back, and recruited by Rudolf Peierls in Birmingham for the most secret project in Britain: Tube Alloys, the British atomic bomb."),
("Card: 'BRITISH SUBJECT · JULY 31, 1942' and Official Secrets Act.",
 "On July thirty-first, 1942, Klaus Fuchs became a British subject and signed the Official Secrets Act. By then, according to his own confession, he had already begun passing the project's work to the Soviet Union."),
("Card: 'THE 1934 REPORT' · Analysis.",
 "Here is the first question the file raises. MI5 had been told, as early as 1934, that Fuchs was a communist. The information came from the German consulate in Bristol, and behind it, the Gestapo. It was put aside, as the word of a Nazi state about an enemy of the Nazi state."),
("Card: 'A REASONABLE MISTAKE?' · interpretation.",
 "Was that a mistake? This is interpretation, not a finding. In 1934 it was a reasonable call; the Gestapo called most of its opponents communists. The harder question is why, when he was cleared for atomic work during the war, no one went back and asked him directly. Hold on to that too."),
("Card: 'SONYA' · country lanes near Banbury.",
 "His first Soviet contact was a military intelligence officer at the Soviet embassy in London. Then a courier was found so that he would not have to keep travelling to the capital: Ursula Kuczynski, codenamed Sonya, a German communist and a major in Soviet military intelligence. They met on country lanes near Banbury. He handed over papers. She took them to Moscow's men."),
("Card: 'WHY?' · the motive in his own words.",
 "Why did he do it? Here the record has his own answer, written after his arrest. He said he believed knowledge of atomic research should not be the private property of any one country. He said the Soviet Union was carrying the war against Hitler and was being kept in the dark by its allies. He did it for no money that the record shows."),
# --- Act 2: the work
("Card: 'NEW YORK · DECEMBER 1943'.",
 "At the end of 1943 Fuchs sailed to New York with the British mission to the Manhattan Project. His Soviet handling moved from military intelligence to the NKGB, the civilian service. And in early 1944 he met the man who would carry his secrets for the next two years."),
("NARA trial exhibit: photograph of Harry Gold.",
 "Harry Gold. A small, nervous chemist from Philadelphia, born in Switzerland, raised in the poor Jewish streets of South Philadelphia. To the Soviets he was a reliable courier. To Fuchs he was simply Raymond."),
("Card: 'THE RECOGNITION SIGNAL' · according to Gold.",
 "According to Gold's later statements, their first meeting in New York was arranged with props. Fuchs carried a tennis ball. Gold wore gloves and carried a second pair, and a book with a green cover. Nobody needed a name."),
("Los Alamos ID badge, Fuchs, closer crop.",
 "In August 1944 Fuchs was moved to the secret laboratory at Los Alamos, in New Mexico. He joined the Theoretical Division under Hans Bethe. His speciality was implosion, the hardest problem on the mesa."),
("Trinity device readied in the tower.",
 "Here is the mechanism, because it matters. A plutonium bomb could not be built like a gun, with one piece fired into another. The plutonium would go off too early. Instead, a sphere of explosives had to crush the core inward, perfectly evenly, in a few millionths of a second. Fuchs worked on exactly that."),
("Card: 'A POPULAR, RETICENT BACHELOR'.",
 "At Los Alamos he was liked. He went to parties and babysat for colleagues. He lent his Buick to Richard Feynman, so that Feynman could visit his dying wife in a hospital in Albuquerque. The laboratory's later director, Norris Bradbury, called him a very popular, very reticent bachelor, who worked very hard for us, and very hard for Russia too."),
("Card: 'SANTA FE · JUNE 2, 1945'.",
 "On June second, 1945, Fuchs drove into Santa Fe and met Gold near a bridge. He handed over a description of the plutonium bomb. According to his later statement to British officials, it included a sketch of the bomb and its parts with the important dimensions, the core, the initiator at its centre, and the news that a test was planned for July."),
("Card: 'THE NEXT DAY · ALBUQUERQUE' with the Jell-O box exhibit.",
 "Gold did not go straight home. The next day, in Albuquerque, he knocked on the door of a young army machinist at Los Alamos named David Greenglass, and matched a torn piece of a Jell-O box with the piece Greenglass held. Hold on to that box. It will come back."),
("Trinity tower.",
 "On July sixteenth, 1945, before dawn, the first atomic bomb was exploded at a site called Trinity, in the New Mexico desert. Fuchs was one of the scientists watching."),
("Trinity colour photograph.",
 "The device that lit that desert was, in its essentials, the design he had described to Gold six weeks earlier. In September, after Hiroshima and Nagasaki, he met Gold in Santa Fe again, and told him more."),
("Fat Man assembled on Tinian, 1945.",
 "After the war he stayed at Los Alamos into 1946. He sat in on the first secret conference on the hydrogen bomb, the Super. He even filed a patent with John von Neumann on a design for it."),
# --- Act 3: Harwell and the hunt
("AERE Harwell, 1957 aerial view.",
 "In the summer of 1946 Britain called him home. He became head of the Theoretical Physics Division at the new Atomic Energy Research Establishment at Harwell, in Oxfordshire. He was trusted with almost everything Britain had."),
("Card: 'FEKLISOV · 1947–1949'.",
 "And he went on. Between late 1947 and the spring of 1949 he met a Soviet officer, Alexander Feklisov, about half a dozen times in London. He passed what he knew about the hydrogen bomb work and the American tests. The last handover, he later said, was in February or March of 1949."),
("Joe-1 fallout prediction map, US Weather Bureau, 1949.",
 "On August twenty-ninth, 1949, the Soviet Union tested its first atomic bomb in Kazakhstan. American weather flights picked up the radioactive debris days later. On September twenty-third, President Truman told the world."),
("Card: 'FOUR YEARS' · US estimates had said years longer.",
 "Western estimates had put a Soviet bomb years away. The Soviet device, it emerged much later, followed the American implosion design closely. The question in Washington and London was no longer whether there had been a leak. It was who."),
("Venona codebreakers at Arlington Hall.",
 "The answer was already sitting in a room in Virginia. At Arlington Hall, American codebreakers had been working since 1943 on Soviet intelligence telegrams, a project later known as Venona. A flaw in how the Soviets reused their one-time pads let them read fragments of messages from the war years."),
("Card: telegram, 'CHARLES · REST' fragments.",
 "Some of those fragments, from 1944 and 1945, described a British scientist on the Manhattan Project, under the cover names Rest and then Charles. One quoted a technical paper. In the late summer of 1949, the FBI and British codebreakers matched the paper and the details to one man. Klaus Fuchs."),
("Card: 'THE PROBLEM' · Analysis.",
 "And here is the problem at the centre of this case. The decrypts were among the most closely guarded secrets of the Western alliance. To use them in court would tell Moscow its codes had been broken, and burn every other lead they held. So the proof could not be shown."),
("Card: 'NO PHOTOGRAPHS · NO DOCUMENTS · NO WITNESS'.",
 "There was nothing else. No one had photographed Fuchs with Gold. No documents had been found on him. The Soviets had cut contact in early 1949. Without a confession there was no case, and the histories written from the MI5 files show that both sides of the Atlantic knew it."),
("Card: 'AN OPENING' · October 1949.",
 "Then Fuchs gave them an opening himself. In October 1949 he went to Harwell's security officer, Henry Arnold, with a problem. His father had been offered a professorship in Leipzig, in the Soviet zone of Germany. Should he resign?"),
# --- The interviews
("Card: 'WILLIAM SKARDON · MI5'.",
 "MI5 sent its best interviewer. William Skardon, a former detective, was known for a mild manner and a long memory. He did not shout. He listened, and he came back."),
("Card: 'DECEMBER 21, 1949'.",
 "On December twenty-first, 1949, Skardon met Fuchs at Harwell, ostensibly about his father. Then, without warning, he asked whether Fuchs had passed information to the Soviets in New York. Fuchs said no. He was not arrested. He was allowed to go back to work."),
("Harwell main gate.",
 "Over the following weeks Skardon came back, again and again. Meanwhile Harwell told Fuchs that, because of his father, he would have to leave the establishment, and offered to help him find a university post. He was a man about to lose the only home he had in England."),
("Card: 'JANUARY 24, 1950'.",
 "On January twenty-fourth, 1950, at their fourth meeting, Fuchs told Skardon he had been passing information to the Soviets since 1942. Three days later, at the War Office in London, he signed a written statement."),
("Card: quote, 'I was given the chance of admitting it and staying at Harwell or clearing out.'",
 "One sentence in that statement has troubled historians ever since. In his own words: I was given the chance of admitting it and staying at Harwell or clearing out."),
("Card: 'WAS IT A PROMISE?' · contested.",
 "Was that a promise? Skardon's written report on the meeting did not mention any offer that Fuchs could stay. The historian Nancy Thorndike Greenspan, who worked through the files, argues that something very like that offer was made, and that MI5 then agreed to keep Fuchs in his present state of mind. Other historians read the same pages more kindly to Skardon."),
("Card: 'THE COURT NEVER HEARD IT'.",
 "Here is what the record does show. Under English law a confession obtained by an inducement could be thrown out. Fuchs accepted his lawyer's advice not to raise the question. The court never heard the argument. Our reading, and it is only a reading, is that the one piece of evidence the case stood on was never tested."),
("Card: 'FEBRUARY 2, 1950 · ARRESTED'.",
 "On February second, 1950, Fuchs was arrested at an office in London and charged under the Official Secrets Act. When his old friend Rudolf Peierls visited him in custody and asked why, Fuchs answered that knowledge of atomic research should not be the private property of any one country."),
("Card: 'OLD BAILEY · MARCH 1, 1950'.",
 "On March first, 1950, at the Old Bailey, he pleaded guilty to four counts. The prosecutor was the Attorney General, Sir Hartley Shawcross. The judge, Lord Goddard, gave him fourteen years, the maximum the law allowed. It could not be treason, which carried death, because in the war years the Soviet Union had been an ally."),
("Card: 'UNDER NINETY MINUTES'.",
 "The trial took less than ninety minutes. No codebreaker gave evidence. The secret that had caught him stayed secret for another forty-five years."),
# --- The chain
("Card: 'WORMWOOD SCRUBS · MAY 1950' with FBI.",
 "But the Americans wanted the courier. Fuchs had described Raymond only vaguely. In May 1950 FBI agents were allowed to question him in prison. He was shown photographs and film of a suspect. At first he did not identify him. Then, after more prompting, he did."),
("NARA exhibit photograph of Harry Gold, close.",
 "It was Harry Gold. Searched and questioned in Philadelphia, Gold had insisted he had never been west of the Mississippi. Then, according to the FBI's own account, agents found a Santa Fe street map in his home. He confessed."),
("Jell-O box exhibit.",
 "And Gold remembered the other errand of June 1945: the machinist in Albuquerque and the torn Jell-O box. That led the FBI to David Greenglass."),
("David Greenglass mugshot.",
 "Greenglass confessed and named his brother-in-law, Julius Rosenberg. Julius was arrested in July 1950, his wife Ethel in August. In 1953 both were executed. Ethel's part in the case is still disputed, and Greenglass later admitted that part of his testimony against his sister had been false."),
("Julius Rosenberg arrest photograph.",
 "We will not retell that case here; it deserves its own file. The point for this one is simpler. The chain that ended in Sing Sing began with a confession taken at Harwell, which no court ever examined."),
# --- What it cost
("Card: 'HOW MUCH DID IT MATTER?' · Analysis.",
 "How much did Fuchs actually give Moscow? Here the sources disagree, and we should say how. Fuchs himself told British officials his information had speeded the Soviet bomb by several years, and by one year at least."),
("Card: Bethe quote.",
 "Hans Bethe, his old boss, said Fuchs was the only physicist he knew who had truly changed history."),
("Card: 'A CHECK, NOT A BLUEPRINT'.",
 "But when the Soviet archives opened in the 1990s, historians found that Lavrenti Beria, who ran the Soviet bomb project, distrusted both his spies and his scientists. He used the stolen material as a check on his own people. Most Soviet physicists did not know it existed. On the hydrogen bomb, Bethe concluded that Fuchs's information was too early to be of real use. So: a head start of perhaps a year or two on the first bomb, little on the second. That is the balance of the evidence, not a settled fact."),
("Card: 'CITIZENSHIP REVOKED · 1951'.",
 "There was another cost. Fuchs's arrest wrecked the plans for close Anglo-American atomic cooperation for years. In February 1951 Britain stripped him of his citizenship."),
("Card: 'JUNE 23, 1959 · EAST BERLIN'.",
 "He served nine years, mostly at Wakefield Prison, and was released on June twenty-third, 1959. He flew straight to East Germany. He married a friend from his student days, became deputy director of a nuclear research institute near Dresden, and collected the state's honours."),
("Fuchs's grave, Friedrichsfelde, Berlin.",
 "Klaus Fuchs died in East Berlin on January twenty-eighth, 1988, and was buried with honours. He never returned to Britain."),
# --- Verdict
("Card: 'THE VERDICT OF THE FILE'.",
 "So what does the file say? It says the codebreakers found him, but could not convict him. It says MI5 had a warning in 1934 that it had reason to discount and never revisited. And it says the case was made, in the end, by a patient man asking a lonely man the same questions until he answered."),
("Card: 'STILL CLOSED'.",
 "Some of the British files on Fuchs were released in 2003. Others, on the atomic project itself, are still closed. Until they open, the exact terms of that conversation at Harwell remain a matter of judgement, not record."),
("Los Alamos badge photograph, slow pull out.",
 "He gave away the most dangerous secret of his age because he believed no single country should own it. And he was caught, not by the secret the West had stolen back, but by his own need to explain himself."),
("Card: sign-off.",
 "This file is closed. New files are declassified every day on The Defector Files."),
]

CHAPTERS = {}
_CH = [("In the winter of 1949", "A spy and no evidence"), ("Klaus Emil Julius Fuchs was born", "The red fox"),
       ("Here is the first question", "The 1934 warning"), ("At the end of 1943", "Raymond"),
       ("In August 1944", "Los Alamos"), ("In the summer of 1946", "Harwell"),
       ("The answer was already", "Venona"), ("MI5 sent its best", "The interviews"),
       ("On February second, 1950", "Ninety minutes"), ("But the Americans wanted", "The chain"),
       ("How much did Fuchs", "What it cost"), ("So what does the file say", "The verdict of the file")]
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
