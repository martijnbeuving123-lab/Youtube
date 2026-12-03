"""Source of truth for the Abel script: writes beats.json and script.md (run from repo root)."""
import json, os

D = os.path.dirname(os.path.abspath(__file__))

HEAD = """# Script — Rudolf Abel and the hollow nickel (The Defector Files)

**Angle (originality rule 1):** the "master spy" Colonel Abel was a legend built by both
governments. The file shows a highly trained officer who cannot be shown to have delivered a
single secret, who was undone not by FBI detection but by the assistant Moscow chose for him and
a coin that assistant spent by mistake; who was convicted on evidence four Supreme Court justices
said was gathered without a warrant; and whose real value, as his own lawyer argued at
sentencing, turned out to be as something to trade.

**Analysis passages (rule 2):** beats 20-21 (what the record shows he achieved: unknown), 37-38
(why the KGB's tradecraft failed: people, not ciphers), 58-60 (the warrantless search: 5–4),
64-65 (Donovan's trade argument as a strategy; Häyhänen's death, no evidence of murder), 75-77
(master spy or bargaining chip: the verdict of the file, and who made the myth).

**Opening (rule 3):** object-first cold open on the coin itself (no date lead, unlike the Rosenberg
pilot, and no scene behind glass, unlike Duquesne's two-way mirror); the date comes second.

## Hooks (yt-script hookscore.py; the scorer rewards "you", which this channel avoids)
1. A newspaper boy in Brooklyn drops a nickel on the stairs, and it splits in two... — 27
2. The KGB's best-trained spy in America was not caught by the FBI... — 26
3. For nine years a Soviet colonel lived in Brooklyn as a painter. What ended it was a five-cent coin, a bottle, and a door in Paris. — 35
4. The man the newspapers called Colonel Abel was not called Abel, was not born in Russia... — 35
5. His lawyer told the judge not to execute him, because one day America might need something to trade... — 22
Kept: 1 as the scene (beats 01-03), with 3's three objects (beat 04) and 4's twist (beat 05)
inside the first 45 seconds.

## Script
"""

B = [
# --- cold open
("The hollow nickel (FBI photograph), slow push in on the split coin.",
 "It looks like any other five-cent coin. A Jefferson nickel, worn from use, passed from hand to hand across New York for months. But it is too light."),
("Close crop: the hollow half of the nickel.",
 "On a summer day in Brooklyn, a teenage newspaper boy is paid with it, and it feels wrong in his fingers. He drops it. It splits cleanly in two."),
("Card: the cipher, columns of five-digit groups.",
 "Inside is a tiny photograph of numbers. Two hundred and seven groups of five digits, in ten columns. The FBI will spend four years on those numbers, and fail to read a single word."),
("Card: 'A COIN · A BOTTLE · A DOOR IN PARIS'.",
 "The man they lead to has lived in Brooklyn for years as a quiet painter. What finally exposes him is not a code breaker or a wiretap. It is a coin, a bottle, and a door in Paris."),
("FBI composite photograph of 'Rudolf Ivanovich Abel', 1957.",
 "The newspapers will call him Colonel Rudolf Abel, master spy. But he is not called Abel. He was not born in Russia. And there is a question the file has never answered: what did he actually steal?"),
("Card: 'THE DEFECTOR FILES'.",
 "This is The Defector Files."),
# --- Act 1: Newcastle to Moscow
("Card: chapter I · The boy from Newcastle. Archive: Newcastle upon Tyne.",
 "He was born William August Fisher, on July eleventh, 1903, in Benwell, a district of Newcastle upon Tyne, in the north of England. His parents were Russian revolutionaries in exile."),
("Archive: Newcastle upon Tyne, early twentieth century.",
 "His father, Heinrich Fisher, had known Lenin in Saint Petersburg, had been exiled for sedition, and in England helped ship guns to the Baltic coast. The boy grew up speaking English like a Geordie."),
("Archive: shipyards on the Tyne.",
 "He was clever with his hands. He drew, played the piano and the guitar, built his own radio sets, and was apprenticed as a draftsman at the Swan Hunter shipyard in Wallsend."),
("Card: '1921 · THE FISHERS RETURN TO MOSCOW'.",
 "In 1921, after the revolution, the family went back to Moscow. He was eighteen. He would not live in England again, but he would never lose the language. Hold on to that."),
("Archive: Young Vilyam Fisher, 1930s (photograph believed authentic).",
 "In Moscow he became Vilyam Genrikhovich Fisher. He served as a radio operator in the Red Army, and in May 1927 he was recruited by the O.G.P.U., the forerunner of the KGB."),
("Card: timeline 1927–1938: Norway · Turkey · Britain · France.",
 "For the next decade he worked abroad as a radio man for Soviet intelligence, in Norway, Turkey, Britain and France. In 1936 he was brought home to run a school for clandestine radio operators."),
("Card: '1938 · DISMISSED'.",
 "Then the purges reached the service. Foreign-born, with an English accent and a brother-in-law accused of Trotskyism, Fisher was dismissed in 1938. Many of his colleagues were shot. He survived."),
("Archive: Soviet intelligence officers (RIA Novosti), crop.",
 "The war brought him back. He trained radio operators for work behind German lines, and in 1944 took part in a deception in which captured German radios fed Berlin invented news for months."),
("Card: 'ILLEGAL — no embassy, no diplomatic cover, no protection'.",
 "After the war he was chosen for the hardest job in his trade. An illegal. Not a diplomat who could be expelled, but an officer living as a private citizen, with false papers, and no protection at all if caught."),
# --- Act 2: America
("Map: Moscow – Warsaw – Paris – Le Havre – Quebec – New York, 1948.",
 "In October 1948 he left Moscow by train. In Warsaw he threw away his Soviet passport and took an American one, in the name of Andrew Kayotis, a real Lithuanian-born American who had died while visiting the Soviet Union."),
("(cont.) Map: the Atlantic crossing.",
 "As Kayotis he crossed from Le Havre to Quebec on the liner Scythia, and on November seventeenth, 1948, he crossed into the United States."),
("Card: the papers of 'Emil Robert Goldfus'.",
 "Nine days later, another Soviet illegal handed him a new life: the genuine birth certificate of an Emil Robert Goldfus, born in New York in 1902, who had died at fourteen months old. And a thousand dollars."),
("Card: 'CODENAME: MARK'.",
 "His codename was Mark. His first task, according to Soviet accounts, was to revive a network that had carried atomic secrets out of Los Alamos, run by the couriers Morris and Lona Cohen."),
("Card: analysis — 'WHAT DID MARK DELIVER?'",
 "Here the file thins out, and this is an assessment, not a fact from the record. Where he went in 1949 and what he obtained is not documented. It is only believed he travelled to New Mexico."),
("(cont.) Card: analysis — 'WHAT DID MARK DELIVER?'",
 "In 1950 the Rosenberg arrests forced the Cohens to flee to Moscow, and the network he had come to run began to fall apart around him. Moscow awarded him the Order of the Red Banner. What for, the public record does not say."),
("Archive: Brooklyn Heights / Fulton Street area, 1950s.",
 "In late 1953 he settled in Brooklyn. He rented a room on Hicks Street, and a fifth-floor studio in the Ovington building at two fifty-two Fulton Street, close to the federal courthouse."),
("(cont.) Archive: Brooklyn street, 1950s.",
 "He called himself Emil Goldfus, photographer and painter. His irregular hours raised no questions. He became a genuinely good painter, and his friends there were artists, who liked the quiet older man with the odd stories."),
("Archive: Brooklyn street, 1950s (cont.).",
 "One of them, the painter Burton Silverman, remembered a man who admired the old Russian landscape painter Isaak Levitan and disliked abstract art. Years later Silverman would help tell his story."),
("Seized FBI exhibit: cameras and photographic equipment.",
 "In the studio there was other equipment too: shortwave radios, cameras for making microdots, and containers made to look like ordinary objects. A shaving brush. Cufflinks. Bolts and pencils that were hollow."),
("Seized FBI exhibits: hollow cufflinks and hollow coin.",
 "This was the craft he had been trained in. Messages shrunk onto film the size of a pinhead, hidden in objects nobody looks at twice, and left in dead drops for a contact who never needs to meet him."),
("CIA museum object: a hollow 'dead drop' spike.",
 "A dead drop is simply a hiding place: a crack in a wall, a loose brick, a spike pushed into the ground in a park. One person leaves, another collects, and neither is ever seen with the other."),
# --- the assistant
("Card: chapter II · The assistant. 'VIK'.",
 "In October 1952 Moscow sent him an assistant. A thumbtack appeared on a signpost in Central Park, the signal that the man had arrived. His codename was Vik."),
("Card: 'REINO HÄYHÄNEN · alias EUGENE MÄKI'.",
 "His real name was Reino Häyhänen, an Ingrian Finn from near Leningrad, an N.K.V.D. interpreter in the Winter War. He came in on the Queen Mary as Eugene Mäki, an American-born laborer whose life he had spent three years taking over."),
("Card: the nickel's journey, Foster Avenue, Brooklyn, June 22, 1953.",
 "And this is where the nickel comes in. Häyhänen collected it from a drop. Before he opened it, he spent it, apparently on a newspaper or a subway fare. It went into circulation, unopened."),
("(cont.) Hollow nickel, wide.",
 "On June twenty-second, 1953, at thirty-four oh-three Foster Avenue, it reached Jimmy Bozart, a newspaper boy collecting for the Brooklyn Eagle. Through a police officer's daughter and a detective, it reached the FBI."),
("Card: the cipher, five-digit groups, highlight.",
 "The FBI and the code breakers worked on it for four years. They found that the coin itself had been made from two different nickels, one side from 1948, the other from wartime silver alloy. The numbers stayed silent."),
("Diagram card: the VIC cipher, letters to digits, digits scrambled twice.",
 "The cipher was later named Vic, after Häyhänen's codename. It was done with a pencil and paper. Letters became digits on a grid called a straddling checkerboard. Then the digits were scrambled twice, with keys built from a date, a number and the words of a song."),
("(cont.) Diagram card: the VIC cipher.",
 "Code breakers have called it one of the most complex hand ciphers ever found in use. Without the keys, which were in Häyhänen's head, nobody could read it. Hold on to that."),
("Card: 'BEAR MOUNTAIN · $5,000'.",
 "Häyhänen, meanwhile, drank. He fought with his wife, loudly. A report from a Soviet source at the United Nations never reached its drop. Money meant for the network went on alcohol."),
("(cont.) Card: 'BEAR MOUNTAIN · $5,000'.",
 "In the spring of 1955, Fisher and Häyhänen buried five thousand dollars at Bear Mountain State Park, meant for the wife of the jailed atomic spy Morton Sobell. It never reached her. Häyhänen dug it up and kept it."),
("Card: analysis — 'THE WEAK POINT WAS A PERSON'.",
 "This, too, is interpretation. The KGB had given its man in America one of the strongest hand ciphers ever used in the field. And then it paired him with a partner it had every reason not to trust."),
("(cont.) Card: analysis — 'THE WEAK POINT WAS A PERSON'.",
 "The cipher never broke. The person did. In that sense the hollow nickel is the whole case in one object: perfect tradecraft, carried by the wrong hands."),
("Archive: ocean liner at New York.",
 "In 1955 Fisher went home to Moscow for six months of rest, leaving Häyhänen in charge. When he came back, he found drops unchecked, messages months old, and radio signals sent from the same place on the wrong frequencies."),
("Card: '1957 · RECALLED'.",
 "Early in 1957 he asked Moscow to recall his assistant. Moscow did it gently. Häyhänen was told he had been promoted to lieutenant colonel and could take leave at home. He did not believe a word of it."),
("Archive: Paris, the American embassy area.",
 "He sailed for France. On May fourth, 1957, instead of travelling on to Moscow, he walked into the United States Embassy in Paris and said he was a Soviet intelligence officer. He seemed to be drunk."),
("Card: 'A HOLLOW FINNISH COIN'.",
 "The officers there did not believe him, until he produced a hollow Finnish coin with a square of microfilm inside. On May eleventh he was flown to New York and handed to the FBI."),
# --- Act 3: the hunt
("Card: chapter III · The hunt. The deciphered message.",
 "Now the numbers could be read. The message in the nickel turned out to be ordinary: Moscow welcoming its new agent, promising money for his cover, and passing on news. 'The package was delivered to your wife personally. Greetings from the comrades.'"),
("(cont.) Card: the deciphered message.",
 "Four years of work, and the secret was a greeting. But Häyhänen gave the FBI something far more valuable than the key: a description of Mark, and the address of the studio on Fulton Street."),
("Archive: Brooklyn street, Fulton Street area.",
 "Agents set up across the street. On May twenty-eighth they watched a nervous man in the little park opposite, who stood up, walked about, sat down again and left. In mid-June a light came on in the studio at night."),
("FBI composite photograph, crop on the face.",
 "On June fifteenth, Häyhänen was shown a photograph taken with a hidden camera. Yes, he said. That is Mark."),
("Card: 'HOTEL LATHAM · ROOM 839'.",
 "Fisher knew he was being followed. But Moscow's new passport for him, in the name Robert Callan, was still on its way through Canada. He had nowhere to go. He moved into the Hotel Latham in Manhattan, and waited."),
("Seized FBI exhibit: the arrest, June 21, 1957.",
 "At seven in the morning on June twenty-first, 1957, there was a knock on the door of room eight thirty-nine. The FBI agents addressed him as Colonel. Only Häyhänen could have told them his rank."),
("(cont.) Card: 'HOTEL LATHAM · ROOM 839'.",
 "According to the accounts of the arrest, the agents first tried to persuade him to cooperate. He said nothing. Then officers of the Immigration and Naturalization Service, waiting outside, arrested him. Not as a spy. As an illegal alien."),
("Map: New York to McAllen, Texas.",
 "He was flown to an alien detention center in McAllen, Texas, and held for six weeks. There he finally gave a name. Rudolf Ivanovich Abel, Soviet citizen."),
("Soviet commemorative stamp, 1990: 'Rudolf Abel'.",
 "The name belonged to a friend of his, another officer, who had died. Fisher chose it for one reason: when Moscow saw 'Abel' in the American papers, it would know exactly who had been caught. And that he had not talked."),
("Seized FBI exhibits: the hollow nickel and the other containers.",
 "In the hotel room and the studio, the searchers found what he had not been able to destroy. A hollow pencil with microfilm, a hollow block holding a codebook, cipher pads, four thousand dollars, a key to a safe deposit box with fifteen thousand more."),
# --- trial
("Card: chapter IV · The trial. Brooklyn, October 1957.",
 "On August seventh, 1957, he was indicted in Brooklyn on three counts of conspiracy. The first, conspiracy to transmit defense information to the Soviet Union, could carry the death penalty."),
("Archive: James B. Donovan (right) with President Kennedy, 1962.",
 "Several prominent lawyers declined the case. The Brooklyn Bar Association asked James B. Donovan, an insurance lawyer who had been general counsel of the wartime O.S.S.. He said yes."),
("Card: quote — Donovan on Häyhänen.",
 "The government's star witness was Häyhänen. Donovan called him, in court, 'a professional liar, a pathological alcoholic, a bigamist, and a thief.' It did not matter. The jury took about three and a half hours."),
("Card: 'OCTOBER 25, 1957 · GUILTY ON ALL THREE COUNTS'.",
 "On October twenty-fifth, 1957, Abel was found guilty on all three counts. No other member of his network was ever charged. The prosecution never showed the jury a single secret he had passed."),
("Card: 'SGT. ROY RHODES · CODENAME QUEBEC'.",
 "One other witness mattered. Army Sergeant Roy Rhodes had worked in the garage of the American embassy in Moscow, where Soviet intelligence had compromised him. Häyhänen named him, and he testified. He was later convicted by an Army court-martial."),
("Card: analysis — 'THE SEARCH · 5 TO 4'.",
 "Here is the second judgment, and it is the Supreme Court's, not ours. Donovan appealed on one point: the evidence had been seized without a search warrant, after an immigration arrest the FBI had arranged."),
("(cont.) Card: analysis — 'THE SEARCH · 5 TO 4'.",
 "In March 1960, in Abel versus United States, the Court upheld the conviction, five votes to four. Four justices, including Chief Justice Earl Warren, said the arrest had been used to get round the Fourth Amendment."),
("(cont.) Card: analysis — 'THE SEARCH · 5 TO 4'.",
 "The majority, led by Justice Felix Frankfurter, found the two agencies had acted in good faith, and that once he had checked out, the hotel was free to let the FBI search the room. One vote the other way, and the evidence would have been in doubt."),
("Card: 'SENTENCE · 30 YEARS'.",
 "Before that, at sentencing, Donovan had made the argument that would decide the rest of this story. According to his own account, he asked the judge not to impose death."),
("(cont.) Card: 'SENTENCE · 30 YEARS'.",
 "Keep him alive, he said in effect, because one day an American might be captured by the other side, and the United States might want something to exchange. On November fifteenth, 1957, Judge Mortimer Byers gave him thirty years."),
("Archive: Atlanta, prisoner 80016-A (card).",
 "Prisoner eight-zero-zero-one-six-A went to the federal penitentiary in Atlanta. He painted, played chess, learned silk-screen printing, and wrote out logarithm tables for pleasure. Among his friends was Morton Sobell."),
("Card: analysis — 'A STRATEGY, NOT MERCY'.",
 "It is worth seeing what Donovan's argument was. It was not a plea for mercy. It treated his client as an asset of the state, worth more alive. That is an inference from the record, and events would test it within three years."),
("(cont.) Card: analysis — 'A STRATEGY, NOT MERCY'.",
 "And Häyhänen, the man who had brought it all down, did not live to see it. He died in a car crash on the Pennsylvania Turnpike in February 1961. Some writers call it mysterious. There is no evidence in the public record that it was anything else."),
# --- Act 4: the trade
("Card: chapter V · The trade. Archive: U-2 aircraft, 1960.",
 "On May first, 1960, an American U-two spy plane was shot down over Sverdlovsk, deep inside the Soviet Union. The pilot, Francis Gary Powers, came down alive."),
("Archive: U-2 with fictitious NASA markings, May 1960.",
 "Washington first said it was a weather research aircraft, and even painted one with NASA markings for the press. Then Moscow produced the pilot. Donovan's hypothetical American had arrived."),
("Archive: Powers on trial in Moscow, August 1960.",
 "Powers was tried in Moscow in August 1960 and sentenced to ten years. A year later, East German police arrested an American economics student, Frederic Pryor, in Berlin."),
("Archive: the courtroom in Moscow, 1960.",
 "Letters went back and forth, through Abel's wife in East Germany and through Donovan, now acting for the American government as a private citizen. He went to East Berlin himself to negotiate."),
("Map: Berlin, Glienicke Bridge and Checkpoint Charlie.",
 "The deal was two for one. Abel for Powers on the Glienicke Bridge, between Potsdam and West Berlin, and Pryor, released at the same hour at Checkpoint Charlie."),
("Archive: Berlin, October 1961, tanks at Checkpoint Charlie.",
 "Four months before, American and Soviet tanks had faced each other at Checkpoint Charlie. This was the most dangerous place in the Cold War, and the exchange had to be timed to the minute."),
("Archive: Glienicke Bridge.",
 "On the morning of February tenth, 1962, on the bridge, the two men crossed. Powers to the West. Fisher, the man from Newcastle, to the East. Pryor walked free at Checkpoint Charlie."),
("Archive: Powers at the Senate Armed Services Committee, March 1962.",
 "Back home, Powers faced a Senate committee and public suspicion that he should have destroyed his plane, or himself. He was cleared. Fisher went home to Moscow, to his wife and daughter."),
# --- legacy
("Archive: KGB chairman Semichastny with Abel (second from left), 1964.",
 "In Moscow the KGB made him a legend. Colonel Abel lectured to schoolchildren and officers, and advised on spy films. In the West, the CIA director Allen Dulles was quoted as saying he wished he had three or four like him in Moscow."),
("Card: analysis — 'MASTER SPY, OR BARGAINING CHIP?'",
 "So here is the verdict of the file, and it is an interpretation. As far as the public record shows, Fisher recruited no one, and no court ever saw a secret he delivered. Whatever he achieved is still in Moscow's archives."),
("(cont.) Card: analysis — 'MASTER SPY, OR BARGAINING CHIP?'",
 "What the record does show is a superbly trained officer who was undone by his own side's choice of partner, convicted by a five-to-four margin on a disputed search, and saved because his lawyer saw him as a future trade."),
("(cont.) Card: analysis — 'MASTER SPY, OR BARGAINING CHIP?'",
 "The master spy was a story both governments needed. Moscow needed a hero who did not break. Washington needed a dangerous enemy it had caught. Neither needed the man from Newcastle."),
("Archive: Rudolf Abel (RIA Novosti), 1960s.",
 "William Fisher died of lung cancer in Moscow on November fifteenth, 1971, fourteen years to the day after he was sentenced. He was buried in Donskoye Cemetery, under his real name."),
("Card: '2015 · BRIDGE OF SPIES'.",
 "In 2015, Steven Spielberg's film Bridge of Spies made Donovan and Abel famous again, and Mark Rylance won an Oscar for playing him. The film is a drama. This file has kept to the record."),
("Hollow nickel, final slow push.",
 "And the nickel? The case that began with a teenage newspaper boy and a coin that sounded wrong is still known by the FBI as the Hollow Nickel Case. The message inside said, in the end, almost nothing. The man it led to was worth an exchange."),
("Card: sign-off.",
 "This file is closed. New files are declassified every day on The Defector Files."),
]

CHAPTERS = {}
_CH = [("It looks like any other", "The hollow nickel"), ("He was born William August Fisher", "The boy from Newcastle"),
       ("In October 1948 he left Moscow", "Brooklyn"), ("In October 1952 Moscow sent him", "The assistant"),
       ("Now the numbers could be read", "The hunt"), ("On August seventh, 1957", "The trial"),
       ("On May first, 1960", "The trade"), ("In Moscow the KGB made him", "Master spy or bargaining chip?")]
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
