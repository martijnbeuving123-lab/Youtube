"""Source of truth for the Bentley script: writes beats.json, script.md and chapters.json (run from repo root)."""
import json, os

D = os.path.dirname(os.path.abspath(__file__))

HEAD = """# Script — Elizabeth Bentley, the defector who was right and could not prove it (The Defector Files)

**Angle (originality rule 1):** the usual telling is either "the Red Spy Queen who launched the
McCarthy era" or "an unreliable witness whose story fell apart". The record shows a third thing:
a self-confessed courier whose account was largely true and almost impossible to prove, because
she had handed every document to Moscow, because a Soviet mole inside British intelligence warned
Moscow within weeks so the networks went silent before the FBI could watch them, and because the
one proof that existed, the Venona decrypts, was too secret to use in court. Her own
embellishments then handed her critics the rest. The question the file asks: what is a true
story worth without proof?

**Analysis passages (rule 2):** beat 17 (who her sources were and why, marked as a historian's
judgment), 35-37 (why the case collapsed: one witness, no documents, a warned target, a secret
proof), 48-50 (her embellishments; the printing plates, contested both ways), 55-57 (what Venona
did and did not confirm, critics included), 58-59 (the verdict of the file and the cost of no
proof, the inference marked).

**Opening (rule 3):** a headline-first opening: the tabloid's own front-page words are the first
thing on screen and in the narration, then a three-number tally and the reversal of 1995. Not
the cost-first ledger of Ames, the roll-call of Walker, the code-name label of Mata Hari, the
sworn-statement pair of the Rosenbergs, the evidence problem of Fuchs, the assignment
contradiction of Hanssen, the object of Abel, the scene behind glass of Duquesne or the date
lead of the Rosenberg pilot.

**Experiment (6 Dec):** long title formula = person-centered ("The Woman Who..."). Judged by
views and impressions click-through at 48 h / 7 d against the number + twist titles.

## Hooks (yt-script hookscore.py; the scorer rewards "you", which this channel avoids)
See hooks.txt for scores. Kept: the headline hook.

## Script
"""

B = [
# --- cold open: headline first
("Card: newspaper headline 'RED RING BARED BY BLOND QUEEN' · New York World-Telegram, July 21, 1948.",
 "Red Ring Bared by Blond Queen. That was the front page of the New York World-Telegram on July twenty-first, 1948. The paper did not print the woman's name. Within ten days the whole country knew it."),
("Press photos of Bentley at her 1948 testimony (Commons), slow push.",
 "Elizabeth Bentley. A Vassar graduate from Connecticut, and for seven years a courier for Soviet intelligence. She told Congress that during the war she had carried secrets out of Washington, sometimes in a knitting bag, from sources in the Treasury, the War Production Board and the Pentagon."),
("Card: '~150 NAMES · ~250 FBI AGENTS · 0 ESPIONAGE CONVICTIONS'.",
 "She gave the FBI nearly one hundred and fifty names. About two hundred and fifty agents worked her leads. And not one of the people she named was ever convicted of espionage."),
("Card: '1948: \"NUTMEG MATA HARI\" · 1995: VENONA'.",
 "Her critics said that proved she was making it up. Half a century later, decoded Soviet cables backed her on the main points."),
("Bentley portrait, 1948 (World-Telegram, LoC), slow push.",
 "This file is about the distance between those two facts. A story that was largely true, and almost impossible to prove. And about the man in London who made sure the proof would never be found. Hold on to him."),
("Card: title — THE DEFECTOR FILES.",
 "This is The Defector Files."),
# --- Act 1: the recruit
("Vassar College panoramas (LoC).",
 "Elizabeth Terrill Bentley was born on January first, 1908, in New Milford, Connecticut, the daughter of a dry-goods merchant and a schoolteacher. The family was strict, Episcopalian and New England to the bone. She went to Vassar and graduated in 1930 with degrees in English, Italian and French."),
("Map: New York, Florence (and the later London-Moscow line).",
 "In 1933, as a graduate student at Columbia, she won a fellowship to the University of Florence. There, by the record's account, she briefly joined a fascist student group. It is the first of many turns in her life that do not fit the legend."),
("Card: '\"DRY AS DUST\" · MARCH 1935'.",
 "Back in New York she drifted into the American League Against War and Fascism. She later said she found Communist literature dry as dust. What drew her was the company: friends with a cause. When she learned most of them were party members, she joined too, in March 1935."),
("Card: 'ITALIAN LIBRARY OF INFORMATION · NEW YORK'.",
 "That year she took a job at the Italian Library of Information in New York, which was in fact the propaganda office of Mussolini's government. She reported it to the party and offered to spy on her employers. The offer was passed up the line."),
("Card: 'JACOB GOLOS · CODE NAME \"SOUND\"'.",
 "In 1938 her contact became a man named Jacob Golos. Born Yakov Reizen in the Russian Empire, he had been exiled to Siberia as a young revolutionary, escaped by way of China and Japan, and helped found the American Communist Party. By then he was one of Soviet intelligence's most important operatives in the United States. His Soviet code name was Sound, a pun on Golos, the Russian word for voice."),
("Card: 'SHE DID NOT KNOW HIS REAL NAME'.",
 "They became lovers. According to her own later testimony, it was more than a year before she learned his real name, and two years before she understood that he worked for Soviet intelligence. That is her account. It cannot be checked, and it served her well in court."),
("Department of Justice building, 1935 (LoC); card '1940 · FOREIGN AGENTS REGISTRATION ACT'.",
 "In 1940 the Justice Department forced Golos to register as an agent of the Soviet government. Every meeting with an American source was now a risk. So he began to hand the meetings to her. She also became vice president of a front company, the U.S. Service and Shipping Corporation, at eight hundred dollars a month. The Soviets gave her a code name of her own: Umnitsa, roughly, clever girl."),
# --- Act 2: the work
("Map: New York to Washington, train line.",
 "Most of her sources were in Washington, in a circle around an economist named Nathan Gregory Silvermaster. Every two weeks, according to her biographer Kathryn Olmsted, she took the train down, collected documents and party dues, and took the train back to New York."),
("Nathan Gregory Silvermaster, 1948 (Commons).",
 "In the Silvermasters' basement, another member of the circle, Ludwig Ullmann, had set up a darkroom. She usually came away with two or three rolls of microfilm. Once, she said, there were forty. The films went into a knitting bag, or some other ordinary bag, and onto the train."),
("Card: 'GERMAN STRENGTH · MUNITIONS · THE SECOND FRONT'.",
 "What was on them? Secret estimates of German military strength, figures on American munitions production, and material on when the Allies would open a second front in Europe. The Soviet Union was an ally then, carrying most of the land war against Germany. That is how many of her sources explained it to themselves."),
("Card: 'ANALYSIS · WHO WERE THE SOURCES?'.",
 "Here the file needs care. Olmsted describes the network as running from dedicated Stalinists to romantic idealists who wanted to help the brave Russians beat the Nazi war machine. That is a historian's judgment, not a finding of any court. And it does not change what the material was: classified American government information, sent to a foreign intelligence service."),
("Harry Dexter White, portrait (LoC).",
 "One of the names behind the films was Harry Dexter White, the second-highest official at the Treasury and later a chief architect of the International Monetary Fund. Bentley never met him. She said his material came to her through Silvermaster and Ullmann. Hold on to that name."),
("Card: 'NOVEMBER 1943'.",
 "In late November 1943, Golos died of a heart attack, in her presence. According to the record, her first act was to search for a private file he had kept to protect himself from Moscow, and destroy it."),
("Card: 'ISKHAK AKHMEROV · \"HAND THEM OVER\"'.",
 "Moscow now wanted her sources handled by its own officers. The man pressing for it was Iskhak Akhmerov, the senior Soviet illegal in the United States. Bentley refused, with the backing of the American party leader, Earl Browder. Browder even gave her a second group, around an economist named Victor Perlo, with contacts in the War Production Board, the Senate and the Treasury."),
("Earl Browder, 1939 (Commons); card with the grand-jury quote.",
 "In June 1944 Browder gave way. Bentley later told a grand jury what that taught her: I discovered then that Earl Browder was just a puppet, that somebody pulled the strings in Moscow. Her biographers suspect the ideology came later, and that what she hated was being given orders and losing her place."),
("Card: 'OSS · CODE NAME \"KOCH\"'.",
 "By the end of 1944 she had been ordered to give up every source she had. One of them had been Duncan Lee, an aide to the head of the Office of Strategic Services, America's wartime intelligence agency. Lee denied it under oath and was never charged. But the Venona cables refer to a source in the OSS called Koch, and confirm that Bentley passed on to Moscow what she said came from him."),
("Card: 'NEIGHBORS: DRINKING \"ALL THE TIME\"'.",
 "Without Golos and without her networks, she drank more and more. Neighbors said she was drinking all the time. Her Soviet contact suggested she might emigrate to the Soviet Union. She was afraid that if she went, she would be shot."),
# --- Act 3: the walk-in
("Card: 'AUGUST 1945 · NEW HAVEN'.",
 "In August 1945 she walked into the FBI's office in New Haven, Connecticut, and asked to see the agent in charge. She did not confess. By the record's account she was feeling the Bureau out, testing what it knew and what it would do."),
("Card: 'SEPTEMBER 1945 · \"GANGSTERS\"'.",
 "In September she arrived drunk at a meeting with her Soviet controller, Anatoly Gorsky. She called him and his colleagues gangsters and hinted that she could go to the FBI. In his report to Moscow, according to Soviet archive notes published in 2000, Gorsky wrote that they should get rid of her. Moscow told him to be patient."),
("Card: 'GOUZENKO · OTTAWA · BUDENZ · NEW YORK'.",
 "Around her, the walls were moving. That September a Soviet cipher clerk, Igor Gouzenko, had defected in Ottawa. In October, Louis Budenz, the editor of the party newspaper, broke with communism. Budenz knew her name, and knew what she did."),
("FBI Director J. Edgar Hoover, 1948 (LoC).",
 "On November seventh, 1945, she went back to the FBI, this time in New York, and talked. The interviews went on for weeks. On November thirtieth she signed a statement that ran, by most accounts, to more than a hundred pages. In the debriefings she named nearly one hundred and fifty people, thirty-seven of them federal employees."),
("Card: '\"... ESPIONAGE AGENTS OF THE SOVIET GOVERNMENT\"'.",
 "The day after her first interview, J. Edgar Hoover sent a hand-delivered letter to the White House. A number of persons employed by the government of the United States, he wrote, have been furnishing data and information to persons outside the Federal Government, who are in turn transmitting this information to espionage agents of the Soviet government. The second name on his list was Harry Dexter White."),
("Card: 'FBI CODE NAME: GREGORY'.",
 "The Bureau gave her a code name, Gregory, and Hoover ordered the strictest secrecy. The plan was to send her back in, as a double agent, and catch the networks in the act."),
# --- the leak
("Card: 'HOOVER → STEPHENSON → LONDON'.",
 "Hoover shared the news with a close ally, William Stephenson, who ran British intelligence coordination in the Western Hemisphere. Stephenson informed London. In London, the file reached the new head of the British Secret Intelligence Service's section for counter-espionage against the Soviet Union."),
("Card: 'KIM PHILBY · SIS SECTION NINE'.",
 "His name was Kim Philby. He had been a Soviet agent since the 1930s, as he admitted years later from Moscow. He warned his Soviet controllers about Bentley."),
("Card: 'CONTACT CUT · NOVEMBER 1945'.",
 "Moscow moved fast. Contact with her networks was cut, just as the FBI was beginning to watch them. Gorsky again suggested that Bentley be liquidated. Moscow again said no."),
("Card: '250 AGENTS · PHONE TAPS · MAIL COVERS'.",
 "About two hundred and fifty FBI agents now worked the case. They tapped phones, followed people and read their mail. They watched the people she had named go to work, come home and meet their friends. They found nothing that could be used in court. There was nothing left to find."),
("Card: 'THE DOUBLE-AGENT PLAN · DEAD'.",
 "The year-long plan to run her as a double agent was dead before it started. The single best chance to catch the networks in the act had been handed to Moscow by a man inside the intelligence service of America's closest ally."),
# analysis: why the case collapsed
("Card: 'ANALYSIS · WHY IT COULD NOT BE PROVED'.",
 "This is the heart of the file, and it is analysis, not a finding of any court. To convict someone of espionage, prosecutors need more than one person's memory. Bentley had no documents. Every roll of film she had carried had gone to the Soviets. The people she named had stopped doing anything, if they had ever done it. And they could deny everything, or simply refuse to answer."),
("Card: 'DECEMBER 20, 1946 · VENONA'.",
 "There was, in fact, a second witness. In December 1946 an American codebreaker, Meredith Gardner, made the first break into wartime Soviet intelligence cables, in the program later known as Venona. Slowly, the cables began to mention people Bentley had named, and Bentley herself, under her Soviet code name."),
("Card: 'TOO SECRET FOR A COURTROOM'.",
 "But Venona was one of the most closely guarded secrets in Washington. An FBI memo of 1956 argued against ever using it in court: the translations were partial, the code names uncertain, and almost anything in them might later be radically revised. So the one proof that existed was locked away, and the government was left with a single witness."),
# 1946-48
("Harry Dexter White at the Treasury, 1939 (Harris & Ewing, LoC).",
 "Meanwhile, life in Washington went on. In January 1946, six weeks after the FBI's report reached the White House, President Truman nominated Harry Dexter White to be the American director of the new International Monetary Fund. The Senate confirmed him without knowing of the allegations. White left in June 1947, after a federal grand jury began to hear the Bentley case."),
("Card: 'GRAND JURY · NEW YORK · 1947–1948'.",
 "Bentley testified to that grand jury several times. No one was indicted for espionage. According to the record, Hoover concluded that public exposure might do what prosecution could not, and passed names to members of Congress. Details began to leak."),
("Card: headline 'RED RING BARED BY BLOND QUEEN'.",
 "So Bentley decided to tell the story herself, on her terms. She went to two reporters at the New York World-Telegram. On four days in July 1948 the paper ran front-page stories about an unnamed beautiful young blonde who had exposed a ring of spies."),
("Press photos of Bentley at her July 1948 testimony (Commons).",
 "On July thirtieth she testified before a Senate subcommittee, and on July thirty-first before the House Committee on Un-American Activities, in a public hearing. The papers that liked her story called her shapely and blue-eyed. A. J. Liebling of The New Yorker called her the Nutmeg Mata Hari. President Truman dismissed the hearings as a red herring."),
("Whittaker Chambers, 1948 (World-Telegram, LoC); quote card from Witness.",
 "Three days later the committee called another former courier, Whittaker Chambers. He confirmed that he had known Victor Perlo as a communist, and that he believed Harry Dexter White sympathized with the cause. In his memoir he described his role exactly: I knew that I was simply back-stopping Miss Bentley, that hers was the current testimony. Chambers went on to the Alger Hiss case, and the country followed him."),
("A House committee hearing room, 1938, labeled as such (Harris & Ewing, LoC); White at the Treasury.",
 "On August thirteenth, 1948, Harry Dexter White appeared before the committee and denied everything. That afternoon he had a heart attack. He went to rest at his farm in New Hampshire, had another, and died on August sixteenth, aged fifty-five. He was never charged with anything."),
# trials
("Card: 'MEET THE PRESS · SEPTEMBER 12, 1948'.",
 "On September twelfth, 1948, Bentley was the first guest on the first television broadcast of Meet the Press. Pressed three times, she repeated without congressional protection that a Commerce Department economist named William Remington had been a communist. He sued her and NBC for libel. NBC settled for ten thousand dollars."),
("Card: 'WILLIAM REMINGTON · PERJURY, 1953'.",
 "Remington was the one case where her word came closest to a conviction. He was tried twice for perjury. The first verdict was overturned on appeal. In 1953 a second jury convicted him on two counts, including lying when he said he had never given secret information to Bentley. Perjury, not espionage."),
("Quote card: Gary May on Remington.",
 "In November 1954 two fellow inmates at Lewisburg prison attacked Remington in his cell with a brick in a sock. He died two days later. His biographer, Gary May, concluded that his perjury conviction seems justified, but that not even the FBI, at least privately, was willing to classify him as a Russian spy."),
("Card: 'BROTHMAN · THE ROSENBERGS · 1950–1951'.",
 "She testified in other trials: against a chemist, Abraham Brothman, convicted of obstruction of justice, and in the Rosenberg trial, where she told the court about telephone calls from a man who called himself Julius. In none of these cases was anyone she had named in 1945 convicted of spying."),
# analysis: credibility
("Card: 'ANALYSIS · THE WITNESS PROBLEM'.",
 "The courtroom was not the only problem. Bentley was a damaged witness, and part of the damage was her own doing. Remington's lawyers hired detectives who dug up her drinking, her depressions and a suicide attempt as a student. That was meant to discredit her, and it did."),
("Card: '\"VAGUE\" → \"SUPER-SECRET\"'.",
 "Worse, her story grew with each telling. Information on a synthetic rubber process that she once called vague and probably of no value became, years later, super-secret and an extremely complicated thing. She claimed advance notice of the Doolittle raid on Tokyo and of D-Day. Historians regard both claims as exaggerated."),
("Card: 'THE PRINTING PLATES · CONTESTED'.",
 "And then there are the printing plates. In 1953 she told Senator Joseph McCarthy's subcommittee that she had helped arrange, through White, for the Treasury to give the Soviets the plates for printing occupation money in Germany. She had never mentioned it before. Her biographer concluded she was lying. Then, in 2002, a Soviet archive memo surfaced, citing a 1944 report that White, following our instructions, had secured the Treasury's decision to provide the plates. Who did what is still argued over."),
# later life
("Bentley with her cat, 1948 (World-Telegram, LoC).",
 "Her own life after 1948 was hard. She converted to Catholicism under Fulton Sheen, taught, did secretarial work and gave paid lectures on communism. From 1952 the FBI paid her as an informant. She published a memoir, Out of Bondage. She still drank, and was in and out of trouble."),
("Card: 'DECEMBER 3, 1963'.",
 "Elizabeth Bentley died on December third, 1963, in New Haven, after surgery for abdominal cancer. She was fifty-five. Time magazine gave her two sentences."),
# --- Venona 1995
("Card: '1995 · THE CABLES RELEASED'.",
 "In 1995 the National Security Agency released the Venona translations to the public, at the urging of a commission led by Senator Daniel Patrick Moynihan. For the first time, the second witness could be heard."),
("Card: 'SILVERMASTER: \"PAL\" · \"ROBERT\"'.",
 "Sixty-one of the decoded cables concern the Silvermaster network. Silvermaster himself appears under the cover names Pal and Robert. The Moynihan Commission wrote that the complicity of Harry Dexter White of the Treasury now seemed settled; White appears under names including Jurist and Richard. Duncan Lee is Koch. Bentley is there too."),
("Card: 'ANALYSIS · WHAT VENONA PROVES · AND WHAT IT DOES NOT'.",
 "That is not the end of the argument, and the file should say so. The cables are fragments. Many code names were never matched to a person, and some matches are disputed. Lauchlin Currie, an aide to President Roosevelt whom Bentley named, appears in nine partly decrypted cables, but he was never charged, and historians still disagree about whether he knowingly worked for Moscow."),
("Card: 'CRITICS · SCHNEIR · NAVASKY · SCHRECKER'.",
 "Critics such as Walter and Miriam Schneir, and Victor Navasky of The Nation, have warned that the cables are easy to over-read. The historian Ellen Schrecker accepts that they establish the guilt of many prominent figures, but says there are too many gaps to use them with complete confidence. Both readings are in the record."),
("Card: 'THE MAIN POINTS HELD'.",
 "What most historians do accept is this: the networks Bentley described were real, the central people she named were Soviet sources, and the courier was who she said she was. The details she added later are another matter."),
# --- verdict
("Card: 'THE VERDICT OF THE FILE'.",
 "So what does the file say? It says that in America, a true story is not the same as a proven one. Bentley told the truth about the main things and embellished the rest. The networks were shut down not by a court, but by a warning from London. And the evidence that could have settled it stayed secret until almost everyone in it was dead."),
("Card: 'ANALYSIS · THE COST OF NO PROOF'.",
 "That gap had a cost on both sides. Without proof, the guilty were never tried. And without proof, the argument moved out of the courtroom and into hearings and headlines, where accusation alone could end a career. That is the era her testimony helped to open, and it is an inference, not a fact from the file, that real evidence in 1946 might have made it shorter."),
("Bentley portrait, 1948 (LoC), slow pull out.",
 "Harry Dexter White died three days after he denied it. William Remington died in a prison cell. Others she named lived out their lives under suspicion that no court ever tested, in either direction. Kim Philby, the man who warned Moscow, fled there in 1963, the year Elizabeth Bentley died."),
("Card: sign-off.",
 "This file is closed. New files are declassified every day on The Defector Files."),
]

CHAPTERS = {}
_CH = [("Red Ring Bared", "The blond queen"), ("Elizabeth Terrill Bentley was born", "Vassar to the party"),
       ("In 1938 her contact", "Jacob Golos"), ("Most of her sources", "The knitting bag"),
       ("In late November 1943", "After Golos"), ("In August 1945", "The walk-in"),
       ("Hoover shared the news", "The warning from London"), ("This is the heart of the file", "Why it could not be proved"),
       ("So Bentley decided", "The Red Spy Queen"), ("On September twelfth, 1948", "The trials"),
       ("The courtroom was not the only problem", "The witness problem"), ("In 1995 the National Security", "The second witness"),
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
