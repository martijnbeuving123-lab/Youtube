"""Source of truth for the Mata Hari script: writes beats.json, script.md and chapters.json (run from repo root)."""
import json, os

D = os.path.dirname(os.path.abspath(__file__))

HEAD = """# Script — Mata Hari, the woman convicted on a code name (The Defector Files)

**Angle (originality rule 1):** the legend is a seductress whose pillow-talk secrets killed
tens of thousands of French soldiers. The file is narrower and stranger: a woman who admitted
taking German money, but whose conviction rested on German radio messages sent in a code the
Germans had reason to think France could read, presented by an intelligence officer who was
himself arrested afterwards. This video separates the myth from the file, line by line, and
asks the question the 1917 court did not: did she ever give Germany anything worth having, and
why did France need the answer to be yes?

**Analysis passages (rule 2):** beats 25-26 (what the money proves and does not prove), 33-35
(the intercepts: why a broken code is a problem for the prosecution, marked contested), 42-44
(the scapegoat argument of 1917, with both sides), 52-55 (myth against file: the verdict of the
file, the 2017 release).

**Opening (rule 3):** a code-name opening: the label "H twenty-one" in an intercepted radio
message is the first thing on screen, and the twist is that the label, not a stolen secret, is
the whole case. Not the cost-first ledger of Ames, the roll-call of Walker, the sworn-statement
pair of the Rosenbergs, the evidence problem of Fuchs, the assignment contradiction of Hanssen,
the object of Abel, the scene behind glass of Duquesne or the date lead of the Rosenberg pilot.

**Experiment:** long title formula = person-centered ("The Dancer Who…"); see metadata.md.

## Hooks (yt-script hookscore.py; the scorer rewards "you", which this channel avoids)
See hooks.txt for scores. Kept: the code-name hook.

## Script
"""

B = [
# --- cold open
("Card: radio telegram — 'MADRID → BERLIN · AGENT H-21' (our reconstruction, not the original text).",
 "A radio message, sent from Madrid to Berlin in the winter of 1917. A German officer reports on an agent with a code name. Two letters and a number: H twenty-one."),
("Eiffel Tower wireless station, Paris (Bain, 1914), slow push.",
 "The message never reaches only Berlin. In Paris, French operators are listening to German traffic, and the wireless station on the Eiffel Tower picks it up. French codebreakers can read it."),
("Mata Hari, 1915 press portrait (Bain), slow push.",
 "From the details in the message, French counterintelligence decides that H twenty-one is a woman they already know. A Dutch dancer, forty years old, famous across Europe under a stage name. Mata Hari."),
("Card: 'THE LEGEND · 50,000 DEAD' vs 'THE FILE · ONE CODE NAME'.",
 "Eight months later she is shot by a French firing squad. The legend that grew around her says she was the most dangerous seductress of the war, and that her secrets cost the lives of tens of thousands of soldiers. The file says something much smaller."),
("Arrest-day photograph, February 1917, slow pull out.",
 "The case against her was built, above all, on that code name. The question in this file is not whether she took German money. She admitted that. It is whether she ever gave Germany anything worth having. Hold on to that."),
("Card: title — THE DEFECTOR FILES.",
 "This is The Defector Files."),
# --- Act 1: Margaretha
("Map: Leeuwarden, The Hague, Java, Paris.",
 "She was born Margaretha Geertruida Zelle on August seventh, 1876, in Leeuwarden, a provincial town in the north of the Netherlands. Her father owned a hat shop and did well, for a while. Both her parents were Dutch. Hold on to that, too."),
("Card: 'BANKRUPT 1889 · MOTHER DIES 1891'.",
 "In 1889 her father went bankrupt. Her parents divorced, and two years later her mother died. At eighteen, Margaretha answered a newspaper advertisement placed by an officer of the Dutch colonial army who was looking for a wife."),
("Rudolf MacLeod with their son Norman-John (archive photograph).",
 "His name was Rudolf MacLeod, and he was twenty years older. They married in Amsterdam on July eleventh, 1895, and in 1897 sailed for Java, in the Dutch East Indies. According to the record, he drank, he was violent, and he kept a concubine openly."),
("Card: 'NORMAN-JOHN · 1897–1899'.",
 "They had two children. Their son, Norman-John, died in 1899, at the age of two. The cause is disputed: the family blamed poison, later researchers point to the treatment of an illness passed on by the parents. Their daughter, Jeanne, survived."),
("Card: 'SEPARATED 1902 · DIVORCED 1906'.",
 "Back in the Netherlands, the couple separated in 1902. MacLeod kept their daughter and never paid the support he owed. Margaretha had no money and no way to fight him."),
# --- Act 2: the dancer
("Champs-Élysées, Paris (Photochrom), slow pan.",
 "In 1903 she went to Paris. She rode horses in a circus as Lady MacLeod and posed as an artist's model. Then she invented a new person."),
("Mata Hari dancing at the Musée Guimet, 1905.",
 "On March thirteenth, 1905, at the Musée Guimet, a private museum of Asian art, a dancer called Mata Hari performed for an invited audience. The name is Malay for the sun, literally the eye of the day."),
("Portrait with jeweled headdress, around 1910, slow push.",
 "She said she was a Javanese princess, raised in a temple and trained in sacred dance. None of it was true. But Europe knew almost nothing about Java, and Paris believed her. Within months she was famous. Her bookings were handled by Gabriel Astruc, one of the most powerful impresarios in Paris, and newspapers wrote about her as if she had stepped out of a temple frieze."),
("Portrait in costume, c. 1910 (second image), slow pan.",
 "Her act was a slow shedding of veils, down to a jeweled breastplate. Critics later sneered that she could not really dance. Audiences did not care. She toured Europe. A journalist in Vienna described her face as making a strange foreign impression."),
("Card: 'LAST PERFORMANCE · MARCH 13, 1915'.",
 "By 1912 the imitators had caught up with her and the bookings were thinning. Her last performance on stage came on March thirteenth, 1915, ten years to the day after her debut. She lived, more and more, on gifts from wealthy lovers, many of them officers, and her friendships with men in uniform crossed national lines. In peacetime that was gossip. In wartime it would look like something else."),
("Crown Prince Wilhelm of Germany (Bain), slow push.",
 "Before the war, her admirers had included men of rank in Germany. She had performed several times for Crown Prince Wilhelm, the Kaiser's eldest son. That connection will matter later."),
# --- Act 3: the war and the money
("The Hague, street scene, 1915 (Bain).",
 "In August 1914 the war began. The Netherlands stayed neutral, and a Dutch passport let her cross borders that were closed to almost everyone else. She settled in The Hague, short of money."),
("Card: 'THE HAGUE · FALL 1915 · CONSUL KARL KROEMER'.",
 "In the fall of 1915, according to most accounts, she was visited by Karl Kroemer, the honorary German consul in Amsterdam. He offered her twenty thousand francs to gather information in France. And he gave her a code name. H twenty-one."),
("Card: '20,000 FRANCS · \"COMPENSATION\"'.",
 "She took the money. She later admitted this herself. But she gave a reason. When war broke out, she said, she had been in Berlin, and the German authorities had kept her furs, her trunks and her money. The twenty thousand francs, in her telling, was the Germans paying her back."),
("The Hague, market place, 1915 (stereograph).",
 "Did she ever intend to spy for Germany? There is no record that she sent anything useful from that money. By some accounts she threw away the secret ink she was given. That detail comes from her side, and cannot be checked."),
# --- Act 4: Ladoux
("Paris, Gare du Nord, 1917 (Bain).",
 "In 1916 she was back in Paris, and in love. Vadim Maslov was a young Russian captain serving with the Russian troops in France. She later called him the love of her life."),
("French soldiers back from the trenches, 1917 (stereograph, cropped).",
 "Maslov was wounded at the front and lost the sight of one eye. He was sent to recover near the spa town of Vittel, inside the military zone. A neutral foreigner needed a special pass to go there."),
("Card: 'CAPT. GEORGES LADOUX · FRENCH COUNTERINTELLIGENCE'.",
 "To get it, she came into contact with Captain Georges Ladoux, a senior officer in French counterintelligence. Accounts differ on where they first met. They agree on what happened next. Ladoux suggested that she could work for France. He had run counter-espionage against Germany since the first weeks of the war, and he knew exactly how a neutral woman with famous lovers might be used."),
("Card: 'ONE MILLION FRANCS'.",
 "She named a price: one million francs. And she proposed a target: the German Crown Prince, the man she had once danced for. She would go to occupied Belgium, reach him, and bring back his secrets. She was never paid."),
("Card: 'ANALYSIS · WHAT THE MONEY PROVES'.",
 "Stop here, because this is the first place the legend and the file split. By the end of 1916 she had taken money from Germany and offered herself to France. To the French prosecutors, that made her a double agent. To her, it made her a woman selling the only thing she had, her access to powerful men, to whoever would pay."),
("Card: 'INTERPRETATION · NOT A FACT FROM THE FILE'.",
 "What the record shows is that she asked both sides for money. What it does not show, at this point, is any secret delivered to either of them. That gap is the whole case. Everything that follows is an attempt, by one side or the other, to fill it. Keep it in mind."),
# --- Act 5: Falmouth and Madrid
("Card: 'FALMOUTH · NOVEMBER 1916 · SS ZEELANDIA'.",
 "In November 1916, on her way north to the Netherlands, her ship, the Dutch steamer Zeelandia, called at Falmouth in England. British officers took her off the ship and sent her to London."),
("Card: 'SIR BASIL THOMSON · SCOTLAND YARD'.",
 "There she was questioned by Sir Basil Thomson, an Assistant Commissioner at Scotland Yard in charge of counter-espionage. According to his own account, published in 1922, she told him she was working for French intelligence."),
("Card: 'MI5 FILE KV 2/1 · RELEASED 1999'.",
 "The British record of that interview survives in her MI5 file, released at the National Archives in 1999. The British did not charge her. She was released, and went back to Spain. Whether she told Thomson the truth, or a story that made her sound more important, is one of the things the file cannot settle."),
("Royal Palace, Madrid (Bain).",
 "So in December 1916 she was in Madrid, the busiest neutral capital in the spy war. There she sought out Major Arnold Kalle, the German military attaché."),
("Card: 'MAJOR ARNOLD KALLE · GERMAN EMBASSY, MADRID'.",
 "What passed between them is disputed. By her own account she was working for France, trying to draw information out of him. By the French account she was selling him what she had heard in Paris. Money changed hands. She said it was a lover's gift."),
# --- Act 6: the intercepts
("Eiffel Tower wireless station (detail crop).",
 "And then the messages. Kalle reported to Berlin by radio. French listening stations, the Eiffel Tower among them, picked up the traffic, and French codebreakers decoded it. The messages described the useful work of an agent called H twenty-one."),
("Card: 'H-21 = ?' with matching details: Dutch, dancer, Paris, Madrid.",
 "The messages did not use her name. They did not need to. The details, where the agent had been and where the agent was going, fitted her life so closely that French counterintelligence was certain. H twenty-one was Mata Hari."),
("Card: 'ANALYSIS · A CODE THE ENEMY KNEW WAS BROKEN · CONTESTED'.",
 "Here is the problem. Several historians point out that Kalle sent these messages in a code that German intelligence had reason to believe the French could already read. If that is right, the messages may have been meant to be overheard. A German officer would not normally name a valuable agent where the enemy was listening."),
("Card: 'WHY BURN AN AGENT? · TWO READINGS'.",
 "There are two readings. One: German intelligence had decided she was worthless, a source of Paris gossip and nothing more, and gave her away. Two: Kalle had guessed she was working for France and wanted the French to destroy her for him. Either way, the messages say more about German intentions than about anything she had done."),
("Card: 'THE TRANSLATIONS · WHO HELD THEM?'.",
 "And there is a further doubt. The versions of the intercepts used against her came through Ladoux's counterintelligence office. Some researchers say the wording was sharpened along the way. That is contested, and the original German texts are not in the sources this file could reach. It is an open question, not a finding."),
# --- Act 7: the arrest
("Champs-Élysées (Photochrom, detail), slow push.",
 "On February thirteenth, 1917, police came to her room at the Hotel Élysée Palace on the Champs-Élysées. She was arrested on a charge of espionage for Germany. Ladoux's office had been watching her for months. Now the French had what they considered proof, and they moved."),
("Arrest-day photograph, February 13, 1917, slow push.",
 "This photograph is said to have been taken that day. Fur coat, a veil, a large hat. The last image of Mata Hari as she wanted to be seen."),
("Police identification photograph, 1917 (front and profile).",
 "The next one is the image France kept. Front and profile, hair pinned back, no costume. She was taken to Saint-Lazare, the women's prison of Paris, a damp old building where she would spend the rest of her life."),
("Card: 'CAPT. PIERRE BOUCHARDON · EXAMINING MAGISTRATE'.",
 "Her examining magistrate was Captain Pierre Bouchardon. Over months of interviews he took the stage story apart. There was no Javanese princess, only a Dutch hatter's daughter from Leeuwarden. In court he used that against her, as proof that she lied by nature. She admitted the money from Kroemer, and kept to her explanation. She admitted meeting Kalle, and said she had been working for France. She never admitted spying for Germany."),
("Card: '\"BECAUSE I REALLY DID NOT SPY...\"'.",
 "She wrote to the Dutch legation in Paris. My international connections are due to my work as a dancer, nothing else, she wrote. Because I really did not spy, it is terrible that I cannot defend myself."),
# --- Act 8: 1917
("Poincaré at the front (Bain).",
 "To understand what happened next, look at France in the spring of 1917. Nearly three years of war. Around a million French soldiers dead."),
("General Robert Nivelle (Bain).",
 "In April, General Robert Nivelle's great offensive on the Aisne, promised as the breakthrough, failed with enormous losses. In the weeks that followed, units of the French army refused to attack. The mutinies were kept out of the newspapers."),
("Card: 'ANALYSIS · THE SCAPEGOAT ARGUMENT · BOTH SIDES'.",
 "This is where historians divide. One view, put by the Canadian historian Wesley Wark, is blunt: They needed a scapegoat, and she was a notable target for scapegoating. A foreign woman, a divorcee, a dancer with lovers in uniform on both sides of the war."),
("Card: 'THE OTHER SIDE'.",
 "The other view is that the French were not inventing a spy but over-reading a real one. She had taken German money. She had met a German attaché. To a counterintelligence officer in 1917, that was enough to act. The doubt is not whether she was reckless. It is what she actually passed on."),
# --- Act 9: the trial
("Degradation ceremony, French military court-martial, 1914 (Bain).",
 "Her trial opened on July twenty-fourth, 1917, before a French military court, behind closed doors. It lasted two days. There were eight counts of espionage and passing intelligence to the enemy."),
("Card: 'PROSECUTOR ANDRÉ MORNET · DEFENSE ÉDOUARD CLUNET'.",
 "The prosecution, led by André Mornet, claimed that her information had cost the lives of tens of thousands of French soldiers. No evidence for that figure has ever been produced. Her lawyer, Édouard Clunet, was a veteran specialist in international law, and was not allowed to cross-examine the prosecution's witnesses."),
("Card: '\"BORN TO BE A SPY\" · BOUCHARDON'.",
 "Bouchardon's view of her survives in his own words. In his words: Without scruples, accustomed to making use of men, she is the type of woman who is born to be a spy. It is a judgment on her character. It is not evidence of a secret. Notice how much of the prosecution rested on who she was, rather than on what she had done."),
("Card: 'GUILTY · DEATH'.",
 "On July twenty-fifth the court found her guilty and sentenced her to death. Accounts of how long the officers deliberated range from ten minutes to under an hour. By some accounts, when she learned that Maslov would not testify for her, she fainted. The President of France, Raymond Poincaré, refused clemency."),
# --- Act 10: Vincennes
("Château de Vincennes (print, 1850), slow pan.",
 "Before dawn on October fifteenth, 1917, she was driven from Saint-Lazare to Vincennes, on the eastern edge of Paris. Sources disagree on the exact spot: the moat of the old fortress, or the army firing range nearby."),
("Château de Vincennes (17th-century etching, detail).",
 "Twelve soldiers formed the firing squad. According to the American reporter Henry Wales, she was not tied to the post and refused a blindfold. She was forty-one. She never confessed to spying for Germany."),
("Card: 'BODY UNCLAIMED'.",
 "Nobody claimed her body. It was given to medical science. Her head was preserved at the Museum of Anatomy in Paris, and when archivists looked for it in 2000, it was gone."),
("Card: 'CAPT. LADOUX · ARRESTED · ACQUITTED'.",
 "There is one more twist in the file. Georges Ladoux, the officer who had recruited her and then helped build the case against her, was himself later arrested, suspected of being a double agent. A court-martial acquitted him. His judgment of her was never retried."),
# --- myth vs file
("Scene from a 1920 film about Mata Hari — clearly labeled: FILM, NOT A PHOTOGRAPH.",
 "The legend started almost at once. A film about her was made by 1920. This image is a scene from it, not a photograph of the execution. In the decades after, she became a byword for the beautiful spy."),
("Card: 'MYTH vs FILE' — three rows.",
 "So, myth against file. The myth: a master spy. The file: an agent number, twenty thousand francs she admitted taking, and German messages that named her. The myth: fifty thousand dead. The file: no secret that anyone has ever traced to a death."),
("Card: 'ANALYSIS · WHAT HISTORIANS SAY'.",
 "The British historian Julie Wheelwright put it this way: She really did not pass on anything that you couldn't find in the local newspapers in Spain. Others are less sure, and say she was willing, if not able. That is the honest range of opinion. Few historians now argue that her information changed the course of a battle. The argument is about how far she meant to go, and whether intent alone should have cost her life."),
("Card: 'MI5 · 1999 · FRENCH ARMY FILE · 2017 · 1,275 PAGES'.",
 "Two releases changed the debate. The British MI5 file came out in 1999, and in 2001 a Dutch foundation used it to ask France to reopen the case. Then, in 2017, a hundred years after her death, the French army declassified the trial file, one thousand two hundred and seventy-five pages. That October, the Fries Museum in her home town opened the largest exhibition ever held about her, with her own scrapbooks on display."),
("Scrapbook of Mata Hari, Fries Museum, Leeuwarden.",
 "The released file did not produce the stolen plan or the betrayed attack that the legend needs. Many historians who have studied it see a case of German money, French fear and very little intelligence. The conviction still stands. It has never been overturned."),
("Card: 'THE VERDICT OF THE FILE'.",
 "So what does the file say? It says Margaretha Zelle lied about almost everything in her stage life, took money from both sides and was reckless in a war that punished recklessness. It also says that the court that killed her proved a code name, not a crime."),
("Statue of Mata Hari, Leeuwarden.",
 "In Leeuwarden, the town where she was born, a statue of the dancer stands in the old town. Her daughter, Jeanne, died in 1919, at twenty-one, two years after her mother."),
("Card: sign-off.",
 "This file is closed. New files are declassified every day on The Defector Files."),
]

CHAPTERS = {}
_CH = [("A radio message, sent from Madrid", "H twenty-one"), ("She was born Margaretha", "Margaretha Zelle"),
       ("In 1903 she went to Paris", "The invented princess"), ("In August 1914 the war began", "German money"),
       ("In 1916 she was back in Paris", "Captain Ladoux"), ("In November 1916, on her way", "Falmouth and Madrid"),
       ("And then the messages", "The intercepts"), ("On February thirteenth, 1917", "The arrest"),
       ("To understand what happened next", "France in 1917"), ("Her trial opened", "The trial"),
       ("Before dawn on October", "Vincennes"), ("The legend started almost at once", "Myth against file")]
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
