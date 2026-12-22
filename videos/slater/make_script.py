"""Slater: single source for the narration. Writes beats.json (with TTS respellings) and script.md. Run from repo root."""
import json, os, re
V = os.path.dirname(os.path.abspath(__file__))
RESPELL = {"Gilchrist": "Gilkrist", "Aitchison": "Aytchison", "MacBrayne": "MacBrain", "Alexander Ure": "Alexander Yoor", "Ayr": "Air", "Peterhead": "Peter-head", "Lambie": "Lamby", "Lusitania": "Loositania"}
C = [  # (chapter title, [(id, on-screen note, text), ...])
("Two answers", [
("01", "hall_east; DOC New York evidence", "\"I never saw his face.\" A housemaid said that on oath, in New York, in January nineteen-oh-nine. Some fourteen weeks later, in Edinburgh, she was asked about the same man, and the same moment. \"I did see his face,\" she said."),
("02", "slater; court; DOC sentence", "Between those two answers stood a man called Oscar Slater. If she had seen his face in that hallway, he was a murderer, and he would hang. If she had not, the case against him was one short-sighted neighbour and a fourteen-year-old girl in the rain."),
("03", "doyle_1; DOC reward; title card", "The jury believed the housemaid. It took nineteen years, a dismissed detective, and the man who invented Sherlock Holmes to get that verdict set aside. So what did the jury never hear? This is Precinct Archive."),
]),
("Ten minutes", [
("04", "argyle; street; map-like card", "Glasgow, Monday the twenty-first of December, nineteen-oh-eight. Four days before Christmas, dark, and raining. In a respectable street west of the city centre, West Princes Street, a woman of eighty-two was sitting at home by the fire."),
("05", "gilchrist; DOC card", "Her name was Marion Gilchrist. She had lived in the flat for more than thirty years, with one servant. She had never married, and she had one passion that worried her: jewellery. About three thousand pounds' worth, much of it hidden among the clothes in her wardrobe."),
("06", "stair_door; DOC locks", "She was afraid of being robbed. The front door had two extra locks. And she had an arrangement with the Adams family, who lived below. If she ever needed help, she would knock on the floor."),
("07", "hall_west; DOC timeline", "At about seven that evening the maid, Helen Lambie, twenty-one years old, went out for a newspaper. She locked the door behind her. She would be gone about ten minutes."),
("08", "dining_west; DOC Adams", "Downstairs, Arthur Adams and his sisters heard a thud. Then three knocks on the ceiling. Adams went up without stopping for his glasses. He rang the bell, hard, three times. From inside came a sound, he said, as if someone was chopping sticks."),
("09", "stair_door detail; hall_east", "He thought it was the maid at work in the kitchen, and went back down. His sisters sent him up again. He was at the door, his hand on the bell, when Helen Lambie came up the stairs behind him with the newspaper."),
("10", "hall_west; hall door detail; DOC greased lightning", "She turned her keys. The gas was lit in the hall. And out of the bedroom walked a man. He passed the maid. He came towards Adams quite pleasantly, as if he meant to speak. Then he was through the door and down the stairs, like greased lightning."),
("11", "dining_east; hearth crop", "Lambie did not cry out. She looked in the kitchen. She looked in the bedroom. Only when Adams asked, \"Where is your mistress?\" did she open the dining-room door. Marion Gilchrist lay by the fireplace. She had been beaten to death."),
("12", "bedroom; DOC what was taken", "In the bedroom, the stranger had lit the gas with his own matches and left the box behind. A wooden box of private papers had been broken open, and the papers were scattered over the floor. Rings, a gold watch and a bracelet lay in full view. By the maid's account, one thing was gone: a diamond brooch, shaped like a crescent."),
("13", "ANALYSIS card; stair_door", "Consider what that room says. A burglar who ignores gold, and searches papers. And a front door with extra locks that nobody had forced. Miss Gilchrist, the maid would say in New York, must have opened it herself. That does not name anyone. But it does ask a question: whom would she have let in?"),
]),
("The wrong brooch", [
("14", "DOC two descriptions", "By the next morning the police had a description, from Adams and Lambie together. A man of twenty-five to thirty. Slim. Clean-shaven. A light grey overcoat, and a dark cloth cap. \"Cannot be further described.\""),
("15", "street; DOC Barrowman", "Two days later came a third witness. Mary Barrowman, fourteen, a message girl. A man had run out of the building, she said, and knocked against her in the dark. Tall, thin, clean-shaven. A fawn waterproof coat, a round tweed hat, and a nose turned to one side."),
("16", "DOC two men", "The clothes did not match. So the police, sensibly, told their stations to look for two different men. Hold on to that, because the two men were about to become one."),
("17", "buchanan; DOC McLean", "On Christmas Day a cycle dealer walked into the police office. A man he knew from a gambling club, a German Jew he called Oscar, had been trying to sell a pawn ticket. It was for a diamond crescent brooch."),
("18", "slater; DOC names", "Oscar Slater was thirty-six. He had been born in Germany, and had left to avoid the army. He was a gambler, he ran card clubs, and he used false names as other men use hats. His doorplate said Anderson, dentist. There was not one dental tool in the flat."),
("19", "royal st; DOC 25 dec", "That night, police went to his flat. He had gone. With nine trunks and a French companion, Andrée Antoine, he had taken the evening train to Liverpool. The next day the two of them sailed for New York, on the Lusitania."),
("20", "lusitania_2; DOC brooch", "It looked like flight. But within days detectives had found the brooch itself, in the pawnshop. It had been there since the eighteenth of November. That was five weeks before the murder. It had never belonged to Marion Gilchrist."),
("21", "BIG word; lusitania_4; footage ship", "The only thing that connected Oscar Slater to the crime was gone. The police did not call off the chase. They offered a reward of two hundred pounds, and cabled New York. When the Lusitania docked, on the second of January, he was arrested."),
]),
("The corridor", [
("22", "footage ellis; lusitania_3", "To bring him back, Scotland had to persuade an American court. And without a brooch, that left only faces. So the police put their three witnesses on a ship: Adams, Lambie, and the girl, Barrowman. The two girls shared a cabin for twelve days."),
("23", "DOC cabin", "In all that time, they later swore, they never once discussed what the man looked like. By now their descriptions had moved. The maid's grey overcoat had become a fawn waterproof. Her cloth cap had become a tweed hat, like the one the girl had seen."),
("24", "DOC corridor; footage ny", "On the twenty-sixth of January the witnesses were waiting in the corridor outside the courtroom. Slater was brought past them between two United States marshals. Both girls, the police said, exclaimed at once that he was the man."),
("25", "DOC Pinckley; slater", "Nineteen years later one of those marshals crossed the Atlantic to say what he had seen. Slater, he swore, was handcuffed to him. And as they passed, the lawyer acting for the prosecution had pointed, and asked, \"Is that the man?\""),
("26", "hall_east; DOC walk", "Then, in court, Slater's lawyer asked the maid how she knew him. By his walk, she said. Not his face. \"I could not tell his face,\" said Helen Lambie. \"I never saw his face.\""),
("27", "ANALYSIS; DOC three", "It is worth weighing what was left. Adams was careful. He had not been wearing his glasses, and he would only ever say that Slater resembled the man. The maid had gone by a walk. The girl had seen a stranger for a moment, running, in the dark. Slater's American lawyer told him to stay and fight extradition."),
("28", "footage ship; lusitania_3; slater", "He did not wait to find out. Slater gave up the fight and agreed to go home and face the charge. \"I came over to defend my right,\" he would tell the judge. It was his own decision. What would it cost him?"),
]),
("Eleven Scotsmen", [
("29", "argyle; DOC parade", "In Glasgow, in February, the police held an identification parade. Slater was dark, broad, with a black moustache and a strong foreign accent. They stood him in a line with eleven other men. Two were railway officials. Nine were policemen in plain clothes. All of them were Scots."),
("30", "DOC Trench cross; slater", "At the trial, his counsel asked a detective about it. Did any of the others look like the prisoner? \"None of them resembled Slater.\" Would it not be fairer to choose men who did? \"It might be the fairest way,\" said the detective, \"but it is not the practice in Glasgow.\""),
("31", "street; DOC photo", "And there was more. The witnesses had already been shown his photograph, or had seen it in the newspapers. Neighbours who remembered a man loitering in the street that winter now picked him out too. Twelve of them. One had even spoken to the loiterer, and noticed nothing foreign about his voice."),
("32", "hammer; DOC card of tools", "His trunks were opened. Inside, among his folded suits, was a small hammer. He had bought it in November, on a card of household tools that cost half a crown. This, the Crown would say, was the weapon."),
("33", "hammer crop; DOC Littlejohn; glaister", "Forty to sixty blows, their own experts said, from this hammer. Yet the experts could find no blood on it. None on his waterproof coat either. One of the Crown's doctors admitted that he would have expected a heavier weapon."),
("34", "dining_east chair; DOC Dr Adams", "The first doctor to reach the body, John Adams, had another view. He believed that the weapon was the leg of a chair, which stood beside her, marked with blood. He was never called to give evidence, and the jury never heard what he thought."),
]),
("Four days in Edinburgh", [
("35", "court; guthrie", "The trial opened in Edinburgh on the third of May, nineteen-oh-nine. This photograph was taken in the courtroom. Slater could have faced death on evidence like this in any year. But what sank him was a question about something else: what kind of man was he?"),
("35b", "DOC alibi; royal_infirmary/buchanan", "His defence was simple. At twelve minutes past six that evening he had sent a telegram from the Central Station. At half past six he left a billiard room, saying that he was going home to dinner. Antoine and their maid both swore that he dined with them at seven, as usual. The jury, his lawyers would later say, was told that it could not rely on people of that kind."),
("36", "court crop; DOC Ure", "Alexander Ure, the Lord Advocate, led for the Crown. He spoke for about two hours, without a note. The jury, he promised, would see how the prisoner came to know about the old lady's jewels. He never told them. There was no evidence that Slater had ever heard her name."),
("37", "DOC flight", "He told them that Slater had fled on the very day his name was in the newspapers. That was wrong. The police first heard of Slater that evening, and his name was not printed until he was at sea. Friends had known for weeks that he planned to go to America."),
("38", "DOC character; court", "And he told them that the prisoner lived on the earnings of women. One witness had said that he had heard so. It had nothing to do with the murder. But the Lord Advocate said that it removed a difficulty: a man like that could do a thing like this."),
("39", "guthrie; DOC charge", "Then the judge, Lord Guthrie, addressed the jury. Slater's life, he said, had been \"a living lie\". And then he said this. \"A man of that kind has not the presumption of innocence in his favour which is a form in the case of every man, but a reality in the case of the ordinary man.\""),
("40", "guthrie face; BIG; ANALYSIS", "Listen to that again. The rule that protects everyone who stands in a dock was, for this man, only a form. The judge did add that the Crown must still prove its case. No objection was taken. It would be nineteen years before a court ruled on that sentence."),
("41", "court; DOC verdict tally", "The jury was out for an hour and ten minutes. In Scotland there are fifteen jurors, and a majority is enough. Nine voted guilty. Five voted not proven. One voted not guilty. If two of those nine had changed their minds, he would have walked free."),
("42", "slater face; DOC dock", "\"My lord, may I say one word?\" the prisoner asked. \"I came over from America, knowing nothing of the affair, to Scotland to get a fair judgment.\" And then, \"You are convicting an innocent man.\" The judge put on the black cap. The date was fixed for the twenty-seventh of May."),
]),
("The reprieve", [
("43", "argyle1860; DOC petition", "The city that had wanted him hanged now began to doubt. More than twenty thousand people signed a petition. On the twenty-fifth of May, two days before the execution, the sentence was commuted to penal servitude for life. No reason was ever given. He was sent to Peterhead, to break granite."),
("44", "DOC reward; street", "The reward was shared out. Mary Barrowman, the message girl, was given a hundred pounds, half of it."),
("45", "doyle_2; doyle book title", "The next year an Edinburgh lawyer published the whole trial, word for word. One of its readers was Sir Arthur Conan Doyle. In nineteen-twelve he answered with a small book of his own, The Case of Oscar Slater. He had never met the man."),
("46", "doyle_3; bedroom; DOC paper", "But he read the evidence as Sherlock Holmes might have done. He started with the box of papers. What if the murderer had not come for jewels at all? What if he came for a document, a will perhaps, and took the brooch as a blind? That was a theory, not a proof. The Scottish Office replied that nothing would be done."),
]),
("The detective's secret", [
("47", "DOC Trench medal; argyle", "There was one more man who could not let it go, and he was inside the police. Detective Lieutenant John Thomson Trench had twenty-one years' service, and a King's medal. He had worked on the Gilchrist murder from the start. He had even been in charge of the witnesses at that line-up."),
("48", "DOC Broughty Ferry", "In nineteen-twelve, he was lent to the police at Broughty Ferry, where another elderly woman had been killed. Five honest witnesses picked out the same stranger. Trench checked the man's story. On the day of the murder he had been in Antwerp, pawning his waistcoat. A pawn ticket had ruined Slater. This one saved a life."),
("49", "DOC Trench statement; hall_west", "In nineteen-fourteen, with a letter from the Secretary for Scotland that he took as permission, Trench told what he knew. On the night of the murder, he said, Helen Lambie had run to a relative of the dead woman, and had named the man she saw in the hall. A visitor to the house. It was not Oscar Slater."),
("50", "DOC A.B.; dining_west", "The official papers hid that name. They printed two letters instead: A, B. The relative denied the story. So did Lambie. So did Trench's superiors, who said they had looked into the man and cleared him. No charge was ever brought against anyone else, and this film will not guess at a name."),
("51", "DOC MacBrayne; buchanan", "But that inquiry, held in private, with nobody on oath, turned up something harder. Duncan MacBrayne, a grocer's assistant, knew Slater as a customer. At a quarter past eight on the night of the murder, he had seen him standing calmly at his own front door. The police had known that before the trial. The defence had not."),
("51b", "ANALYSIS; DOC tally not heard", "So count what fifteen jurors were never told. That the first doctor blamed a chair, not a hammer. That a grocer saw Slater at his own door. That a schoolteacher, Agnes Brown, saw two men running, not one, and in another direction, though she believed that one of them was Slater. And that a detective believed the maid had named somebody else."),
("52", "DOC conclusion; BIG dismissed", "The Secretary for Scotland announced that he saw no reason to interfere. Slater stayed in prison. And Trench was dismissed, for giving police information to outsiders. It cost him his career and his pension. He joined the army. In nineteen-fifteen, the day before his regiment was due to leave for Gallipoli, police arrested him for handling stolen goods."),
("53", "DOC acquittal", "The judge at that trial told the jury to acquit. Trench had acted, he said, with the full knowledge of his superiors. He served until the end of the war, and died in nineteen-nineteen, aged fifty. He never knew how it ended."),
]),
("A message from Peterhead", [
("54", "prison; DOC message; doyle_4", "In February nineteen twenty-five, a prisoner named William Gordon was released from Peterhead. He carried out a scrap of paper, hidden, the story goes, beneath his false teeth. It was from Slater, and it was meant for Conan Doyle. It begged him to make one more effort."),
("55", "DOC 1927; newspaper style; park title", "Doyle did. In nineteen twenty-seven a journalist, William Park, set out Trench's evidence in a book, and the newspapers took it up. One of them traced Mary Barrowman. She had only ever meant that Slater was very like the man, she said. She had been made to rehearse her evidence every day for a fortnight."),
("56", "DOC release; footage; slater", "On the fourteenth of November, at three in the afternoon, the gates of Peterhead opened. Slater had been in custody for almost nineteen years. \"I am tired,\" he told the reporters. \"I want rest. I want rest.\" He was free. He was still, in law, a murderer."),
("57", "court; doyle_4; DOC", "Parliament had to pass a special Act before a court could hear him. In July nineteen twenty-eight, he sat among the public, in the same courtroom where he had been condemned. Conan Doyle was there too. He saw, he wrote, \"one terrible face\", terrible \"for the brooding sadness that is in it\"."),
("57b", "DOC Lambie; hall_east", "One person was missing. Helen Lambie had married, and emigrated to America. A Sunday newspaper had printed a statement, said to be hers, that she had known the man in the hall all along. She never confirmed it on oath. The court was ready to hear her. She was found, and she declined to come."),
("58", "DOC judgment; slater1928", "Five judges gave their answer on the twentieth of July. The jury's verdict had not been unreasonable. The evidence that had been held back gave him no ground of complaint. The marshal from New York changed nothing. Slater leaned forward, his hand behind his ear, straining to hear. To a man watching him, it was plain that he thought he had lost."),
("59", "guthrie; DOC set aside; BIG", "Then came the last point. That sentence, about the presumption of innocence. It was, the court said, a clear misdirection in law. The judgment \"should be set aside\". Not because of the brooch, or the corridor, or the line-up. Because a judge had told a jury that this man deserved less protection than another."),
]),
("What the photograph shows", [
("60", "dining_east hearth; DOC handprint", "One thing in this file was never tested. The trial's editor owned a police photograph of that fireplace. On the back of the chair, he wrote, was plainly to be seen the print of a hand, possibly bloody. It was, he thought, before the days of fingerprints."),
("61", "ANALYSIS; DOC 1905", "That is not quite right. Three years before, in London, a thumbprint had hanged two brothers for the Deptford murders. Could that hand have named a killer, or cleared Slater in a week? We cannot know. It is an inference, not a fact from the file. But nobody told the jury there was a hand."),
("62", "slater1928; DOC after", "Slater was given six thousand pounds, and quarrelled with Conan Doyle over who should pay the lawyers. They never made it up. He settled in Ayr, by the sea, married, and mended antiques. His two sisters, in Germany, were murdered in the Holocaust. He died in nineteen forty-eight."),
("63", "gilchrist; street; title", "The murder of Marion Gilchrist has never been solved. She was eighty-two, she was careful, and she opened her own door. John Trench never got his old post back. We remember them both with respect. This case file is closed. New case files arrive every day on Precinct Archive."),
]),
]
if __name__ == "__main__":
    beats, md, words = [], [], 0
    n = 0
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
