"""Graham: the script as data. Writes beats.json (voice) and script.md (reading copy)."""
import json
B=[]
def b(i,screen,text,act=0,turn=None):
    d={"id":i,"screen":screen,"text":" ".join(text.split())}
    if act: d["scene"]="action"
    if turn: d["turn"]=turn
    B.append(d)
A=1
b("01","baggage scale","""The suitcase is too heavy. It is standing on the scale at Denver airport, and the woman who packed it is thirty-seven pounds over the limit.
That will cost her twenty-seven dollars.""",A,"the case is too heavy")
b("02","ticket counter","""So she turns to her son, and Time magazine printed what they said. Thirty-seven pounds. Do you think I'll need all this?""",A)
b("03","the son","""He has carried it in from the car himself. He has put two straps around it. Yes, Mother, he says. I'm sure you will need it.""",A,"he says she will need it")
b("90","PRECINCT ARCHIVE, then the ask","""Welcome to Precinct Archive. If you want one true case a day, straight from the file, like this video and subscribe.""")
b("04","insurance machine, policy","""She pays. And while she is still at the counter, he is busy at a machine in the hall. You put in quarters, and it insures a passenger's life.
Six quarters buy thirty-seven thousand, five hundred dollars. The machine stamps the time on the paper. Sixteen minutes past six.""",A,"he insures her life")
b("05","gate, plane waiting","""The plane should leave at half past six. It doesn't. He stands at the gate with his wife and his little boy, and he waits.
At eight minutes to seven it rolls down the runway and lifts off. The three of them go inside to eat.""",A,"the plane is late")
b("06","coffee shop","""They have only just started when he gets up. He goes to the men's room, and he is sick. Then he comes back, and tries to finish his dinner.""",A,"he is sick")
b("07","cashier","""He is paying the bill when the cashier says, oh, no. He makes a joke. Has she just found out that she is having twins?
No, she says. There has been a plane crash.""",A,"a plane has crashed")
b("08","FBI, Gloria","""Nine days later, the FBI asks him what was in that suitcase. He says he has no idea. The next day they ask his wife.
A Christmas present, she says.""",A,"a present he denies")
b("09","log page, clock","""Forty-four people were on that plane. And there is a page in the FBI's file, typed up after half past one in the morning, on which he gives his reason.
It is not the money. You will hear it, in his own words, before this film is over.""",0,"his own reason, held back")

b("10","farm at dusk","""Seven o'clock that evening. Thirty-five miles north of the airport, among the sugar beet fields, the Hopp family is sitting down to supper.
Conrad Hopp is eighteen. He has three minutes.""",A,"the farm under the flight path")
b("11","fire in the sky","""His father told the newspapers that it sounded like a big bomb going off. He ran outside. There was fire in the sky, right above the cattle yard.
He shouted back to the house to call the fire brigade, because a plane was going to crash. Then he turned around, and it blew up in the air.""",A,"it blows up")
b("12","car across the field","""Conrad and his brother jump into the Chevrolet. They drive straight at it, across the rows of alfalfa, swerving around the things that have come down.""",A)
b("13","the tail","""And there, in the dark, is the tail of an airliner. It is standing almost upright, and there is hardly a dent in it.
Conrad gets close, and he smells something. He knows it from the farm, from clearing old trees. Dynamite.""",A,"he smells dynamite")
b("14","control tower","""In the control tower, they have seen two bright lights fall out of the sky. They call up every aircraft in the area, one after another.
Every one of them answers. All except Flight six two nine.""",A,"one plane does not answer")
b("15","field, morning","""Nobody lived. There were thirty-nine passengers and five crew. The youngest was a baby of thirteen months.
By eight the next morning, all forty-four had been carried out of the beet field.""")
b("16","Alaska, telephone","""One of them was the woman with the suitcase. Her name was Daisie King, and she was on her way to Alaska, to see her daughter and to hunt caribou.
At about eleven that night, her son telephoned his sister in Alaska and told her about the crash. His name was Jack Graham. He was twenty-three.""",0,"the woman with the suitcase")
b("17","road to the field","""And then he went out there. A day or two later, he drove up to the field where his mother had died. They would not let him in.""",0,"he goes to the field")

b("18","grid on the field","""By then the field had been cut into squares. A surveyor had run a line through it, and every scrap of metal got a number, and a place on his map.""")
b("19","craters, tail","""The engines and the nose had buried themselves in the ground. The tail lay a mile and a half behind them. It had come off, the FBI wrote, as though cut with a knife.
The engineers looked for anything that could have broken on its own. They found nothing.""",0,"nothing was broken")
b("20","warehouse","""In a warehouse at the airport, they built the middle of the plane again, out of wood and wire netting, and they hung the pieces back on it. It was a jigsaw puzzle the size of a house.
And when it was done, they could see where it had started. At the back, in hold number four, the metal had been blown outwards.""",0,"blown outwards")
b("21","HO fragment","""Five scraps would not fit anywhere. They belonged to no part of the plane, and to nothing on the cargo list. One of them was red, with two blue letters on it. H, O.
It came from the side of a battery. The brand was called Hot Shot.""",0,"two letters that do not belong")
b("22","luggage room","""So somebody had put a bomb in a bag. That hold had been loaded in Denver. But whose bag was it? And which of forty-four people was supposed to die?""",0,"whose bag?")
b("23","fingerprint files, card index","""The agents went through the lives of all of them. They looked for enemies. They looked for everyone who had booked a seat and not turned up.
And they asked the families one dull question. What did the suitcases look like?""")
b("24","empty place on the floor","""It was a good question. Because what they wanted to know was whose bag had been hit the hardest. Of Daisie King's, next to nothing had come back from the field.""",0,"her case is missing")
b("25","cutting in the handbag","""Her handbag had come through it. She kept newspaper cuttings in there, about the family. One of them was about Jack.
Four years earlier, he had been on the district attorney's list of Denver's most wanted.""",0,"her son was wanted")
b("26","office, cheques, road","""He is nineteen then, and a clerk in an office. He walks out with a pile of blank cheques, fills in forty-two of them for a hundred dollars each,
and cashes them all over the city. He buys a convertible with the money, and he drives.""",A)
b("27","roadblock, Texas","""He gets as far as Lubbock, in Texas. There, the police have closed the road. He sees them, and he does not stop. So they open fire on the car.
When it is over, they find that he was hauling whiskey, and that he had a gun beside him.""",A,"he runs a roadblock")
b("28","mother pays","""He did sixty days in a Texas jail, and came home to five years of probation. His mother had already paid back a good part of the money. He was paying off the rest himself, month by month.
In November of nineteen fifty-five he still owed a hundred and five dollars.""",0,"his mother paid")

b("29","first interview","""On the tenth, the agents had him in. It was all very polite. He was a son who had lost his mother. Had he helped her to pack?
No, she never let anybody do that. Had he put anything in her bags? No.""")
b("30","Gloria, parcel","""Then they went to see Gloria, his wife. She had nothing to hide. On the day that her mother-in-law left, she said, Jack had come home with a parcel,
and he had taken it down to the basement, where his mother was packing. It was wrapped up as a gift. She thought it was a set of tools, for cutting shapes out of sea shells.""",0,"Gloria saw a parcel")
b("31","neighbour","""And somebody had heard more than that. A neighbour of Gloria's parents had it from her mother. He had slipped the present into the suitcase, as a surprise.
And when he heard that a plane was down, he had said three words. That is it.""",0,"three words")
b("32","custom house","""That was gossip, and the agents wrote it down as gossip. But now there was a present, and the one person who said there wasn't was the man who had wrapped it.
On Sunday, the thirteenth of November, they asked him to come in and look at some pieces of luggage.""",0,"they ask him in")

b("33","log page one","""This is what happened in that room. The FBI kept a log, minute by minute, and this is it. Two typed pages.
He comes in at twenty to one, with Gloria. They look at some bits of a brown suitcase, and at a rag of red tartan canvas. Yes, that could be hers.
Gloria goes home to the children. Jack stays.""",0,"the log begins")
b("34","corridor","""They talk about his mother all afternoon. They take him out for a steak sandwich. Then they come back, and they go on talking.""")
b("35","6:40 PM","""At twenty to seven, the tone changes. Roy Moore, the number two of the Denver office, tells him that he is now a suspect. He does not have to say a word.
He can ring a lawyer. The telephone is next to his elbow. He can also get up, and walk out of the door. He stays where he is.""",0,"he is a suspect")
b("36","waivers","""He even signs. They may search his house, his cars, the restaurant, the ranch. By twenty-six minutes past seven, he has given them everything he owns.""")
b("37","three stories: one","""And then they ask him about the present. What present? He had meant to buy one, he says, and never got round to it.""",0,"first story")
b("38","three stories: two","""Then, all right, he did buy it. But he never put it in her suitcase.""",0,"second story")
b("39","three stories: three, From us","""And then it was. Only, it was stolen goods. A stranger had come into the garage where he worked at night, and sold it to him for ten dollars. He was on probation. That was why he had told Gloria to keep quiet.
He draws the box for them. He draws the tools. He shows them what he wrote on the wrapping paper, in the corner. From us.""",0,"third story")
b("40","clock","""Three stories, in one evening, about one parcel. They keep asking him what was in it. Nobody has asked him why. Not yet.""")
b("41","9:16 PM, house","""Sixteen minutes past nine. Across town, the agents are in his house. One takes the bedrooms. One takes the living room. One goes down to the basement.""",A,"across town, the search")
b("42","truck, shells","""In the back of his truck, there is a steel cabinet, and in the cabinet there are shotgun shells. He had said that his mother took those with her.
He had said that he looked for them, and couldn't find them.""",A)
b("43","cedar chest, policy","""A quarter past ten. In the bedroom, on top of a dresser, stands a small cedar chest. Somebody has pushed a piece of paper down to the bottom of it.
It is the policy from the machine. Thirty-seven thousand, five hundred dollars. Payable to Jack. He had told them that he posted it.""",A,"the hidden policy")
b("44","shirt, wire","""Ten to eleven. On a shelf in the closet, there is a tan work shirt with something in the pocket. A little roll of copper wire, with yellow insulation.
It is the kind of wire that comes on a blasting cap.""",A,"the wire in the shirt")
b("45","log 11:06, 11:27","""Six minutes past eleven. Moore walks into the room with the shotgun shells. Twenty-seven minutes past. Moore walks in again, and this time it is about the policy.
Oh, and there is no sticky tape in the car. Hadn't he wrapped the present in the car? Graham says that he must have used it all up.""",A,"the finds come into the room")
b("46","log 11:36, reading","""Eleven thirty-six. An agent begins to read something out. It is a statement, and Gloria has just signed it. Jack did buy a present. He did put it in the suitcase.
And he had told her not to tell anybody, under any circumstances.""",A,"Gloria's statement")
b("47","the sentence","""When the agent has finished, they tell him one more thing. If his wife has lied in this statement, she can be prosecuted for it.""",A,"she can be prosecuted")
b("48","log entries","""Eleven fifty-three. They search his pockets. Eleven fifty-seven. Moore looks in, and leaves. One minute past twelve. Another agent looks in, and leaves.""",A)
b("49","glass of water","""Three minutes past twelve. Graham asks for a glass of water.""",A,"a glass of water")
b("50","12:07","""Seven minutes past twelve. The log says, Graham started oral admission of guilt.""",A,"he starts to talk")

b("51","drive-in, gas","""He does not begin with the plane. He begins with a hamburger place. His mother had built it, and he ran it, and it lost money, and she was always on at him about it.
So one night in September he undid the gas pipe, and let the building fill up. It blew out every window.""",0,"it began with a drive-in")
b("52","truck on the rails","""Then there is his new pickup truck. It stalls on a railway crossing, south of the city. He looks along the line, and there is a train coming.
He could do something about that. He decides to let the train have it. He claims on the insurance, and nobody suspects a thing.""",A,"the truck and the train")
b("53","Medicine Bow headline","""And in October, an airliner flew into a mountain in Wyoming. Sixty-six people died. That one was an accident. But he had the newspaper with him in a bar,
and he wanted to know how you could make a plane do that.""",0,"a real crash gives him the idea")
b("54","line-up, store","""He said that a man in the bar had told him, and had sold him what he needed. The FBI went looking for that man. What they found was a shopkeeper in a mountain town,
who walked along a line of men and picked out Jack Graham. He was the customer who had bought the dynamite.""",0,"the shopkeeper picks him out")
b("55","5:15 PM, house","""So now we can go back. The first of November, a quarter past five. His mother drives ahead in her own car, with Gloria and the boy. She wants to put it in storage while she is away.
Jack will bring the luggage. He waits until they have gone.""",A,"back to the first of November")
b("56","suitcase, timer","""There never was a set of tools. There were twenty-five sticks of dynamite, and a timer that could run for ninety minutes, and no longer. He sets it. He puts it in the big tan suitcase, with her clothes, and he shuts the lid.""",A,"no tools")
b("57","car across Denver","""From that moment, he is in a hurry. He stops at a surplus store for the two straps. Then he picks them up. His mother, his wife, and his little boy.
And they drive across Denver, all four of them, with the suitcase in the back.""",A,"his son is in the car")
b("58","airport, scale","""A quarter past six. He lets them out at the entrance, and parks. He carries the case in. There are about forty-five minutes left. And then the airline says that it is too heavy.""",A,"back at the scale")
b("59","open suitcase question","""Thirty-seven pounds. Do you think I'll need all this? She only had to open it.""",A)
b("60","gate, clock, mountains","""Half past six, and the plane is still on the ground. That was not the plan. He had hoped, he told the FBI, that it would be over the mountains when it happened.
Seven minutes go by. Fifteen. Twenty. He is standing at the gate, with the clock running, and there is nothing he can do about it.""",A,"the plane does not leave")
b("61","flat farmland","""It left twenty-two minutes late. So it did not come down on a mountain, in the snow. It came down on flat farmland, where men could walk in lines and pick up a piece of metal with two letters on it.
Nobody can say for certain what the mountains would have hidden. But he had been counting on them.""",0,"what twenty-two minutes did")
b("62","3:21, photograph","""He signed at twenty-one minutes past three in the morning. They placed him under arrest. And then they took his photograph.""",0,"under arrest")

b("63","law book","""Now they had him, and they had a problem. There was no federal law against blowing up an airliner. Nobody had thought that they would need one.
What they could charge him with was sabotage. For forty-four people, that meant ten years at the most.""",0,"there is no law for this")
b("64","Keating, court","""So the prosecutor in Denver, Bert Keating, took the simplest road there was. He charged Jack Graham with one murder. His mother's.
The other forty-three would not be on the charge sheet.""",0,"one murder, not forty-four")
b("65","Star cutting","""And even that could fail. To ask for the death penalty, Colorado wanted a confession, or direct evidence. Keating said it out loud to the reporters.
Without the confession, I can't send Graham to the gas chamber.""",0,"it all hangs on that night")
b("66","wall photograph","""And by then, Graham had taken it back. He had made it all up, he said. There was a photograph on the wall of the FBI office, of agents digging up explosives in the war. That was where he had got the dynamite from.""",0,"he takes it back")
b("67","school record","""The agents had meanwhile gone back a long way, as far as his school. His father had died when he was three, and his mother had put him in a home for boys. In January of nineteen forty-two, somebody there wrote this down.
Jack spent Christmas at the ranch of his mother and stepfather, where he was given a pony. He returned before his desire to play and ride was satisfied. Adjustment very hard to make.""",0,"the other Christmas present")
b("68","school record June","""And in June. Jack cannot understand why he can't be with his mother. He was ten.
It excuses nothing. But in hundreds of pages, it is the only other Christmas present.""")
b("69","courtroom, widow's seat","""The trial opens in April. Hundreds of people queue in the corridor, and they bring their lunch. But the guard keeps one seat free. Every morning at nine, a young woman comes in and sits down on it, a few feet away from Graham.
Her husband was the pilot. Graham chews gum.""",A,"the pilot's wife")
b("70","Keating v Graham","""On the twenty-seventh, the jury is sent out of the room, and he takes the stand. He only signed, he says, because they were going to arrest Gloria. Keating goes for him.
You mean to tell this court that you assumed responsibility for forty-four deaths, because something was said about your wife going to jail?
Yes, sir.""",A,"the clash")
b("71","report page, analysis","""There is something in that. It is in the FBI's own report: they did tell him that she could be prosecuted. But the report also says that he had been warned, and that the telephone was at his elbow the whole time.
And he had written it down himself, that he was making this statement freely. The judge believed the agents. The jury would hear every word.""",0,"who was telling the truth")
b("72","empty witness chair","""Graham had promised the reporters that he would clear his name. But when the jury was back in its seats, he did not take the stand. They never heard his voice.""",0,"he stays silent")
b("73","verdict","""They were out for a little over an hour. Guilty, and death. Gloria broke down. He bit his lip, and told the reporters that he was innocent.""",0,"guilty")
b("74","affidavit","""And the very next day he signed a paper in his cell. I accept the verdict of the jury, and desire that it be carried out with all convenient speed.
His lawyers appealed all the same. He told the judge that nobody had asked him.""",0,"he wants it done")
b("75","statute","""That July, a new law was signed in Washington. From then on, to bomb an airliner was a crime in every state. It came too late for this one.""")
b("76","doctor's words","""And he had talked to the doctors. He knew that there would be fifty or sixty people on that plane, he told them. It made no difference to him. It could have been a thousand.""",0,"it could have been a thousand")
b("77","1:33 AM","""So why did he do it? Most people say that it was the money. And there is that policy, at the bottom of the chest. But go back to the log, one last time. One thirty-three in the morning.
They ask him. He says that he doesn't know. Was it for the insurance? No. And then a secretary takes this down.""",0,"the reason")
b("78","stenographer's notes","""My reason for causing this plane crash was because I just wanted to end my own life, and I was scared to do it myself. I knew I would be found out.""",0,"his own words")
b("79","analysis","""The authorities, he said, would do it for him. That may have been one more story. He had told them three already that night. And a man who wants to be caught does not hide a policy in a cedar chest.
But it is the only reason he gave them. And when a court was ready to do exactly that, he told it to hurry up.""",0,"true, or a fourth story?")
b("80","prison, January","""On the eleventh of January, nineteen fifty-seven, he walked into the gas chamber. The deputy warden had seen every execution there, twenty-six of them. He said that he had never seen a man so calm.""")
b("81","names, tower","""It took seventy years before there was a stone for the others. It was unveiled in November of twenty twenty-five, at the foot of the old airport tower in Denver. There are forty-four names on it. One of them is Daisie King.
She had asked her son a question. And then she paid the twenty-seven dollars.""",0,"forty-four names")
b("82","question","""He was tried for her, and for her alone. For the other forty-three, nobody was ever convicted. Was that the right thing to do, or did they deserve their own day in court? Tell us what you think.""",0,"the question")
b("83","sign-off","""And subscribe, if you would like to be here when we open the next one. This file is closed.""")

if __name__=="__main__":
    json.dump(B,open("beats.json","w"),indent=1,ensure_ascii=False)
    with open("script.md","w") as f:
        f.write("# The suitcase (Jack Gilbert Graham, United Flight 629, 1955)\n\n**Angle (originality rule 1):** the case told through the FBI's own minute-by-minute log of the night of 13 November 1955, and the reason he gave at 1:33 a.m., which the usual insurance story leaves out.\n\n**Cliffhanger:** raised in beat 09, reopened in 40, answered in 77-79.\n**Analysis passages (rule 2):** 61, 71, 79.\n\n")
        for x in B: f.write(f"**{x['id']}** [ON SCREEN: {x['screen']}]{' *action*' if 'scene' in x else ''}\n{x['text']}\n\n")
    print(len(B),"beats",sum(len(x['text'].split()) for x in B),"words")
