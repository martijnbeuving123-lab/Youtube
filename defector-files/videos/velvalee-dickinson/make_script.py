"""Source of truth for the Velvalee Dickinson script: writes beats.json, script.md and chapters.json (run from anywhere)."""
import json, os

D = os.path.dirname(os.path.abspath(__file__))

HEAD = """# Script — Velvalee Dickinson, the "Doll Woman" (The Defector Files)

**Angle (originality rule 1):** the usual telling is "the doll lady who spied for Japan with a
secret doll code". This file argues that the code was never the weak point: an open code about
dolls, written by one collector to another, was exactly the kind of letter a wartime censor had no
reason to stop. What exposed her was the realism that made the code work. Every forged sender was
a real customer, every letter carried a true detail of that woman's life, and so every returned
letter pointed back to the one dealer who knew those details. The case was broken by a doll
collector in Springfield, Ohio, who thought the letter was a tasteless joke, and it ended not in an
espionage conviction but in a guilty plea to censorship charges: a file that proves less than its
legend ("The War's No. 1 Woman Spy").

**Analysis passages (rule 2):** beats 16 (a good story is not evidence), 28 (why the code worked),
33 (the dates do not agree, contested), 39 (the spite motive, an inference), 40 (the disguise was
the trail), 42 (the 1951 chase story, contested), 46-50 (who read the code, contested; what the
changing house numbers imply; did any letter reach Japan), 53 (why a plea), 58-59 (spy or
censorship violator; before Pearl Harbor, contested), 61-62 (the verdict of the file).

**Opening (rule 3):** a decode opening — the doll sentence is read out as written, then read
again as the FBI read it, then the envelope comes home to a woman who never wrote it. Not the
roll call of Walker, the cost-first ledger of Ames, the newspaper headline of Bentley, the radio
intercept of Mata Hari, the grand-jury-versus-trial contrast of the Rosenbergs, the evidence
problem of Fuchs, the assignment contradiction of Hanssen, the object of Abel or the scene behind
glass of Duquesne.

**Experiment (week of 3-9 Dec):** long title formula = person-centred ("The Woman Who…"); Short
hook style = contradiction (see metadata.md and shorts/hooks.txt).

## Hooks (yt-script hookscore.py; the scorer rewards "you", which this channel avoids)
See hooks.txt for scores. Kept: the decode structure of hook 1 (doll sentence, then the
translation), with hook 3's contradiction (number one woman spy / censorship charges) in beat 05.

## Script
"""

B = [
# --- cold open: the decode
("Card: quote — the Siamese Temple Dancer sentence, as typed.",
 "I just secured a lovely Siamese Temple Dancer. It had been damaged, that is, tore in the middle. But it is now repaired, and I like it very much. A line from a letter about dolls, typed in the spring of 1942 and addressed to a woman in Buenos Aires."),
("Card: the same sentence, read as the FBI read it.",
 "Now read it the way the FBI read it. A fine aircraft carrier. Damaged, torpedoed in the middle. Now repaired. In the Bureau's reading, the temple dancer was the USS Saratoga, hit by a torpedo in January 1942 and repaired at a Navy yard in Washington State."),
("USS Saratoga, 1942 (US Navy).",
 "The letter never reached Buenos Aires. It came back, stamped return to sender, to a woman in Portland, Oregon, whose name was on the envelope. She had never written it."),
("Velvalee Dickinson, FBI photograph, January 24, 1944.",
 "The person who had, according to the FBI, was a small, well-dressed dealer in rare dolls from Madison Avenue in New York. Her name was Velvalee Dickinson. In the summer of 1944 the newspapers called her the war's number one woman spy."),
("Card: 'SENTENCED FOR · CENSORSHIP VIOLATIONS'.",
 "And yet the charge she was finally sentenced for was not espionage. It was breaking the wartime censorship laws. So this file asks two questions. How was a code clever enough to slip through the wartime mail caught? And what did the government ever prove? Hold on to the second one."),
("Card: title — THE DEFECTOR FILES.",
 "This is The Defector Files."),
# --- Act 1: the dealer
("California State Capitol, Sacramento (archive).",
 "She was born Velvalee Malvena Blücher in Sacramento, California, on October twelfth, 1893. She studied at Stanford and finished her degree around 1917, but the university held back her diploma for twenty years, until 1937, over library books she had never returned."),
("Card: 'FRUIT GROWERS · BANK CLERK · A BROKER'S FIRM'.",
 "She worked for a fruit growers' association and as a bank clerk, and both employers, by one account, gave excellent reports of her. Her third husband, Lee Taylor Dickinson, was a broker in San Francisco, and from 1928 to 1935 she worked in his firm."),
("Card: 'THE JAPAN AMERICA SOCIETY · SAN FRANCISCO'.",
 "Many of the firm's clients were Japanese, and the couple joined the Japan America Society of San Francisco. According to the FBI's history, when the business failed and they were dropped from the society, an attaché of the Japanese consulate paid their dues to get them back in."),
("Card: 'THE CONSULATE · NAVAL OFFICERS AT HOME'.",
 "She visited the consulate often, the FBI says, and entertained Japanese naval officers and officials at home. None of that was a crime in the 1930s. Hold on to it anyway, because the Bureau would later read the whole decade backwards from what came after."),
("Velvalee Dickinson's doll shop, 718 Madison Avenue (FBI).",
 "In the autumn of 1937 she moved to New York. She sold dolls at Bloomingdale's over the Christmas season, and in 1938 went into business for herself: first from her home at 680 Madison Avenue, then a shop at 714, and from October 1941 a storefront at 718 Madison Avenue."),
("Dolls in an antique shop window, East 51st Street, New York, 1953 (not her shop).",
 "It was a shop for serious collectors. Antique dolls from Paris, dolls of the American pioneers, regional and foreign dolls, priced from fifty to seven hundred and fifty dollars. She advertised in House Beautiful and Town and Country, and her customers, by the press accounts, included film stars."),
("Card: 'COLLECTORS WRITE LETTERS'.",
 "Doll collecting was a world of letters. Collectors wrote to each other across the country, traded, haggled, and described their newest finds. A dealer like Dickinson knew her customers in a dozen states, and she knew their families, their illnesses, their lectures and their trips. Hold on to that."),
("Card: 'SPENDING · LOANS · THE CONSUL GENERAL'.",
 "The money did not add up. Her spending ran ahead of what the shop earned, and by 1941 she was borrowing. At the same time, the FBI says, she was on friendly terms with the Japanese consul general in New York and with the naval attaché, Captain Ichiro Yokoyama, and she visited the Nippon Club."),
("Card: quote — 'Not Honolulu.' (a 1944 newspaper story).",
 "There is a story, printed in a newspaper in 1944, that on November twenty-sixth, 1941, a well-dressed Japanese man came into the shop and left her a small, compact bundle. When she said they might meet again, perhaps in Honolulu, he answered: not Honolulu. Eleven days later Japan attacked Pearl Harbor."),
("Card: 'A GOOD STORY IS NOT EVIDENCE' (analysis).",
 "That story is too neat, and it comes from the press, not from the FBI's record. What the record does show is money. When agents finally opened her safe deposit box, most of the cash inside was traced to Japanese government funds from before the war. We will come to that box."),
# --- Act 2: the trip west
("Pearl Harbor naval base and USS Shaw ablaze, December 7, 1941 (archive).",
 "December seventh, 1941. At Pearl Harbor, Japanese aircraft sink or damage much of the Pacific Fleet's battle line. The destroyer Shaw, sitting in a floating dry dock, is hit by bombs, and its forward magazine explodes, tearing off the bow."),
("Letter from Sweden opened by the censor, Minneapolis, 1942 (OWI).",
 "Twelve days later the United States creates an Office of Censorship. From now on, mail leaving the country can be opened and read. Censors watch for anything about ships, weather and troop movements, and for innocent-looking text that might hide a code."),
("Map: the West Coast Navy towns — Seattle, Bremerton, Portland, San Francisco, Mare Island.",
 "In early 1942 the Dickinsons traveled along the West Coast: Seattle, Portland, San Francisco and other cities. These were Navy towns now, full of ships brought back across the Pacific for repair, at Bremerton on Puget Sound and at Mare Island near San Francisco."),
("Puget Sound Navy Yard, Bremerton (archive, earlier view).",
 "By her own later account, she did two things on the trip. She watched what she could see of the Navy yards herself. And she talked to people, ordinary residents who had no idea why a polite doll dealer was so interested in the ships in their harbor."),
("Office worker at a typewriter, 1942 (OWI; illustrative).",
 "Then she wrote. The letters were typed on the typewriters hotels lent their guests, a different machine in each city. Each was addressed to the same woman: Señora Inez Lopez de Molinali, at a house number on O'Higgins Street, in Buenos Aires, Argentina."),
("Map: the route — West Coast and New York to Buenos Aires.",
 "Argentina was neutral in 1942, and Buenos Aires was full of Axis diplomats and agents. A letter there would not look like a letter to Tokyo. And each one was signed with the name, and carried the return address, of a doll collector somewhere in America."),
# --- the doll code
("Card: 'AN OPEN CODE · NOT A CIPHER'.",
 "This is the heart of the case, and it is worth being precise. The letters were not in cipher. There were no numbers or scrambled letters for a censor to notice. They used what codebreakers call an open code, or jargon code: ordinary words that stand for something else, written as ordinary chat."),
("Card: the doll code — DOLL = SHIP · DOLL HOSPITAL = SHIPYARD · FISH NETS = ANTI-SUBMARINE NETS.",
 "A doll was a ship. A doll hospital was a shipyard. Fish nets were the anti-submarine nets across a harbor. A doll that had been damaged and was being repaired was a warship back from battle, getting ready to go to sea again."),
("USS Saratoga (US Navy), slow push.",
 "Read that way, the temple dancer letter says that a fine aircraft carrier, torpedoed in the middle, has been repaired. The Saratoga was hit by a Japanese submarine's torpedo on January eleventh, 1942, repaired at Puget Sound, and sailed for San Diego in May. The letter was dated that same month."),
("Card: quote — 'a small plain ordinary doll into a second Siam doll'.",
 "It goes on: I could not get a mate for this Siam dancer, so I am redressing just a small plain ordinary doll into a second Siam doll. In the FBI's reading, that is an ordinary warship being converted into a second aircraft carrier."),
("USS Honolulu off Mare Island, October 1942 (US Navy).",
 "Another letter, posted in Seattle, spoke of an old German bisque doll dressed in a hula grass skirt, in the doll hospital and to be repaired by the first week in February. The cruiser Honolulu was then under repair at the Puget Sound Navy Yard."),
("Card: 'WHY IT WORKED' (analysis).",
 "Here is why this was clever, and this is analysis, not the record. A censor reading thousands of letters a day is looking for things that look wrong. A doll collector writing about dolls looks exactly right. The code hides in the one place a censor has no reason to look: somebody's hobby."),
# --- return to sender
("Card: 'RETURN TO SENDER'.",
 "But the letters had a flaw that no codebreaker needed to find. They did not arrive. At least five came back as undeliverable, and the Post Office returned each one to the name on the envelope. To the doll collectors. Who had never written them."),
("Street scene, Springfield, Ohio, 1938 (FSA).",
 "One went home to Springfield, Ohio, to a doll collector named Mary Elizabeth Wallace. It carried her name, her address, and her signature, forged. It was typed, which her own letters were not. And it mentioned real things: a nephew who had been ill, a lecture she had given."),
("Grand Central Post Office Annex, New York (HABS).",
 "The envelope bore a New York postmark from Grand Central station. Mrs. Wallace did not think of spies. She thought it was a tasteless joke, someone mocking her for collecting dolls. She took it to her postmaster, and the postmaster sent it on to the FBI."),
("USS Shaw exploding at Pearl Harbor (US Navy); Mare Island.",
 "Inside, among the doll talk, was a Mister Shaw, who had been sick but was recovering and would soon be back at work. The destroyer Shaw, wrecked at Pearl Harbor, had been fitted with a temporary bow and reached San Francisco in early 1942 for repairs. It went back to the fleet."),
("Card: 'THE DATES DO NOT AGREE' (contested).",
 "A note on dates. The accounts of these letters, the FBI's history, the 1944 newspapers and later retellings, do not agree on exactly when each one was written, posted and returned. Where they conflict, this file says 1942 and no more."),
("Mare Island Navy Yard and harbor, Vallejo, California (archive).",
 "Other letters came back too. One to a woman in Portland, about a wonderful doll hospital and fish nets. One to a widow in Spokane, the hula doll. And a letter from Oakland about warships under repair in San Francisco, which the FBI judged would have been of tremendous value to the enemy."),
("Card: 'COLORADO SPRINGS · A SIAMESE TEMPLE DOLL'.",
 "One more, under the name of a collector in Colorado Springs who had corresponded and done business with Dickinson, was stopped by the FBI. It described a Navy cruiser as a Siamese temple doll. The pattern held every time: a real collector, a real connection to the shop, and a warship dressed up as a toy."),
("Map: where the letters came home — Springfield, Portland, Spokane, Colorado Springs; the shop in New York.",
 "Look at where they went. Springfield, Ohio. Portland, Oregon. Spokane, Washington. Colorado Springs, Colorado. Different women in different states, with one thing in common: each of them had bought from, or written to, the same dealer on Madison Avenue."),
# --- following the typewriter
("J. Edgar Hoover, director of the FBI (archive).",
 "For the FBI, the returned letters were a gift. The Bureau, under J. Edgar Hoover, put its laboratory to work on the paper. Typewriting analysis showed that the same person had typed all of them, on different machines. Agents went to see every woman whose name had been used."),
("Card: 'THE ONE PERSON WHO KNEW'.",
 "Mrs. Wallace remembered visiting Dickinson's shop and telling her about her nephew and her lecture. The widow in Spokane could think of only one person outside her family who knew the details in her letter: Velvalee Dickinson, whom she had met in Seattle."),
("Card: 'OUT OF SPITE?' (an inference).",
 "Two of the women remembered arguing with Dickinson about prices or payment, and the newspapers suggested she had chosen their names out of spite. That is an inference, not a fact from the file. They may simply have been the customers whose lives she knew best."),
("Card: 'THE DISGUISE WAS THE TRAIL' (analysis).",
 "Here is the turn of the case, and it is interpretation. To pass a censor, each letter had to sound real. So she filled it with real lives: a real nephew, a real lecture, a real signature to copy. But every real detail had a source, and every source led back to her. The disguise was the trail."),
("Card: '1941 · LOANS  →  1943 · $100 BILLS'.",
 "Meanwhile her money had changed. The dealer who was borrowing in 1941 was, by 1943, paying with hundred-dollar bills. Her husband Lee died in March 1943. The FBI matched the letters to the typewriters, watched the shop, and waited."),
("Card: 'A LONDON BOOK, 1951 · NOT IN THE FBI'S HISTORY' (contested).",
 "One popular account, published in London in 1951, adds a chase: that she sensed she was being watched, went west to meet a former Japanese naval officer in Portland, found his place of work closed, and came back to New York with agents behind her. Some retellings add an escape by submarine through Mexico. None of that is in the FBI's own history, and this file does not rely on it."),
# --- the box
("Card: 'JANUARY 21, 1944 · THE SAFE DEPOSIT BOX'.",
 "On January twenty-first, 1944, agents were waiting at a bank in Manhattan when Velvalee Dickinson came to open her safe deposit box. Inside was fifteen thousand, nine hundred and forty dollars in cash."),
("FBI photograph, close-up of the placard.",
 "Three days later the FBI's New York office photographed her. The placard in the picture reads F B I, N Y C, and the date, January twenty-fourth, 1944. She was fifty years old and under five feet tall, and by that summer she would weigh about ninety pounds."),
("Card: 'TWO THIRDS · TRACED TO JAPANESE FUNDS'.",
 "About two-thirds of the money in the box, by the FBI's account, was traced to currency that Japanese sources had withdrawn before Pearl Harbor. She said at first that it came from insurance, savings and the shop. Then she said she had found it under her dying husband's bed."),
# --- who read the code
("Card: 'WHO READ THE DOLL CODE?' (contested).",
 "Who actually read the doll code is itself disputed. The FBI's own history tells it as a Bureau case, from the first letter to the arrest. Jason Fagone's 2017 biography of the codebreaker Elizebeth Smith Friedman says the Bureau brought the letters to her after the arrest."),
("Card: 'ELIZEBETH SMITH FRIEDMAN · 2563 · O'HIGGINS · A DIFFERENT NUMBER EACH TIME'.",
 "Friedman had broken the codes of rum smugglers for the Coast Guard and of German spy rings in South America. By Fagone's account she confirmed the open code and what it described, and she noticed something else: the house number on O'Higgins Street was different on every envelope."),
("Docks, Buenos Aires (archive).",
 "Her reading was that the letters were never meant to be delivered at all. They were meant to be spotted in transit by someone who knew what to look for, and lifted out. That is her inference, and it explains a lot. It also means nobody can say how many letters never came back."),
("Card: 'ARGENTINA · BREAKS WITH THE AXIS · JANUARY 26, 1944'.",
 "Buenos Aires was the right place for that. Argentina stayed neutral for most of the war. It broke off relations with Germany and Japan only on January twenty-sixth, 1944, five days after her arrest, and declared war on them in March 1945, weeks before the end in Europe. Until then, Axis diplomats worked there openly."),
("Card: 'DID ANY LETTER REACH JAPAN?' (analysis).",
 "And this is where the file goes quiet. There is no evidence in the public record that any of these letters reached Japan, or changed a single operation. The ones we know of came back. Whether others got through is unknown. That is the gap between the legend and the file."),
# --- the plea
("Foley Square, New York: the federal courthouse (archive, 1954).",
 "Three weeks after her arrest, a federal grand jury in Manhattan indicted her for violating the censorship laws. Bail was set at twenty-five thousand dollars. On May fifth a second indictment added espionage and failing to register as an agent of a foreign government."),
("Card: 'TRIAL DATE · JUNE 6, 1944'.",
 "Wartime espionage could carry the death penalty, and she was reportedly the first American woman to face that possibility for spying. The trial was set for June sixth, 1944. That morning the Allies landed in Normandy, and the trial was put off."),
("Card: 'HER HUSBAND DID IT' (why a plea).",
 "Her defense was simple, and hard to disprove: her husband had done it. Lee Dickinson was dead and could not be cross-examined. Prosecutors, by the later accounts, were not sure a jury would convict her of espionage on letters typed by a woman who blamed a dead man."),
("Card: 'THE PLEA · CENSORSHIP ONLY'.",
 "So there was a deal. In July 1944 she pleaded guilty to the censorship charges only, on condition that she give the government what she knew about Japanese intelligence. The espionage charge, the one that could have carried a death sentence, was set aside."),
("Mare Island Naval Shipyard (HABS).",
 "In her account she described how it worked: questioning unsuspecting civilians about the warships at Bremerton and Mare Island, and adding what she saw herself. She said Captain Yokoyama had given her husband instructions and twenty-five thousand dollars, inside the doll shop, in November 1941."),
("Card: 'THE FBI DID NOT BELIEVE HER'.",
 "The FBI did not believe the part about her husband. The evidence showed that she, not Lee, had known Yokoyama. Lee's doctor said he had been mentally impaired at the time. His nurse and his maid said there had been no money in his deathbed."),
("Card: 'AUGUST 14, 1944 · TEN YEARS · $10,000'.",
 "On August fourteenth, 1944, Judge Shackelford Miller Junior sentenced her to ten years in prison and a ten-thousand-dollar fine. She served her time at the federal women's reformatory at Alderson, West Virginia."),
# --- what the file proves
("Card: 'SPY · OR CENSORSHIP VIOLATOR?' (analysis).",
 "So what was she? The war's number one woman spy, or a dealer in debt who sold gossip about ships? The record puts her in between. She admitted gathering naval information for the letters. She was never convicted of espionage. And no one has shown that her work reached Tokyo."),
("Card: 'BEFORE PEARL HARBOR?' (contested).",
 "There is one more open question. According to a 2001 report in The Boston Globe, documents released in the 1960s show that the FBI suspected she was already passing on information before Pearl Harbor, gathered from the wives of naval officers. The Bureau could prove only what came after. That suspicion was never tested in court."),
("Card: 'APRIL 23, 1951 · RELEASED'.",
 "She was conditionally released on April twenty-third, 1951, more than seven years after her arrest. In prison she had befriended Eunice Kennedy, who helped her find work at Saint Vincent's Hospital in New York. She lived quietly under another name, and she died in 1980."),
# --- verdict
("Card: 'THE VERDICT OF THE FILE'.",
 "So what does the file say? It says the doll code worked as a code. A censor would not have looked at it twice. What failed was everything around it: the borrowed names, the true details, and the letters that came home to women who had never written them."),
("The shop front at 718 Madison Avenue (FBI), slow pull out.",
 "And it says the legend is bigger than the proof. The woman the papers called the war's top spy was sentenced on a censorship plea, with the man she blamed dead and her code never tested before a jury. The people who broke the case were a doll collector in Ohio, a postmaster, and the agents who followed the typewriters."),
("Card: sign-off.",
 "This file is closed. New files are declassified every day on The Defector Files."),
]

CHAPTERS = {}
_CH = [("I just secured a lovely", "The temple dancer"), ("She was born Velvalee", "The doll dealer"),
       ("There is a story, printed", "Not Honolulu"), ("December seventh, 1941", "The trip west"),
       ("This is the heart of the case", "The doll code"), ("But the letters had a flaw", "Return to sender"),
       ("For the FBI, the returned", "Following the typewriters"), ("On January twenty-first, 1944", "The safe deposit box"),
       ("Who actually read the doll code", "Who read the code"), ("Three weeks after her arrest", "The plea"),
       ("So what was she?", "Spy or censorship case"), ("So what does the file say", "The verdict of the file")]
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
