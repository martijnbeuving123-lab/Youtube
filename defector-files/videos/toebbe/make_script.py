"""Source of truth for the Toebbe script: writes beats.json, script.md and chapters.json (run from anywhere)."""
import json, os

D = os.path.dirname(os.path.abspath(__file__))

HEAD = """# Script — Jonathan and Diana Toebbe, the submarine secrets in a sandwich (The Defector Files)

**Angle (originality rule 1):** the usual telling is the quirky "peanut butter sandwich spy". This
file argues the case was decided before the sandwich existed: Jonathan Toebbe guarded himself
against everyone except the one party he could not choose, the buyer. His tradecraft (encryption,
a privacy coin, no meetings, dead drops, a demand for a signal) protected him from being identified
by anyone outside the deal, but the country he wrote to handed his letter to the FBI, and from
December 2020 every step he took was inside the FBI's own operation: the buyer chose the drop
sites, set the signal and paid the money. The second hinge: the lookout received a longer sentence
than the engineer, and the record says why (the plea deals the judge threw out, the letters from
jail).

**Analysis passages (rule 2):** beats 06-07 (what Restricted Data is and why a reactor design
matters), 15-16 (why a country would hand him over: inference, flagged; Brazil reported, not
confirmed), 21 (what a signal proves), 31-34 (careful in every way but one), 43 (the money never
found, open point), 47-48 (why the judge rejected the deals), 52-55 (the lookout's longer sentence),
57-59 (the verdict of the file).

**Opening (rule 3):** a correspondence opening: two pseudonyms, "Alice" and "Bob", exchanging
encrypted emails, read like a transcript; the twist is that Bob was an FBI agent from the first
reply. Not the cost-first ledger of Ames, the roll-call of Walker, the code-name label of Mata Hari,
the sworn-statement pair of the Rosenbergs, the headline-first opening of Bentley, the evidence
problem of Fuchs, the assignment contradiction of Hanssen, the object of Abel, the scene behind
glass of Duquesne or the date lead of the Rosenberg pilot.

**Experiment (week of 3-9 Dec):** long title formula = number + twist; Short hook style =
question hook (see metadata.md and shorts/hooks.txt).

**Recent-case rules (README):** both convicted on their own guilty pleas; only what the DOJ, the
court papers and the judge established, as reported; the children and the babysitter are not
named; the foreign country is not officially named (Brazil is press reporting, said as such).

## Hooks (yt-script hookscore.py; the scorer rewards "you", which this channel avoids)
See hooks.txt for scores. Kept: the top scorer's turn ("the buyer was the FBI"), delivered after
the Alice-and-Bob exchange so the opening keeps its own structure.

## Script
"""

B = [
# --- cold open: Alice and Bob
("Card: email transcript — 'ALICE: Face to face meetings are very risky for me.' / 'BOB: We will set a signal from our main building observable from the street.'",
 "Two people who have never met are writing to each other in encrypted email. One signs as Alice. The other is Bob. Alice will not meet face to face. Face to face meetings, Alice writes, are very risky. Bob promises a sign that Alice can see from the street."),
("Card: 'ALICE · A NAVY NUCLEAR ENGINEER' / 'BOB · ?'.",
 "Alice is a man. He is a nuclear engineer who works for the United States Navy, and he is selling the design secrets of the reactors that drive America's newest attack submarines. He thinks Bob speaks for a foreign government."),
("Card: 'BOB · AN FBI UNDERCOVER AGENT'.",
 "Bob is an undercover agent of the Federal Bureau of Investigation. He has been the buyer from his very first reply. Every payment, every drop site, every signal in this story was arranged by the people the seller was hiding from."),
("Virginia-class submarine USS North Dakota at sea (US Navy), slow push.",
 "The engineer's name was Jonathan Toebbe. With his wife Diana keeping watch, he left the Navy's secrets in the countryside on memory cards: once in a sealed bandage wrapper, once in a packet of chewing gum, and once inside half a peanut butter sandwich."),
("Card: 'THE BUYER WAS THE FBI' with the question 'HOW DID IT GO WRONG SO EARLY?'.",
 "The sandwich made the headlines. But this file argues the case was settled long before the sandwich: on the day he chose his buyer. And it ends with a puzzle that the court itself had to answer. Why did the lookout receive a longer sentence than the engineer? Hold on to that."),
("Card: title — THE DEFECTOR FILES.",
 "This is The Defector Files."),
# --- Act 1: the engineer
("Aerial view of Annapolis, Maryland (Highsmith, LoC).",
 "Jonathan and Diana Toebbe lived in Annapolis, Maryland, the small capital on the Chesapeake Bay that is home to the United States Naval Academy. They moved there in 2012. He was in his thirties; she taught humanities at a private school in the town. They had two children."),
("Card: 'NAVAL REACTORS · TOP SECRET CLEARANCE'.",
 "The same year he joined the Navy, as a nuclear engineering officer. By the Navy's own account he served about five years on active duty, mostly with the Naval Nuclear Propulsion Program in Arlington, Virginia. Later he worked there as a civilian. The program is better known by its short name: Naval Reactors. He held a Top Secret clearance."),
("Admiral Hyman Rickover, 1958 (LoC).",
 "Naval Reactors is the office founded by Admiral Hyman Rickover, who put the first reactor into a submarine in the nineteen fifties. It designs, builds and oversees every reactor in the Navy's nuclear fleet. It is famously strict about who sees what."),
("Card: ANALYSIS · 'RESTRICTED DATA · BORN SECRET'.",
 "Here is what that means for this case. Under the Atomic Energy Act, information about the design of nuclear reactors and weapons is called Restricted Data. Most secrets become classified when someone stamps them. Restricted Data is, in the lawyers' phrase, born secret. It is secret from the moment it exists."),
("Card: diagram — 'WHY A REACTOR DESIGN MATTERS': quiet, endurance, speed.",
 "And why does a reactor design matter so much? A nuclear submarine's reactor decides how fast it can run, how long it can stay hidden, and, above all, how quiet it is. A submarine that can be heard can be hunted. The reactor in the Virginia class is designed to run for the whole life of the boat without refueling. That is the knowledge Toebbe had access to."),
("USS Vermont (SSN-792) on the Thames River, Groton, 2020 (US Navy).",
 "The Virginia class is the Navy's newest family of attack submarines. The first was commissioned in 2004. They hunt other submarines and ships, gather intelligence close to foreign coasts, and carry cruise missiles. The design of their reactors is among the most closely guarded engineering in the country."),
# --- the letter
("Card: 'APRIL 1, 2020'.",
 "On April first, 2020, in the first weeks of the pandemic, Jonathan Toebbe mailed a package to a foreign government. The court papers do not name the country. They call it Country One."),
("Card: letter — 'I believe this information will be of great value to your nation. This is not a hoax.'",
 "Inside were Navy documents, a sample of the Restricted Data he had to sell, and a letter with instructions for setting up a secret relationship. As quoted in the reporting on the charging papers, the letter apologized for its poor translation, asked to be forwarded to the country's military intelligence, and ended: I believe this information will be of great value to your nation. This is not a hoax."),
("Card: 'WHAT HE OFFERED' — operations manuals, performance reports, technical files.",
 "He offered more of the same: documents marked confidential, operations manuals, performance reports and technical files on digital media. The return address, reportedly, was in Pittsburgh. He was not asking for a meeting. He was asking for a buyer."),
("Card: 'DECEMBER 2020 · THE PACKAGE CHANGES HANDS'.",
 "The package arrived. And the people who opened it did the one thing his plan had no answer for. They gave it to the Americans. In December 2020 it reached the FBI through the bureau's legal attaché, the agent posted at the American embassy in that country."),
("Card: ANALYSIS · 'WHY HAND HIM OVER?' — inference.",
 "Why would a government turn down nuclear submarine secrets? The record does not say, so this part is inference. A country that buys stolen American reactor data risks its whole relationship with Washington. And a letter like his could be a trap, set by the Americans themselves to test it. Either way, refusing cost nothing. Passing it on bought goodwill."),
("Card: 'COUNTRY ONE = BRAZIL? · REPORTED, NOT CONFIRMED'.",
 "Which country was it? In March 2022 The New York Times reported that it was Brazil, which was building its first nuclear-powered submarine. Neither the American nor the Brazilian government has confirmed that. The file records it as reporting, not as fact."),
# --- Bob
("FBI headquarters, Washington (Highsmith, LoC).",
 "From here on, Jonathan Toebbe is no longer dealing with a foreign government. He is dealing with the FBI, working with the Naval Criminal Investigative Service. On December twentieth, 2020, an undercover agent wrote to him by encrypted email, posing as a representative of Country One."),
("Card: 'ALICE · BOB'.",
 "He signed his messages Alice. In the reporting on the case, the agent appears as Bob. Those are the two names cryptographers use for the sender and the receiver in every textbook example. An engineer would know them. It was a small joke, and it was the only one in the file."),
("Card: '$100,000 IN MONERO · NO MEETINGS'.",
 "Alice set terms. No meetings. Payment in cryptocurrency, specifically Monero, a coin built to hide who pays whom. He asked for one hundred thousand dollars for the first delivery. Some reports say he later put a price of five million on everything he had."),
("Card: ANALYSIS · 'WHY LET IT RUN?'.",
 "Why did the FBI not simply arrest him in December? The file does not give the bureau's reasoning, so this is inference. At that point the agents had a package and a letter. A letter is an offer. To prove the crime, they needed the seller to show himself, to hand over the data, and to take the money. Every step that followed gave them one more piece of evidence, and he supplied each one himself."),
# --- the signal
("Card: 'A FLAG ON THE ROOF?'.",
 "But he was not sure Bob was real. So he asked for proof. According to the charging papers, he wanted a signal at the country's embassy in Washington, suggested the Memorial Day weekend of 2021, and asked whether a flag could be flown on the roof. Bob replied: We will set a signal from our main building observable from the street."),
("Card: signal; FBI headquarters, Washington (LoC), slow pan.",
 "The FBI says it then carried out an operation that placed a signal at a location associated with Country One. The papers do not say how. Some reporting reads it as a sign that the country itself was helping the Americans. That is an inference, not a fact from the file. Toebbe saw the signal and wrote that he was ready."),
("Card: ANALYSIS · 'WHAT A SIGNAL PROVES'.",
 "Look at what the signal actually proved. It proved that someone could put a sign at an embassy. It did not prove who. The test he designed could be passed by any organization with the reach of the people he feared most. Hold on to that, because the same pattern repeats at every step that follows."),
# --- half a sandwich
("Card: '$10,000 · GOOD FAITH'.",
 "The FBI sent ten thousand dollars in cryptocurrency as a payment of good faith. Then Bob proposed a dead drop: a hiding place where one side leaves the goods and the other collects them later, so the two never meet. Bob chose the place."),
("Farmstead near Shenandoah Junction, Jefferson County, West Virginia (Highsmith, LoC).",
 "On June twenty-sixth, 2021, Jonathan and Diana Toebbe drove from Annapolis to Jefferson County, West Virginia, a rural county in the state's eastern panhandle, about two hours away. FBI agents were watching."),
("Card: 'HALF A PEANUT BUTTER SANDWICH · 16 GB'.",
 "With Diana acting as lookout, Jonathan placed his delivery at the agreed spot. It was a blue sixteen gigabyte SanDisk memory card, hidden inside half a peanut butter sandwich, in a plastic bag. The agents collected it after the couple left."),
("Card: '$20,000 → THE KEY'.",
 "The card was encrypted. So the FBI paid again: twenty thousand dollars in cryptocurrency. Toebbe sent the decryption key. When the bureau opened the files, it found what he had promised: Restricted Data on the reactors of Virginia-class submarines."),
("Virginia-class submarine under construction (US Navy).",
 "According to the Justice Department, what he sold included militarily sensitive design elements, operating parameters and performance characteristics of the Virginia class reactors. The government has never published a damage assessment. As far as the record shows, the only buyer who ever saw the cards was the FBI."),
# --- a band-aid and a packet of gum
("Card: 'JULY 31, 2021 · A BABYSITTER'.",
 "Five weeks later, on July thirty-first, Diana Toebbe arranged a babysitter for the day. The couple drove north, into south-central Pennsylvania, to a second dead drop the FBI had chosen."),
("Fields in Franklin Township, Pennsylvania (Highsmith, LoC).",
 "This time the memory card held thirty-two gigabytes. It was sealed inside a Band-Aid wrapper, with a bandage still inside, in a clear zip-lock bag. Again Diana kept watch. Again the FBI collected the package and paid."),
("Card: 'AUGUST 28, 2021 · A PACKET OF CHEWING GUM'.",
 "On August twenty-eighth he made a third drop, in eastern Virginia: another card, this time in a chewing gum package. By the end of August, the FBI had paid him one hundred thousand dollars in Monero. Diana, according to the indictment, was present at three of the four drops."),
("Card: quote — 'Thank you for your partnership as well my friend.'",
 "The emails grew warmer. He thanked Bob for his partnership, my friend, and wrote that he hoped one day to meet him and share a drink. He was writing to an FBI agent."),
# --- careful in every way but one
("Card: ANALYSIS · 'CAREFUL IN EVERY WAY BUT ONE'.",
 "Now step back and look at the whole operation. In many ways Jonathan Toebbe was careful. He used encrypted email. He was paid in a privacy coin. He refused every meeting. He hid his deliveries in harmless rubbish. He even demanded proof that his buyer was real."),
("Card: diagram — 'WHO CONTROLLED WHAT': seller vs buyer columns.",
 "But every one of those precautions guarded against the same danger: being identified by someone outside the deal. None of them guarded against the deal itself. The buyer chose the drop sites, so the buyer could watch them. The buyer set the signal. The buyer decided the pace and the money. And from December 2020, the buyer was the FBI."),
("Card: quote — experts: letting the contact choose the drop sites was a major mistake.",
 "After the arrest, experts quoted in the press said much the same. Letting the other side choose the locations was a basic mistake. Michael Atkinson, a former Inspector General of the Intelligence Community, said it was surprising that someone who knew submarine warfare would follow instructions on where to leave the cards."),
("Card: ANALYSIS · 'AN ENGINEER, NOT A SPY'.",
 "Here is the interpretation, and it is only that. Toebbe treated espionage as an engineering problem: secure the channel, encrypt the payload, hide the payment. But the weak point in a spy deal is not the channel. It is trust. The professionals he imagined he was dealing with would have told him that the most dangerous person in any sale of secrets is the buyer you have never met."),
# --- the last drop
("Shenandoah River at Harpers Ferry, Jefferson County (Highsmith, LoC).",
 "By October the FBI had what it needed. On October ninth, 2021, the couple drove back to Jefferson County, West Virginia, to a second site there. Jonathan placed another memory card at the drop."),
("Card: 'OCTOBER 9, 2021 · ARRESTED'.",
 "Agents of the FBI and the Naval Criminal Investigative Service arrested them both on the spot. The next day the Justice Department announced the charges: conspiracy to communicate Restricted Data, and communicating it, in violation of the Atomic Energy Act."),
("Card: 'NOT THE KGB · NOT A PROFESSIONAL SERVICE'.",
 "It was a case unlike most in these files. There was no foreign intelligence service, no handler in a park, no ideology anyone could find. There was a married couple from Annapolis, a car, a memory card and a buyer that did not exist. There is no foreign archive to open one day, no defector's memoir from the other side. Almost everything known about this case comes from the government that caught them."),
# --- the house in Annapolis
("Spa Creek, Annapolis (Highsmith, LoC).",
 "Agents searched the family's house in Annapolis. According to prosecutors, they found a trash bag of shredded documents, eleven thousand three hundred dollars in cash, latex gloves, the children's valid passports, and what prosecutors called a go-bag, with a USB drive inside."),
("Card: 'A GO-BAG · CONTESTED MEANING'.",
 "Prosecutors argued the couple were ready to run. They pointed to text messages from 2019 and 2020 in which Diana told her husband she wanted to leave the country. In one, as quoted in court, she wrote that she could not believe the two of them would not be welcomed and rewarded by a foreign government."),
("Card: ANALYSIS · 'THE DEFENSE'S READING'.",
 "Her lawyers gave another reading. The messages, they said, came more than a year before the package was mailed, and expressed political anger at the direction of the country under the Trump administration, not a plan to sell secrets. The judge kept her in jail as a flight risk. Both readings are in the record; the file does not choose between them."),
("Card: '$100,000 · NOT FOUND'.",
 "One thing the search did not find was the money. At the time, the government said it had not been able to locate the one hundred thousand dollars in cryptocurrency, and it had not recovered all of the documents he had taken. Under his plea he agreed to return the payments. What became of the rest is not in the public record."),
# --- the deal the judge refused
("Card: 'FEBRUARY 2022 · GUILTY'.",
 "In February 2022, both pleaded guilty to one count of conspiracy to communicate Restricted Data. Jonathan's deal set his sentence between about twelve and a half and seventeen and a half years. Diana's capped hers at three years."),
("William J. Houston, later Admiral and Director of Naval Reactors (US Navy).",
 "Then came the Navy's voice. Vice Admiral William Houston, then commander of the Navy's submarine forces, and since 2024 the director of Naval Reactors, gave the court a victim impact statement. The judge, Gina Groh of the Northern District of West Virginia, said later that it had weighed heavily with her."),
("Card: 'AUGUST 16, 2022 · REJECTED'.",
 "On August sixteenth, 2022, Judge Groh did something judges rarely do. She rejected both plea agreements. The sentences, she said, were strikingly deficient for crimes this serious, committed, in her words, for selfish and greedy reasons."),
("Card: ANALYSIS · 'A BINDING DEAL · ALL OR NOTHING'.",
 "Why could she not simply add a few years? Because these were binding agreements: if the judge accepted them, she was bound to the agreed range. Her only choice was to throw out the deals entirely. Both pleas were withdrawn and a trial date was set for January 2023."),
("Card: 'SEPTEMBER 2022 · GUILTY AGAIN'.",
 "There was no trial. In September 2022 both pleaded guilty again, this time under agreements that left the sentence to the judge."),
# --- two sentences
("Martinsburg, West Virginia (Highsmith, LoC).",
 "On November ninth, 2022, in the federal courthouse in Martinsburg, West Virginia, the couple came back for sentencing. The judge said the case read like a crime novel or a movie script."),
("Card: '232 MONTHS · 19 YEARS 4 MONTHS · $45,700'.",
 "Jonathan Toebbe spoke about the stress of his job and his struggle with alcohol. The judge did not accept that as an explanation, but she found him remorseful. She sentenced him to two hundred and thirty-two months, more than nineteen years in federal prison, and fined him forty-five thousand seven hundred dollars."),
("Card: '262 MONTHS · 21 YEARS 10 MONTHS · $50,000'.",
 "Then Diana. Prosecutors and her own lawyers had both asked for the low end, about three years. Judge Groh sentenced her to two hundred and sixty-two months: twenty-one years and ten months, and a fifty thousand dollar fine. The lookout received more time than the engineer."),
("Card: 'THE LETTERS FROM JAIL'.",
 "Here is the answer the court gave. In jail, Diana had written letters to her husband. They were intercepted before they reached him and read aloud in court. The judge called them obstruction of justice, an attempt to get Jonathan to lie about her part. She found that Diana denied her role and had not accepted responsibility."),
("Card: quote — 'Your client put this country in great danger.'",
 "To Diana's lawyer, the judge said, as reported: Your client put this country in great danger. In October 2023, the federal appeals court in Richmond dismissed Diana's appeal, because in her plea she had given up the right to appeal her sentence."),
("Card: ANALYSIS · 'WHY THE LOOKOUT GOT MORE'.",
 "So why did the lookout receive more? Not, on the record, because the court decided she was the real spy. The engineer took the secrets; the lookout kept watch. The difference came from what happened after the arrest. He admitted his part and was found remorseful. She, in the judge's finding, denied hers and tried to shape his testimony. In this courtroom the deciding question was not only what they did, but what they did once they were caught."),
("Card: ANALYSIS · 'CONTESTED · A FAIR SENTENCE?'.",
 "That is not the end of the argument. Some commentators asked why a lookout should serve longer than the man who stole the data. The appeals court did not rule on that, because of her waiver, though it saw no sign the sentence was out of proportion. A later motion against the sentence has been filed in the district court; its outcome was not public when this file was made."),
# --- verdict
("Card: 'THE VERDICT OF THE FILE'.",
 "So what does the file say? It says Jonathan Toebbe built a careful machine for selling secrets and then handed its controls to a stranger. The stranger was the country he wrote to. When that country passed his letter on, the stranger became the FBI, and everything after that was theater staged for one man."),
("Card: diagram — 'WHO CONTROLLED WHAT' with every buyer column marked FBI.",
 "It also says something about the system he worked inside. Naval Reactors did not catch him; its secrets were walked out, as the documents he offered suggest, a little at a time. He was caught because the buyer he chose would not buy. The next seller may choose better. That is the warning in this file."),
("USS Delaware (SSN-791) at sea, 2019 (US Navy), slow pull out.",
 "Jonathan Toebbe is serving his sentence in federal prison; so is Diana. As far as the public record shows, no Virginia-class reactor secret from their memory cards ever reached a foreign government. The submarines he helped to build are still at sea."),
("Card: sign-off.",
 "This file is closed. New files are declassified every day on The Defector Files."),
]

CHAPTERS = {}
_CH = [("Two people who have never met", "Alice and Bob"), ("Jonathan and Diana Toebbe lived", "The engineer"),
       ("On April first, 2020", "The letter"), ("The package arrived", "The package changes hands"),
       ("From here on", "Bob"), ("But he was not sure Bob was real", "The signal"),
       ("The FBI sent ten thousand", "Half a sandwich"), ("Five weeks later", "A Band-Aid and a packet of gum"),
       ("Now step back", "Careful in every way but one"), ("By October the FBI", "The last drop"),
       ("Agents searched the family's house", "The house in Annapolis"), ("In February 2022, both pleaded", "The deal the judge refused"),
       ("On November ninth, 2022", "Two sentences"), ("So what does the file say", "The verdict of the file")]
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
