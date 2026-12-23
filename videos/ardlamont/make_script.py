"""Ardlamont: single source for the narration. Writes beats.json (with TTS respellings) and script.md. Run from repo root."""
import json, os, re
V = os.path.dirname(os.path.abspath(__file__))
RESPELL = {"Comrie": "Comry", "Thomson": "Tomson", "Whyte": "White", "Tussaud": "Toosoe", "Monson": "Munson", "Inveraray": "Inverairy", "Procurator": "Prockyurator"}
C = [
("The real Sherlock Holmes takes the stand", [
("", "bell; ss_front; doyle", "In December, eighteen ninety-three, Sherlock Holmes went over a waterfall, in the pages of a magazine. That same month, the surgeon he was modelled on walked into an Edinburgh courtroom, and told a jury how a young man had been shot."),
("", "hambrough; DOC Bell quote", "The victim was twenty. He was found in a wood with a wound behind his right ear, less than a week after his life was insured for twenty thousand pounds. \"This wound,\" said Doctor Joseph Bell, \"must have been inflicted by a gun in the hand of another.\""),
("", "littlejohn; plan; title", "He was not alone. Other medical men said the same. And yet the man in the dock walked out of that court. So how did the real Sherlock Holmes fail to persuade a jury? This is Precinct Archive."),
]),
("A tutor with no money", [
("", "hambrough; DOC card", "The young man's name was Windsor Dudley Cecil Hambrough. Everyone called him Cecil. He was tall, heavily built, friendly, a lieutenant in the militia, and fond of guns. And on paper, he had a future: a family estate he hoped to share in, once he turned twenty-one."),
("", "DOC card; george_square", "His father, Major Dudley Hambrough, had already spent most of it. The estates were mortgaged, and the lender had taken them over. So in eighteen ninety, when Cecil was seventeen, the Major sent him to live with a private tutor, for three hundred pounds a year."),
("", "DOC monson card; house", "The tutor was Alfred John Monson. He was about thirty, a clergyman's son, married, with young children. The three hundred pounds was never paid. By August, eighteen ninety-two, Monson was bankrupt. The Major wanted his son back. Cecil chose to stay."),
("", "DOC letters guns in pawn", "They lived on a money-lender's allowance, sent up from London a few pounds at a time. One letter to him was read out at the trial. There were swarms of rabbits, Monson wrote, but he had no gun yet. \"Uncle is taking care of two.\" The guns were in pawn."),
("", "house; dunoon", "And in the spring of ninety-three, this household without an income took a sporting estate on the west coast of Scotland. Ardlamont: a white mansion, woods, and a bay, four hundred and fifty pounds for the season. Monson told people that Cecil was going to buy it."),
]),
("Twenty thousand pounds", [
("", "glasgow_bridge; DOC applications", "All that summer, Monson was trying to insure Cecil's life. Fifty thousand pounds with one company. Fifty thousand with another. They asked the obvious question. What would you lose, if this young man died? No answer satisfied them."),
("", "george_square; DOC McLean", "On the second of August, he tried an American company, the Mutual of New York, at its Glasgow office. He said he was Cecil's trustee. He said Cecil was coming into two hundred thousand pounds. And his wife, he said, was lending the boy twenty thousand, to buy Ardlamont."),
("", "DOC premium; DOC cheque", "This time it worked. On Tuesday, the eighth of August, he paid the first premium: one hundred and ninety-four pounds, three shillings and fourpence. The cheque was drawn against another cheque, from the London money-lender, and that one was about to be stopped."),
("", "DOC letter 7 Aug", "In return he was handed two policies, of ten thousand pounds each. There was also a letter, in Cecil's name, dated the day before. In the event of his death, it said, Mrs Monson would be \"the sole beneficiary.\" Hold on to that letter. It is weaker than it looks."),
]),
("The engineer", [
("", "greenock; coptic", "That same afternoon, Monson took the steamer home down the Clyde. On board was a thin, sallow man of about thirty. Monson pointed him out to a fellow passenger as someone from the estate office."),
("", "DOC three stories", "At the house, the man had a name, Edward Scott, and a trade: he was an engineer, come to look at the boilers of a yacht. A yacht that Monson had agreed to buy, for twelve hundred pounds, and never paid for."),
("", "races; DOC bookmaker", "The Crown would tell a different story. By its account, his name was Edward Sweeney, also known as Davis, and his trade was the racecourse. A London bookmaker had known him for two years. When a sheriff asked Monson who Scott really was, he replied: \"I have no further answer to give.\""),
("", "sardine; smacks", "On the Wednesday night, after dinner, the three men went down to the bay, to fish with a net. Monson and Cecil took the boat. Scott stayed on the shore. In the small hours, two of them came back to the house soaked to the skin."),
("", "smacks; DOC boat", "Both treated it as a joke. The boat had struck a rock, Monson said, and tipped them out. Cecil could not swim. So Monson swam ashore, fetched a second boat, and brought him in. So far from trying to take Cecil's life, he said later, \"I consider that I saved it.\""),
("", "DOC plug hole; rothesay_west", "The boat's owner came to look at it, that Sunday. There was a hole in it that had not been there when he hired it out. It was cut with a knife, low down, behind a board. Monson said Cecil had made it himself, to drain the water. Nobody ever proved who held the knife."),
]),
("One shot in the wood", [
("", "wood; estate plan", "Thursday, the tenth of August. Thunder, lightning, and rain. Mrs Monson had left at about six, with the children, for a day in Glasgow. About nine, a holidaymaker looked out of the schoolhouse window, and saw three men with a rabbit."),
("", "estate plan; wood", "He watched them climb the fence into the wood. Cecil struck off to the right, alone. Monson and Scott kept to the left. Then the trees closed behind them. About three minutes later, he heard a shot."),
("", "house; DOC butler", "The next people to see anything were the servants. Monson and Scott came back to the house by the other end of the wood, with both guns. Monson told the butler that Mister Hambrough had shot himself. The gardener was sent for something to carry him in."),
("", "wood; DOC gardener", "Cecil lay on his back, on top of an old turf wall, at the edge of the trees. There was a pool of blood under his head. There was almost none on his clothes. And there was no gun. The guns were already back at the house, and Monson had taken out the cartridges."),
("", "DOC bones; wood", "Later that morning, the gardener, Archibald Whyte, went back alone. In the grass, inches from where the head had been, he found two small pieces of bone, with shot in one of them. He showed them to the joiner. Then he buried them, and covered the blood with a sod of turf. Nobody had told him it was evidence."),
("", "scott doc; dunoon_pier", "At lunch, the doctor asked Scott if he had been shooting. \"No,\" said Scott. \"Firearms are best left alone.\" He had an appointment in Glasgow, he explained. The doctor saw no need to keep him. That afternoon the engineer took the boat, and vanished."),
("", "DOC first report", "The doctor, John Macmillan, had never seen a gunshot wound to the head. He asked Monson what had happened, and wrote it down. A stumble, a finger on the trigger, a shot from about twelve inches. \"Accidentally shot by his own gun.\" And Cecil was buried."),
]),
("Two strangers from Glasgow", [
("", "inveraray; DOC claim", "It would have ended there. But on the twenty-third of August, two insurance men arrived in Inveraray, to ask the public prosecutor, the Procurator Fiscal, for proof of death. Monson had travelled up with them. He was there to collect."),
("", "inveraray_s; DOC insured", "On the day of the shooting, Monson had shown the factor of the estate a letter about a policy that was never completed. The factor came away believing that Cecil's life was not insured at all. Now the Fiscal learned about the twenty thousand pounds."),
("", "DOC gun swap", "He took the doctor's report, and he took a gun, and he went to see Macmillan. The report was built on a short boy's gun, a twenty-bore. The gun that fired the shot was Monson's own twelve-bore. \"How do you reconcile it?\" the Fiscal asked."),
("", "DOC macmillan; big", "Macmillan took the gun, and tried to point it at the back of his own head. He tried every position he could think of. He could not do it. He had made a mistake, he told the court: he had taken \"moral instead of medical evidence.\" He had believed a gentleman."),
("", "DOC arrest; DOC outlaw", "Monson was arrested on the twenty-ninth of August. He explained the guns by saying that he and Cecil had exchanged them that morning. Scott was hunted across Britain. When he failed to appear for trial, the court declared him an outlaw."),
]),
("Sherlock and Watson", [
("", "littlejohn; DOC exhumation", "Now the Crown needed science, and Edinburgh had the best in the country. Henry Littlejohn was the city's police surgeon, and taught forensic medicine. In September he went to the Isle of Wight, had the grave opened, and brought back part of the skull."),
("", "DOC turf; littlejohn", "He went to Ardlamont too. A month after the shot, a circle of the grass was still stained. He cut it out, tested it, and found that it was blood. He was shown the ditch, where Monson had told the doctor that they found the body. The people who had looked there saw no blood, and not a broken fern."),
("", "bell_face; doyle; DOC letter", "Joseph Bell had worked beside him for years. He was the surgeon who could tell a patient's trade from the wear on his trousers, and he had once taught a student named Arthur Conan Doyle. \"It is most certainly to you,\" Doyle wrote to him in ninety-two, \"that I owe Sherlock Holmes.\""),
("", "ss_title; ss_note; DOC Watson", "And there is a Doctor Watson in the file. Patrick Heron Watson was an army surgeon who had seen gunshot wounds in the Crimean War. Some writers think he lent the character his name. That is a suggestion, not a fact. But both of them were Crown witnesses."),
("", "DOC experiment list", "They worked like men in a detective story. On a private range beside the Water of Leith, with Bell and Watson looking on, a gunmaker named James Macnaughton fired the Ardlamont guns at cards, from further and further away. Then came model heads, lined with clay. And finally, the bodies of the dead."),
("", "bell; DOC distance", "What they looked for was spread. A shotgun fires hundreds of small pellets. Close to the muzzle, they travel like one solid ball. Further off, they scatter. On Cecil's skull, the wound was a single groove, along the bone. Within three feet, they said, his head would have been shattered."),
("", "DOC nine feet; littlejohn", "So the gun had been further away than an arm can reach. Littlejohn found that nine feet gave the closest match. Watson said nine feet. Bell said six to nine. And all of them read the wound the same way: the shot had come from behind, and nearly level."),
("", "plan_line; DOC trees", "Then there were the trees. Beyond the place where Cecil's head had lain, a young rowan was marked by pellets, about six feet up. Behind it were a lime and a beech, marked as well. Macnaughton stretched a tape through all three, and walked backwards along the line."),
("", "plan_line; wood; DOC 22 feet", "It brought him to a gap in the bushes, twenty-two feet from the rowan. He asked a man of Cecil's height to stand where the feet had been, raised a gun, and aimed at the marks. He could not see them. The man's head was in the way."),
]),
("Ten days in Edinburgh", [
("", "edin_castle; edin_north", "The trial opened on the twelfth of December, and it filled the newspapers for ten days. More than a hundred journalists were in the city. The trees themselves were cut down, and carried to Edinburgh as evidence."),
("", "thomson; DOC cross 1", "For Monson stood John Comrie Thomson, and he did not laugh at the scientists. He was polite to them. He asked Doctor Bell whether he had visited the wood. Bell had not. Could a man stumble, and throw the gun behind him? There were, said Bell, \"infinite possibilities.\""),
("", "bell_face; DOC cross 2", "How near could the muzzle have been? Bell thought six feet, or seven, or eight. But he could imagine it as near as four. In a story, the detective is certain. On oath, the real one gave way by two feet. It was honest. And it was just what the defence needed."),
("", "big ANALYSIS; plan_estate", "Look again at those trees. The defence sent a shooting expert, Tom Speedy, to walk through the rest of the wood. He found pellet marks nearly everywhere he went. People had been shooting pigeons there for years. The Crown's surveyor had to admit it: he had not checked the other trees."),
("", "DOC Hay; plan_line", "Then Professor Matthew Hay, of Aberdeen. No one could know, he said, how far a head had scattered the shot on its way to the rowan. As a way to measure the distance, twenty-two feet was \"absolutely worthless.\" The gun could have been fifty feet away, or two."),
("", "DOC falling; wood", "And there was the body. A man shot from behind while he is walking falls forward, on his face. Cecil was found on his back, with his head towards the rowan. Either he had been moved, or the line through the trees was wrong. Monson had always said that they moved him. He could not say from where."),
]),
("The wife's hair and the colonel's ear", [
("", "DOC hair; big", "The experiments became stranger. There were no burns on Cecil's hair, and the Crown said that a close shot would have singed it. The guns had been loaded with a new smokeless powder, called amberite. So Tom Speedy went home, and fired a shot through his wife's hair, from one inch. It did not singe."),
("", "DOC macmillan own report", "The defence had one more expert: Doctor Macmillan himself, in August, before he knew about the money. He had seen the wound when the body was still warm. And he had written that it was \"exactly what I would expect\" from a shot at twelve inches."),
("", "thomson; DOC two reports", "Which Macmillan should a jury believe? The one who knew only the wound, or the one who also knew about the twenty thousand pounds? He said that his tests on sheep's heads had changed his mind, and not the money. The defence did not need him to be lying. It only needed there to be two of him."),
("", "duck_1; DOC Tillard", "Then an old soldier came forward. Colonel George Tillard had heard that the Crown called such an accident impossible, and he knew that it was not. In India, in eighteen seventy-one, he had slipped on some rocks while out shooting. He came round to find both barrels of his gun had gone off."),
("", "DOC Tillard 2; duck_2", "The shot had carried away part of his ear, and cut a trench in the flesh behind it. The line was as nearly level as possible. It was almost the wound in the case. There was a difference: his skin was burned black. But the jury was looking at a man who had shot himself behind the ear, and lived."),
("", "hambrough; DOC Donald", "And one Crown witness had already told the court something about Cecil. James Donald, who was selling the yacht, had met him on a steamer in July. Cecil was explaining how a gun had once gone off in his hand, close past his own head. He had been holding it by the barrel, he said. That was how he usually carried it."),
("", "big ANALYSIS; DOC compare", "So weigh the two sides. On one, four medical men, who could not make the wound happen by accident. On the other, a colonel with the scar, and a dead man who had described the same mistake a few weeks before. Neither proves what happened in the wood. But a jury only has to doubt."),
]),
("Seventy-three minutes", [
("", "DOC motive; thomson", "What about the money? The defence turned to that letter to Mrs Monson. Cecil was twenty. A minor could not sign away his policies by himself. An insurance manager said Monson seemed to know that quite well. If so, Cecil was worth far more to him alive, in May, when he came of age."),
("", "asher; DOC crown", "The Solicitor General, Alexander Asher, called that an excuse. This was a man without a penny, who had claimed the money within a fortnight, and whose friend had tried to bluff the company into paying. Every fact, he told the jury, led to one result."),
("", "judge; DOC charge", "The judge, Lord Kingsburgh, spoke last. The jury must follow the evidence, he said, only as far as they had light. And they must not be pushed along that path by \"any demon\" telling them \"that the prisoner is a bad man, a liar, and a cheat.\""),
("", "judge_face; DOC grief", "He added one thing that was not science at all. The servants had seen Monson that morning. He was crying, and too distressed to give an order. Everyone who saw him, said the judge, had believed that his grief was real. That was in his favour. But they must not put too much upon it."),
("", "edin_princes; DOC clock", "They went out at seven minutes to four, three days before Christmas. They were gone for seventy-three minutes. In Scotland they had three choices: guilty, not guilty, and a third that existed almost nowhere else."),
("", "big NOT PROVEN; edin_grass", "Not proven, on both charges. It was an acquittal, as complete in law as any other. Monson could never be tried for it again. But it was not the same as being believed. He left the dock, and he left the court."),
]),
("Afterwards", [
("", "DOC waxwork; big", "Within weeks, Madame Tussaud's put him on show: a wax figure with a gun, near the Chamber of Horrors. Monson sued. A jury agreed that he had been libelled. Then it told him what his good name was worth. One farthing: a quarter of a penny."),
("", "DOC scott; edin_north", "And the missing man came back. In May, eighteen ninety-four, Edward Scott appeared on stage in an Edinburgh music hall, as part of a conjurer's act. He asked the court to lift the sentence of outlawry. It did. Nobody from the Crown came to object, and he was never tried."),
("", "DOC old bailey", "Four years later, Monson was in the dock again, this time at the Old Bailey. The charge was fraud: a false policy on the life of a young man who had fallen among money-lenders. The jury said guilty. He was sentenced to five years' penal servitude."),
("", "big ANALYSIS; plan_line", "It is tempting to read that backwards, into the wood. We should not. It proves that he cheated an insurance company in the eighteen nineties. It does not prove who fired a gun in eighteen ninety-three. That would be an inference, not a fact from the file. And it is exactly the demon the judge had warned about."),
("", "bell; ss_front", "So why did the real Sherlock Holmes not win? Because Holmes always knows where the body fell. By the time Bell saw the evidence, it had been lifted, washed, dressed and buried. He could read the wound. He could not read the wood. Science arrived a month too late, and nobody had kept the scene."),
("", "DOC abolition; edin_castle", "The verdict outlived everyone in that courtroom. Scotland kept it until our own time. Since the first of January, twenty twenty-six, no new trial there can end with the words \"not proven.\""),
("", "hambrough; house; title", "Cecil Hambrough was buried at Ventnor, on the Isle of Wight. The plate on the coffin said that he died \"from gun accident.\" No court has ever proved anything else. He was twenty years old, and we remember him with respect. This case file is closed. New case files arrive every day on Precinct Archive."),
]),
]
if __name__ == "__main__":
    beats, md, words, n = [], [], 0, 0
    for ch, bs in C:
        md.append(f"\n## Chapter: {ch}\n")
        for _, scr, t in bs:
            n += 1; i = f"{n:02d}"
            words += len(t.split()); md.append(f"**{i}** [ON SCREEN: {scr}]\n\n{t}\n")
            for a, b in RESPELL.items(): t = re.sub(rf"\b{a}\b", b, t)
            beats.append({"id": i, "screen": scr, "text": t})
    json.dump(beats, open(f"{V}/beats.json", "w"), indent=1, ensure_ascii=False)
    head = open(f"{V}/script_head.md").read() if os.path.exists(f"{V}/script_head.md") else ""
    open(f"{V}/script.md", "w").write(head + "\n".join(md))
    print(len(beats), "beats", words, "words")
