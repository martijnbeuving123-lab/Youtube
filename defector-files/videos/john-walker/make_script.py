"""Source of truth for the John Walker script: writes beats.json, script.md and chapters.json (run from anywhere)."""
import json, os

D = os.path.dirname(os.path.abspath(__file__))

HEAD = """# Script — John Walker, the family spy ring the Navy never noticed (The Defector Files)

**Angle (originality rule 1):** the usual telling is "the Navy's worst traitor and his family of
spies". This file argues the family is not the color in the story but its mechanism, twice over:
Walker could only keep selling the Navy's cipher keys after 1976 by recruiting the people closest
to him, and those same people (the ex-wife who had known since 1968, the daughter who refused)
were the only working alarm the system ever had. The Navy's own security, built on trusting the
cleared custodian of the keys, noticed nothing in seventeen years; even an anonymous letter from
inside the ring in 1984 did not break it. The break came from home.

**Analysis passages (rule 2):** beats 15 (what a key list unlocks), 17 (the Pueblo question,
contested), 25 (what Whitworth's complaint reveals), 33-36 (why the Navy never noticed), 39 (a
ring cracking from inside), 44 (who caught Walker: the family or a mole in the KGB, contested),
57-58 (what it cost: estimates and the money, contested), 59-60 (the verdict of the file).

**Opening (rule 3):** a roll-call opening — four roles read out like a family portrait ("a
chief warrant officer, his best friend, his older brother, his son"), then the twist that the
alarm came from his ex-wife and daughter. Not the cost-first ledger of Ames, the evidence problem
of Fuchs, the assignment contradiction of Hanssen, the object of Abel, the scene behind glass of
Duquesne or the date lead of the Rosenberg pilot.

**Experiment (week of 3-9 Dec):** long title formula = number + twist; Short hook style =
question hook (see metadata.md and shorts/short1.json).

## Hooks (yt-script hookscore.py; the scorer rewards "you", which this channel avoids)
See hooks.txt for scores. Kept: the top scorer's turn ("the Navy never noticed. His family did."),
delivered after the roll call so the opening keeps its own structure.

## Script
"""

B = [
# --- cold open: roll call
("Card: roll call — 'A CHIEF WARRANT OFFICER · HIS BEST FRIEND · HIS OLDER BROTHER · HIS SON'.",
 "A chief warrant officer of the United States Navy. His best friend from the Navy. His older brother. His son. Four men, one spy ring, and seventeen years of the Navy's secrets sold to the Soviet Union."),
("Card: 'THE ALARM CAME FROM HOME'.",
 "For all those years the Navy never noticed. His family did. What ended it was not a mole hunter or a codebreaker. It was a phone call to the FBI from the ringleader's former wife, and the person who confirmed it was his daughter."),
("John Walker's US passport photo (FBI), slow push.",
 "His name was John Anthony Walker Junior. In 1987 The New York Times wrote that his operation is sometimes described as the most damaging Soviet spy ring in history."),
("Card: 'NOT A BATTLE PLAN · THE KEYS'.",
 "What he sold was not a battle plan. It was the keys: the settings that told the Navy's cipher machines how to lock and unlock its messages. With the keys, a locked message is an open one."),
("Walker's Navy ID card, passport and driver's license (FBI), slow pan.",
 "So this file asks two questions. How does a family become a spy ring? And how did a Navy that built its whole communications system on secret keys miss the man holding them, for seventeen years? Hold on to the second one."),
("Card: title — THE DEFECTOR FILES.",
 "This is The Defector Files."),
# --- Act 1: the radioman
("Scranton, Pennsylvania (archive).",
 "John Anthony Walker Junior was born in Washington, D.C., on July twenty-eighth, 1937, and grew up in Scranton, Pennsylvania. By the published accounts, it was a hard home: his father drank heavily and was violent."),
("Card: 'TWO TIRES · FOUR QUARTS OF OIL · THREE DOLLARS'.",
 "As a teenager he dropped out of high school and, with a friend, carried out a string of burglaries. One naval history lists the loot: two tires, four quarts of oil, six cans of cleaner and three dollars in cash. He was offered a choice: jail, or the military. He chose the Navy."),
("Card: 'RADIOMAN · CHIEF PETTY OFFICER IN EIGHT YEARS'.",
 "He trained as a radioman, and he was good at it. Within eight years he was a chief petty officer. Stationed in Boston, he met and married Barbara Crowley. They had four children: three daughters and a son."),
("Ballistic missile submarine (archive).",
 "While he served on the ballistic missile submarine USS Andrew Jackson, based in Charleston, South Carolina, he opened a bar on the side. It did not make money, and it put him in debt."),
("USS Simon Bolivar (SSBN-641) (US Navy).",
 "In 1965 he moved to a newer missile submarine, the Simon Bolivar, with a top secret cryptographic clearance and work in the boat's communications spaces."),
("Map: Norfolk, Washington, Charleston.",
 "In March 1967 he was promoted to warrant officer. In April he was posted to Norfolk, Virginia, as a communications watch officer at the headquarters of the Atlantic Fleet's submarine force. One naval account describes the job as running the entire communications center for the submarine force."),
# --- Act 2: the walk-in
("Soviet embassy building, 16th Street, Washington (archive); then card 'A CIPHER CARD · SEVERAL THOUSAND DOLLARS'.",
 "Late in 1967, with the debts still there, he went to Washington and walked into the Soviet embassy. He brought a top secret document, a radio cipher card, and sold it for several thousand dollars. Then he negotiated a salary: five hundred to a thousand dollars a week."),
("Antennas on the Soviet embassy roof, Washington, 1975 (archive).",
 "A KGB officer at the embassy, Boris Solomatin, played a key role in handling him, and later talked about the case to the journalist Pete Earley. In the trade, a man like Walker is called a walk-in: a volunteer who comes to the door by himself, already holding the access."),
("Card: 'ANALYSIS · WHAT A KEY LIST UNLOCKS' with machine-and-key diagram.",
 "Here is why a sheet of paper mattered so much. Navy messages went out through cipher machines. The machine is the lock. The key list, changed on a fixed schedule, is the combination. An enemy who records the traffic but lacks the keys has noise. An enemy with the keys, and the design of the machine, can read it. Walker could supply the keys, month after month. Everything else in this case follows from that."),
("Card: 'JANUARY 1968 · USS PUEBLO'.",
 "In January 1968, not long after Walker's first visit to the embassy, North Korea seized an American intelligence ship, the USS Pueblo, with its cipher equipment on board."),
("Card: 'ANALYSIS · COINCIDENCE? · CONTESTED'.",
 "Was that a coincidence? Some say no. The intelligence historian H. Keith Melton has said the Soviets arranged the seizure to get the machines that Walker's key cards fitted. Romanian archive documents published in 2012 point the other way: North Korea acted alone, and the seizure strained its relations with its own allies. The file cannot settle that. It can settle Walker's own excuse. He later claimed the codes he sold were already compromised by the Pueblo. But the Pueblo was taken after he had walked into the embassy."),
("Card: 'SPRING 1968 · THE DESK'.",
 "In the spring of 1968, his wife Barbara found things in his desk at home that made her suspect what he was doing. She did not go to the authorities. Hold on to that. It will be sixteen years before she does. The money, meanwhile, paid off his debts and moved the family into better neighborhoods."),
# --- the friend
("Map: San Diego.",
 "In September 1969 the Navy made Walker deputy director of its radioman schools at the Naval Training Center in San Diego. The man selling the keys was now helping to train the people who would handle them."),
("Jerry Whitworth, Navy portrait (US Navy).",
 "There he befriended Jerry Whitworth, a radioman teaching at the satellite communications school. Whitworth was born in 1939 in rural Oklahoma and raised by his grandparents. A teacher who knew him as a boy said he seemed to struggle to find a place to belong."),
("Card: 'DIRTY OLD MAN · A SAILBOAT'.",
 "Walker took him sailing on weekends, on a boat bought with Soviet money. He had named it Dirty Old Man."),
("Supply ship of the Niagara Falls class (US Navy).",
 "In December 1971 Walker went back to sea as communications officer of the supply ship USS Niagara Falls. Then a staff posting cut him off from the material Moscow wanted. He needed someone still inside."),
("Card: '1973 · \"IT GOES TO ISRAEL\"'.",
 "In 1973 Whitworth agreed to help. Walker told him the material was going to Israel, an American ally. Later Whitworth learned it was going to the Soviet Union. He kept supplying it anyway, for ten more years."),
("Map: Whitworth's postings — San Diego, Diego Garcia, Alameda, Stockton.",
 "And his access only grew. Diego Garcia, the communications hub in the Indian Ocean. The carrier Constellation. The Niagara Falls, this time as the man in charge of its classified material. Finally the carrier Enterprise, supervising cryptographic technicians, until he retired in 1983. On Diego Garcia the Navy gave him the Navy Achievement Medal for his work in charge of satellite communications. He was spying the whole time."),
("Card: 'ANALYSIS · THE PRICE, NOT THE BUYER'.",
 "By the record's account, Whitworth came to feel that Walker was being cheated, paid a few thousand dollars a month for material that would have cost the Soviets tens of millions to get any other way. That is the most revealing line in his file. On that account, what troubled him was the price, not the buyer. That is an interpretation, but it is hard to read it another way."),
# --- the family business
("Card: '1976 · OUT OF THE NAVY · DIVORCED'.",
 "In 1976 Walker left the Navy. By one account he retired because he believed some of his superiors were too keen on looking into lapses in his records. The same year, he and Barbara divorced."),
("Card: 'WALKER · PRIVATE INVESTIGATOR · NORFOLK'.",
 "He became a private investigator in Norfolk, and he kept spying. Without a clearance of his own, he needed people who had one. He began to look closer to home."),
("Card: 'HIS DAUGHTER SAID NO'.",
 "He tried his youngest daughter, Laura, who had enlisted in the Army. She refused, and her Army career ended soon afterward. Hold on to that conversation, too."),
("Card: 'ARTHUR · RETIRED LIEUTENANT COMMANDER'.",
 "He tried his older brother. Arthur Walker was a retired Navy lieutenant commander working for a defense contractor, and he had serious money problems. John offered him a large sum for one easy document, a ploy, he later said, he had learned from the KGB: pay big for something small, then keep the man hungry for more. Arthur passed on manuals and told himself they could do no serious harm."),
("Card: 'MICHAEL · SEAMAN'.",
 "And he tried his son. Michael had drifted through his teenage years and dropped out of high school. Walker took custody of him, put him to work at the detective agency, pushed him to finish school, and then to enlist in the Navy."),
("USS Nimitz (CVN-68) (US Navy), slow pan.",
 "Michael Walker, born in 1962, was a seaman on active duty from 1982. He was assigned to the nuclear aircraft carrier USS Nimitz, and from there he copied classified documents for his father."),
("Card: diagram — the ring: father, friend, brother, son.",
 "By 1984 the ring was a family business. The father as the broker. The old friend. The brother. The son. Two generations, one buyer."),
# --- why the Navy never noticed
("Card: 'ANALYSIS · WHY THE NAVY NEVER NOTICED'.",
 "Now the second question. Why did the Navy not see it? The answers in the record are not exotic. The system rested on trust in the cleared individual. On his ship, Walker was the officer responsible for the key material. The person most likely to notice something wrong with the keys was the person taking them."),
("Card: 'A COPY LEAVES NO HOLE'.",
 "And a copy leaves no hole. A key list that has been photographed is back in its place the next morning. Nothing is missing, so nothing is reported. That is an inference, but it is the one later studies of the case draw: a thesis for the Army's staff college called it a set of systemic security weaknesses in the fleet broadcast system, not only one bad man."),
("Card: quote — 'KMART HAS BETTER SECURITY THAN THE NAVY.'",
 "Walker himself was later asked how he had managed to get so much, for so long. His answer, as quoted: Kmart has better security than the Navy."),
("Card: 'THE ONLY WORKING ALARM'.",
 "There is one more answer, and it is the uncomfortable one. From 1968, the one person outside the ring who knew was his wife. For sixteen years, the only working alarm in the system was inside his own house."),
# --- RUS
("Card: telegram — 'RUS · SAN FRANCISCO · MAY 1984'.",
 "In May 1984, the FBI office in San Francisco received an anonymous letter signed RUS. The writer said he had been passing secret cryptographic key lists for years, that there were at least three other people in his ring, and that he wanted immunity."),
("Card: quote — 'IT WOULD BE BEST TO GIVE UP ON THE IDEA...'.",
 "A second letter said the ring had been running for more than twenty years. Then, in August, a last one: he thought it would be best to give up on the idea of aiding in the termination of the espionage ring previously discussed. RUS was Jerry Whitworth. Nobody knew that yet."),
("Card: 'ANALYSIS · CRACKING FROM INSIDE'.",
 "So in 1984 the ring was already cracking from the inside, and in two places at once. The friend was trying to find a way out without giving his name. And the family was about to talk."),
# --- the call
("Card: 'NOVEMBER 1984 · FBI BOSTON'.",
 "Barbara Walker had tried before. Several times, by the record's account, she had called the FBI's Boston office and hung up. In November 1984 she went through with it, and told the FBI that her former husband was a spy for the Soviet Union. She did not know that their son was now part of the ring. She later said that if she had known, she would not have made the call."),
("Card: 'A BITTER EX-WIFE?'.",
 "The Boston office, according to the record, at first took her for an angry former wife trying to get even. But Walker lived in Virginia, so the report went on to the FBI in Norfolk. The counterintelligence squad there read it differently. It might be true."),
("Card: 'THE DAUGHTER CONFIRMS'.",
 "Agents went to the daughter, Laura. She confirmed it: her father was a KGB spy, and he had tried to recruit her while she was in the Army."),
("Card: 'POLYGRAPH · PASSED · PASSED'.",
 "Both women passed polygraph examinations. On that basis, the Foreign Intelligence Surveillance Court authorized electronic surveillance of John Walker. Now the FBI had to catch him with the goods."),
("Card: 'ANALYSIS · WHO CAUGHT WALKER? · CONTESTED'.",
 "There is a second version of how Walker was found. Victor Cherkashin, a former KGB officer, wrote in 2005 that Valery Martynov, a KGB officer in Washington secretly working for the FBI, had heard talk in Moscow about Walker. The FBI's account credits the family. The two need not exclude each other. But in the public record, the documented trigger is a phone call from Barbara Walker."),
# --- Poolesville
("Map: Norfolk to Washington and Montgomery County.",
 "In May 1985 the surveillance picked up signs that Walker would leave town on the weekend of the eighteenth and nineteenth. On Sunday, May nineteenth, he drove north from Norfolk. The FBI followed him, and near Washington agents of the Washington field office joined in."),
("Rural road, Montgomery County, Maryland (archive).",
 "That evening, at about eight thirty, he was in farm country in Montgomery County, Maryland, near the town of Poolesville. In a wooded spot, by a No Hunting sign, he left a package."),
("Card: 'THE BAG · 124 PAGES · USS NIMITZ'.",
 "Agents picked it up after he had gone. Inside were one hundred and twenty-four pages of classified material, by the record's count. They came from the USS Nimitz. That was Michael's ship."),
("Card: 'NO SOVIET PACKAGE'.",
 "Walker went looking for his side of the exchange, the Soviet package with his payment. He could not find it. Late that night he checked into a motel in Rockville, Maryland."),
("Card: '3:30 A.M. · MAY 20, 1985'.",
 "At about three thirty in the morning on May twentieth, the phone in his room rang. It was the front desk: his van had been hit in the parking lot. Walker came out to see."),
("Card: 'GUNS DRAWN AT THE ELEVATOR'.",
 "At the elevator, two FBI agents, Robert Hunter and John Kolouch, confronted him with guns drawn. Walker had a gun too. By Hunter's account, they talked him into dropping it. Hunter later counted it as a first for the FBI: a spy caught in the act of espionage itself."),
# --- the ring falls
("USS Nimitz at Norfolk, 1978 (US Navy), slow pan.",
 "Michael Walker was arrested aboard the Nimitz. Investigators found a footlocker full of copies of classified material. He had to be taken off the ship under guard."),
("Card: 'ARTHUR WALKER · THREE LIFE SENTENCES'.",
 "Arthur Walker was arrested in Norfolk. Told repeatedly that he could stay silent, he kept admitting his part. He was the first of the ring to go to trial. He was convicted in federal court in Norfolk and received three life sentences, plus forty years."),
("Jerry Whitworth, Navy portrait (US Navy), slow push.",
 "Jerry Whitworth was the hardest to find. Barbara had never met him. The FBI pieced him together from the RUS letters, from Walker's letters to the KGB that called a source only D, and from Barbara's memory of a friend named Wentworth, or perhaps Whitworth. He was arrested in California on June third, 1985."),
("Card: 'THE DEAL · 25 YEARS FOR MICHAEL'.",
 "John Walker made a deal. He would plead guilty, accept a life sentence, tell everything he had done, and testify against Whitworth. In return, prosecutors would ask for no more than twenty-five years for his son. Michael received twenty-five years. Barbara Walker was not prosecuted."),
("Card: '365 YEARS · $410,000'.",
 "Whitworth, the friend who had once been told it was all for Israel, received the heaviest sentence of the four: three hundred and sixty-five years in prison, and a fine of four hundred and ten thousand dollars."),
# --- what it cost
("Card: quote — Weinberger, 'access to weapons and sensor data and naval tactics'.",
 "What did Moscow get? The Secretary of Defense, Caspar Weinberger, concluded that the Soviet Union made significant gains in naval warfare. In his words, the Soviets had gained access to weapons and sensor data and naval tactics, terrorist threats, and surface, submarine, and airborne training, readiness and tactics."),
("Card: 'ANALYSIS · ESTIMATES, NOT FINDINGS'.",
 "Other figures are estimates, and the file should say so. One estimate credits the ring with helping the Soviets decipher more than a million naval messages. The CIA's station chief in Saigon, Theodore Shackley, said the enemy usually had forewarning of B-52 strikes. It was uncanny, he said. We never figured it out. Whether Walker was the cause is an inference, not a finding."),
("Card: '$1 MILLION? · $350,000? · CONTESTED'.",
 "Even the money is uncertain. A government study lists Walker among the few American spies believed to have earned more than a million dollars. The New York Times estimated three hundred and fifty thousand. The file does not settle it."),
# --- verdict
("Card: 'THE VERDICT OF THE FILE'.",
 "So what does the file say? It says the Navy's codes were not broken by mathematics. They were handed over by a man the Navy had trusted to keep them, inside a system that had no way to notice a copy."),
("Card: diagram — the ring, with the ex-wife and daughter outside it.",
 "And it says Walker built his ring out of the people closest to him, and that is exactly what undid it. The ex-wife who had known since 1968. The daughter who had said no. A family business comes with a family's witnesses."),
("Walker's US passport photo (FBI), slow pull out.",
 "Arthur Walker died in federal prison at Butner, North Carolina, on July fifth, 2014. John Walker died there six weeks later, on August twenty-eighth, at the age of seventy-seven. Michael Walker was paroled in February 2000. Jerry Whitworth, by the last public record, remains in federal prison."),
("Card: sign-off.",
 "This file is closed. New files are declassified every day on The Defector Files."),
]

CHAPTERS = {}
_CH = [("A chief warrant officer", "Four men"), ("John Anthony Walker Junior was born", "The radioman"),
       ("Late in 1967", "The walk-in"), ("In January 1968", "The Pueblo question"),
       ("In September 1969", "The friend"), ("In 1976 Walker left", "The family business"),
       ("Now the second question", "Why the Navy never noticed"), ("In May 1984, the FBI", "Letters from RUS"),
       ("Barbara Walker had tried", "The call"), ("In May 1985 the surveillance", "Poolesville"),
       ("At about three thirty", "The motel"), ("Michael Walker was arrested", "The ring falls"),
       ("What did Moscow get", "What it cost"), ("So what does the file say", "The verdict of the file")]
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
