"""Graham: the script as data. Writes beats.json (voice) and script.md (reading copy)."""
import json
B=[]
def b(i,screen,text,act=0,turn=None):
    d={"id":i,"screen":screen,"text":" ".join(text.split())}
    if act: d["scene"]="action"
    if turn: d["turn"]=turn
    B.append(d)
A=1
b("01","baggage scale","""The suitcase is too heavy. It stands on the scale at Denver airport, thirty-seven pounds over the limit. That will cost twenty-seven dollars.""",A,"the case is too heavy")
b("02","ticket counter","""The woman turns to her son. Thirty-seven pounds, she says. Do you think I'll need all this?""",A)
b("03","the son","""He carried it in from the car himself. He put two straps around it. Yes, Mother, he says. I'm sure you will need it.
Nine days later, the FBI will want to know what was in it.""",A,"he says she will need it; what was in it?")
b("90","PRECINCT ARCHIVE, then the ask","""Welcome to Precinct Archive. If you want one true case a day, straight from the file, like this video and subscribe.""")
b("04","insurance machine, policy","""While she is at the counter, he is at a machine in the hall. It sells insurance on a passenger's life, and she has asked him to buy some, he will say. He puts in one quarter for his sister, and one for his aunt.
For himself, he puts in six. That makes thirty-seven thousand, five hundred dollars. The machine stamps the time. Sixteen minutes past six.""",A,"he insures her life")
b("05","gate, plane waiting","""It is the first of November, and the plane should leave at half past six. It doesn't. He waits at the gate with his wife and his little boy. Twenty-two minutes late, it rolls down the runway and lifts off.
The three of them go inside to eat.""",A,"the plane is late")
b("06","coffee shop","""They have only just started when he gets up. He goes to the men's room, and he is sick. Then he comes back, and tries to finish his dinner.""",A,"he is sick")
b("07","cashier","""He is paying the bill when the cashier says, oh, no. He makes a joke. Has she just found out that she is having twins?
No, she says. There has been a plane crash.""",A,"a plane has crashed")
b("08","FBI, Gloria","""Nine days later, the FBI asks him if he put anything in her suitcase. No, he says. The next day, they ask his wife.
A Christmas present, she says.""",0,"a present he denies")
b("09","log page, clock","""Forty-four people were on that plane. In the FBI's file there is a page, taken down after half past one in the morning, on which he says why he did it.
It was not for the money, he says. Those words come last.""",0,"his own reason, held back")
b("10","farm at dusk","""Seven o'clock that evening. Thirty-five miles north of the airport, among the sugar beet fields, the Hopp family is sitting down to supper.
Conrad Hopp is eighteen. He has three minutes.""",A,"the farm under the flight path")
b("11","fire in the sky","""Conrad's father runs outside. It sounded like a big bomb going off, he told the newspapers. There is fire in the sky, right above the cattle yard.
He shouts back to the house to call the fire brigade, because a plane is going to crash. Then he turns around, and it blows up in the air.""",A,"it blows up")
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

b("19","grid, craters, tail","""By then the field had been cut into squares, and every scrap of metal had a number and a place on the map. The nose and the engines had buried themselves in the ground.
The tail lay a mile and a half behind them, and it had come off, the FBI wrote, as though cut with a knife. The engineers went over all of it, for anything that could have broken on its own. They found nothing.""",0,"nothing was broken")
b("20","warehouse","""In a warehouse, they built the middle of the plane again, out of wood and wire netting, and they hung the pieces back on it. The metal had been blown outwards. It had started at the back, in hold number four.""",0,"blown outwards")
b("21","HO fragment","""Five scraps would not fit anywhere. They belonged to no part of the plane, and to nothing on the cargo list. One of them was red, with two blue letters on it. H, O.
It came from the side of a battery. The brand was called Hot Shot.""",0,"two letters that do not belong")
b("22","luggage room","""Somebody had put a bomb in a bag. That hold had been loaded in Denver. But whose bag was it, and which of the forty-four was supposed to die?""",0,"whose bag?")
b("23","fingerprint files, card index","""The agents went through the lives of all of them. And they asked every family what the suitcases had looked like. The bag that was nearest to the bomb would be the one with the least left of it.""",0)
b("24","empty place on the floor","""Of Daisie King's, they found a few small bits. Of the things that she had packed in it, almost nothing.""",0,"her case is missing")
b("25","cutting in the handbag","""Her handbag had come through. She kept newspaper cuttings in there, about the family, and one of them was about Jack.
Four years earlier, he had been on the district attorney's list of Denver's most wanted.""",0,"her son was wanted")
b("26","office, cheques, road","""That was in nineteen fifty-one. He was nineteen, and a clerk in an office. He walked out with a pile of blank cheques, filled in forty-two of them for a hundred dollars each,
and cashed them all over the city. He bought a convertible with the money, and he drove.""",A)
b("27","roadblock, Texas","""He got as far as Lubbock, in Texas. There, the police had closed the road. He saw them, and he did not stop, and they opened fire on the car.
When it was over, they found that he was hauling whiskey, and that he had a gun with him.""",A,"he runs a roadblock")
b("28","mother pays","""His mother paid back a good part of the money, and the judge let him off with probation. He was still on probation when her plane came down.""",0,"his mother paid")
b("67","school record","""The file goes back further than that, to a home for boys. His father had died when he was three, and his mother had put him there. In January of nineteen forty-two, somebody wrote this down about him.
Jack spent Christmas at the ranch of his mother and stepfather, where he was given a pony. He returned before his desire to play and ride was satisfied. Adjustment very hard to make.""",0,"a boy and a Christmas present")
b("68","school record June","""There is one more line, from June, when he was ten years old. Jack cannot understand why he can't be with his mother, who showers him with attention during vacations.""",0)
b("29","first interview","""Nine days after the crash, they had him in to talk, as a son who had lost his mother. Had he helped her to pack? No, she never let anybody do that. Had he put anything in her bags? No.
She had packed a lot of shotgun shells, he said, for the hunting. Perhaps they wanted to know that.""",0)
b("30","Gloria, parcel","""The day after, they went to see Gloria, his wife. On the day that her mother-in-law left, she said, Jack had come home with a parcel,
and had taken it down to the basement, where his mother was packing. It was wrapped up as a gift. She thought it was a set of tools, for cutting shapes out of sea shells. For Christmas.""",0,"Gloria saw a parcel")
b("31","neighbour","""Gloria's mother knew about it too, and she had told a neighbour. Jack had slipped the present into the suitcase, as a surprise.
And when he heard that a plane was down, he had said three words. That is it.""",0,"three words")
b("32","custom house","""It was only gossip, at third hand. But his wife said that there was a present, and he had never mentioned one.
On the Saturday, they telephoned. Would he come in, and look at some pieces of luggage? He came the next day. It was the thirteenth of November.""",0,"they ask him in")
b("33","log page one","""The FBI kept a log of that day, and this is it. He comes in at twenty to one, with Gloria. They look at some bits of a brown suitcase, and at a rag of red tartan canvas. Yes, that could be hers.
Gloria goes home to the children, and Jack stays. He is there to help.""",0,"the log begins")
b("34","corridor","""In the middle of the afternoon they take him out for a steak sandwich, and he comes back with them of his own accord.""",0)
b("35","6:40 PM","""At twenty to seven, Roy Moore, the number two of the Denver office, tells him that he is now a suspect. He does not have to say a word.
He can ring a lawyer. The telephone is next to his elbow. He can also get up, and walk out of the door. He stays where he is.""",0,"he is a suspect")
b("36","waivers","""He even signs. They may search his house, his cars, the restaurant, the ranch. At twenty-six minutes past seven, he puts down the pen.""",0)
b("37","three stories: one","""They have already asked him about the present. What present? He had meant to buy one, he had said, and never got round to it.""",0,"first story")
b("38","three stories: two","""Then, all right, he did buy it. But he never put it in her suitcase.""",0,"second story")
b("39","three stories: three, From us","""Then, yes, it was in the suitcase, but it was stolen goods. A stranger had come into the garage where he worked at night, and sold it to him for ten dollars. He was on probation. That was why he had told Gloria to keep quiet.
He had wrapped it himself, in the car, with a roll of sticky tape from the glove box. He shows them what he wrote on the paper, in the corner. From us.""",0,"third story")
b("40","clock","""That makes three stories in one evening, about one parcel. They keep asking him what was in it. They have not got round to why.""",0)
b("41","9:16 PM, house","""Sixteen minutes past nine. Across town, the agents are in his house. One takes the bedrooms. One takes the living room. One goes down to the basement.""",A,"across town, the search")
b("42","truck, shells","""One of them climbs into the back of his truck, and opens a steel cabinet. It is full of shotgun shells. Those were supposed to have gone to Alaska with his mother.""",A,"the shells never left")
b("43","cedar chest, policy","""A quarter past ten. In the bedroom, on top of a dresser, stands a small cedar chest. An agent lifts out what is in it, and underneath there is a piece of paper.
It is the policy from the machine. Thirty-seven thousand, five hundred dollars. Payable to Jack. He had told them that he posted it.""",A,"the hidden policy")
b("44","shirt, wire","""Ten to eleven. An agent is going through the clothes in the closet. In the pocket of a tan work shirt, he feels something. It is a little roll of copper wire, with yellow insulation.
It is the kind of wire that comes on a blasting cap.""",A,"the wire in the shirt")
b("45","log 11:06, 11:27","""Six minutes past eleven. Moore walks into the room with the shotgun shells. Twenty-one minutes later he walks in again, and this time it is about the policy.
And by the way, he says, there is no sticky tape in your car. Graham says that he must have used it all up.""",A,"the finds come into the room")
b("46","log 11:36, reading","""Eleven thirty-six. An agent begins to read something out. It is a statement, and Gloria has just signed it. Jack did buy a present. He did put it in the suitcase.
And he had told her not to tell anybody, under any circumstances.""",A,"Gloria's statement")
b("47","the sentence","""When the agent has finished, they tell him one more thing. If his wife has lied in this statement, she can be prosecuted for it.""",A,"she can be prosecuted")
b("48","log entries","""Eleven fifty-three. They search his pockets. Eleven fifty-seven. Moore looks in, and leaves. One minute past twelve. Another agent looks in, and leaves.""",A)
b("49","glass of water","""Three minutes past twelve. Graham asks for a glass of water.""",A,"a glass of water")
b("50","12:07","""Seven minutes past twelve. The log says, Graham started oral admission of guilt.""",0,"he starts to talk")
b("51","drive-in, gas","""He does not begin with the plane. He begins six months earlier, with a hamburger place. His mother had built it, and he ran it, and it lost money, and she was always on at him about it.
So one night in September he undid the gas pipe, and let the building fill up. It blew out every window.""",0,"it began with a drive-in")
b("52","truck on the rails","""After that, it was the truck. His new pickup had stalled on a railway crossing, south of the city. He looks along the line, and there is a train coming.
He could do something about that. He decides to let the train have it. He claims on the insurance, and nobody, he says, suspected a thing.""",A,"the truck and the train")
b("53","Medicine Bow headline","""In October, he told them, he was sitting in a bar with a newspaper. An airliner had flown into a mountain in Wyoming, and sixty-six people were dead. It was an accident. But the man next to him said that it was easy to make a plane do that. And Graham asked him how.""",0,"a real crash gives him the idea")
b("54","line-up, store","""The man sold him what he needed, he said, and wanted half of the insurance. No such man was ever put on trial. But the FBI did find a shopkeeper in a small mountain town,
who walked along a line of men and picked out Jack Graham. He was the customer who had bought the dynamite.""",0,"the shopkeeper picks him out")
b("55","5:15 PM, house","""This is what he told them about the first of November. It is a quarter past five. His mother drives ahead in her own car, with Gloria and the boy, to put it in storage while she is away.
Jack will bring the luggage. He waits until they have gone.""",A,"what he told them about that day")
b("56","suitcase, timer","""There never was a set of tools. There were twenty-five sticks of dynamite, and a timer. Ninety minutes, he said, was the most that it could do. He sets it. He puts it in the big tan suitcase, with her clothes, and he shuts the lid.""",A,"no tools")
b("57","car across Denver","""From that moment, he is in a hurry. He stops at a surplus store for the two straps. Then he picks them up. His mother, his wife, and his little boy.
And they drive across Denver, all four of them, with the suitcase in the back.""",A,"his son is in the car")
b("58","airport, scale","""At the airport, he lets them out at the entrance, and parks. He carries the case in. There is less than an hour left on it. And then the airline says that it is too heavy.""",A,"back at the scale")
b("59","open suitcase question","""Thirty-seven pounds. Do you think I'll need all this? She only had to open it.""",0)
b("60","gate, clock, mountains","""Half past six, and the plane is still on the ground. That was not the plan. He had hoped, he told the FBI, that it would be over the mountains when it happened.
Seven minutes go by. Fifteen. Twenty. He is standing at the gate, with the clock running, and there is nothing he can do about it.""",A,"the plane does not leave")
b("61","flat farmland","""It left twenty-two minutes late. So it did not come down on a mountain, in the snow. It came down on flat farmland, where men could walk in lines and pick up a piece of metal with two letters on it.
What the mountains would have hidden, nobody can say. He had only told them that he hoped for them.""",0,"what twenty-two minutes did")
b("62","3:21, photograph","""He signed at twenty-one minutes past three in the morning. They placed him under arrest, and they took his photograph. They had asked him why by then, and he had answered. That answer is on another sheet.""",0,"under arrest")
b("63","law book","""For forty-four deaths, the most that he could get in a federal court was ten years, for sabotage. There was no federal law against blowing up an airliner. Congress only wrote one the next summer.""",0,"there is no law for this")
b("64","Keating, court","""So the prosecutor in Denver, Bert Keating, took the simplest road there was. He charged Jack Graham with one murder, his mother's. The other forty-three would not be on the charge sheet.""",0,"one murder, not forty-four")
b("65","Star cutting","""Keating told the reporters that he might still not get the death penalty. Without the confession, he said, I can't send Graham to the gas chamber.""",0,"it all hangs on that night")
b("66","wall photograph","""Within days, Graham took the confession back. He told a doctor that he had made it all up. There was a photograph on the wall of the FBI office, of agents digging up explosives in the war. That was where he had got the dynamite from.""",0,"he takes it back")
b("76","cell, doctor","""In February, a guard heard something in his cell, and was just in time to save his life. And after that, he told the doctors that it was true after all.
He had known that there would be fifty or sixty people on that plane. It made no difference to him, he said. It could have been a thousand.""",0,"it was true after all")
b("69","courtroom, widow's seat","""The trial opens in April. Hundreds of people queue in the corridor, and they bring their lunch. But the guard keeps one seat free. Every morning at nine, a young woman comes in and sits down on it, a few feet away from Graham.
Her husband was the pilot. Graham chews gum.""",0,"the pilot's wife")
b("70","Keating v Graham","""On the twenty-seventh, the jury is sent out of the room, and he takes the stand. He only signed, he says, because they were going to arrest Gloria. Keating goes for him.
You mean to tell this court that you assumed responsibility for forty-four deaths, because something was said about your wife going to jail?
Yes, sir.""",A,"the clash")
b("71","report page, analysis","""The FBI's own report says that they did tell him she could be prosecuted. It also says that he was free to leave, and he had written it down himself, that he was making this statement voluntarily.
Each side had a piece of paper. The judge believed the agents, and the jury would hear every word.""",0,"who was telling the truth")
b("72","empty witness chair","""Graham had promised the reporters that he would clear his name. But when the jury was back in its seats, he did not take the stand. He never gave evidence in front of them.""",0,"he stays silent")
b("73","verdict","""They were out for a little over an hour. Guilty, and death. Gloria broke down. He bit his lip, and told the reporters that he was innocent.""",0,"guilty")
b("74","affidavit","""And the very next day he signed a paper in his cell. I accept the verdict of the jury, and desire that it be carried out with all convenient speed.
His lawyers appealed all the same. He told the judge that nobody had asked him.""",0,"he wants it done")
b("77","1:33 AM","""So why did he do it? He stood to inherit, and he had hidden that policy. On the night itself, the man in charge of the interview rang Washington, and somebody made a note. Graham did this in order to collect the insurance.
But now look at the log again. One thirty-three in the morning. They ask him once more. Was it for the money? No, he says. He doesn't know why. And then a secretary takes this down.""",0,"two reasons in one night")
b("78","stenographer's notes","""I would like to state that my reason for causing this plane crash was because I just wanted to end my own life, and I was scared to do it myself. I knew I would be found out. And my life would be ended, because of what I did. If it was not found out, I intended to tell somebody.""",0,"his own words")
b("79","analysis","""That makes two reasons, in one night. It could be one more story. He had hoped for the mountains, and even after the verdict he was telling reporters that he was innocent.
But there is also that night in the cell. And there is the paper he signed, asking them to get on with it.
On one page of this file, a boy is sent back before he has finished with his pony. On another, a man says that he has a present for his mother. The file draws no line between them, and nor can we.""",0,"true, or a fourth story?")
b("80","prison, January","""On the eleventh of January, nineteen fifty-seven, he walked into the gas chamber. The deputy warden had seen every execution there, twenty-six of them. He said that he had never seen a man so calm.""")
b("81","names, tower","""It took seventy years before there was a stone for them. It was unveiled in November of twenty twenty-five, at the foot of the old airport tower in Denver. There are forty-four names on it. One of them is Daisie King.
She had asked her son a question. And then she paid the twenty-seven dollars.""",0,"forty-four names")
b("82","question","""He was tried for her, and for her alone. For the other forty-three, nobody was ever convicted. Should he have answered for all of them, or is one enough?""",0,"the question")
b("83","sign-off","""If you would like to be here when we open the next one, subscribe. This file is closed.""",0)
if __name__=="__main__":
    json.dump(B,open("beats.json","w"),indent=1,ensure_ascii=False)
    with open("script.md","w") as f:
        f.write("# The suitcase (Jack Gilbert Graham, United Flight 629, 1955)\n\n**Angle (originality rule 1):** the case told through the FBI's own minute-by-minute log of the night of 13 November 1955, and the reason he gave at 1:33 a.m., which the usual insurance story leaves out.\n\n**Cliffhanger:** raised in beat 09, reopened in 40 and 62, answered in 77-79.\n**Analysis passages (rule 2):** 61, 71, 79.\n\n")
        for x in B: f.write(f"**{x['id']}** [ON SCREEN: {x['screen']}]{' *action*' if 'scene' in x else ''}\n{x['text']}\n\n")
    print(len(B),"beats",sum(len(x['text'].split()) for x in B),"words")
