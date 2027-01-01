"""The script of 'little'. python3 script_src.py -> beats.json + script.md. Fields: id | screen | flags (a = action, r = his real recorded voice) | turn | text"""
import json, os
S = r'''
01|road|a|a woman who must not move|She is lying at the side of a road, and she must not move. A man has just pushed her out of his car. He thinks that she is dead. If he sees her move, he will come back and finish it.
02|road, clock|a||So Laurie Barros, who is twenty-two, lies there and listens. Ten minutes. Is he gone? She said later that she listened, and listened, and listened. Twenty minutes. She still does not get up.
03|road|a|nobody stops|After half an hour she stands. A car comes past with two people in it. They look at her, and they drive on.
90|the name, the ask|||Welcome to Precinct Archive. There is a new true case here every day. If you want to be here for the next one, like this video and subscribe.
04|description|a|she tells|Hours later, a friend tells her to go to the police. So she does, and she gives them everything she has. His face. His car. The exact place.
05|the lot at night|a|back to the same place|A month later, just before five in the morning, two patrol officers turn in at that place, a vacant lot near a highway in San Diego. One of them, Wayne Spees, is still in training. There is a car.
06|torch|a||A man climbs out of it, doing up his trousers. Spees walks over, and shines his torch on the back seat.
07|back seat|a|a second woman|There is a woman on it. She has been beaten. She is not moving. Spees thinks that he is looking at a body.
08|dark|a|she is alive|Then she gasps.
09|booking photo 1984|a|the look|Her name is Tonya Jackson, and she is going to live. Spees never forgot what the man did next. He looked at the gun on Spees's belt. Then he looked at the other officer. And then it was over, and he was under arrest.
10|Little's face||caught in the act|Samuel Little. Two women, about a month apart, on the same piece of ground. One of them had already given the police his description. The other was lying in his car.
11|twelve chairs||nine to three|He is tried for both. Laurie Barros tells twelve people what he did to her. And they can't agree. By one account, three of them believe that it was attempted murder, and nine of them do not. There is no verdict.
12|her words|||I wasn't telling the truth, according to the jury, she said, years later. They didn't believe me.
13|sixteen photographs||the question|That was nineteen eighty-four. By his own account, he had been killing women for fourteen years, and he had another twenty to go. Police in eleven states had arrested him. So how do you catch a man again and again, and keep on letting him go?
14|Florida map||the thing to wait for|In January of that year, another jury had looked at the same man. That was in Florida, and it was for murder. They needed half an hour to let him go. Stay to the end, because one day a detective will ask him whether they were right.
15|FBI film||the old man|This is him, more than thirty years later. A wall of painted blocks, and a grey woollen hat. A Texas Ranger has asked him about a woman he met in New Orleans.
15r|FBI film, his voice|r|his own voice|She was pretty. Light skinned, brown, honey-colored skin. And she was tall for a woman.
16|drawing New Orleans||he draws her|He can't tell them her name. But he can still see her. So they give him paper and chalk, and he does this. That is her, as he remembered her. And in the corner he has written the name of the place where he left her. Little Woods.
17|wall of drawings||fifty faces|He drew about fifty women he said he had killed. These are some of the real drawings. The FBI published them for one reason. Somebody, somewhere, might know a face.
19|Missouri 1976|a|the first who got away|To see how he got that far, go back eight years before San Diego. September, nineteen seventy-six. Sunset Hills, outside Saint Louis. A woman is running for the nearest house. Her name is Pamela Kay Smith, and she has just got away from a man in a car. Somebody opens the door.
20|the car|a|he is asleep|The police go out to look for him. They don't have to go far. The car is still there, and he is in it. He has gone to sleep.
21|the charge||three months|He is arrested for rape, for robbery and for assault. What a court finds him guilty of is smaller than that. Assault, with intent to ravish. That was the wording. And the sentence is three months.
22|booking photographs||an album nobody has|These are police photographs. Cleveland, nineteen sixty-six. Baltimore. Cincinnati. Macon, Georgia. By nineteen seventy-five he had been arrested twenty-six times. Shoplifting. Fraud. Assault. Each town kept its own picture, and sent him on his way.
22b|his car||the car|He lived out of his car, and sold stolen clothes and stolen meat from the boot. There were mice in it. His sister's partner knew him for twenty years. And he liked him.
23|Pascagoula 1977||the coast|August, nineteen seventy-seven. Here he is in Pascagoula, Mississippi, a shipbuilding town on the Gulf. He is thirty-seven. That December, in the same town, he kills a woman of forty-four. Somebody finds her bones. It will be more than forty years before anybody knows whose they are.
24|two women screaming|a|a neighbour screams|He keeps coming back here. The last night of July, nineteen eighty. He has his hands on a woman called Hilda Nelson, and she is screaming. A neighbour hears it. She sees what he is doing, and she starts to scream as well. And he runs.
25|nightclub, station wagon|a|Leila gets in|The next year, in November. Leila McClain is twenty-two. She has just come out of a nightclub, and a station wagon pulls up beside her.
26|the car door|a|the door|He drives, and then he hits her, and then his hands are round her neck. She gets to the door. He drags her back. She gets to it again. He drags her back in again.
27|traffic|a|out|And then she is out. She is half undressed, and she is running across a road with the traffic coming at her. She gets to the other side.
28|her words||why she told nobody|She did not go to the police. Many years afterwards she told a jury why. Because I didn't think anybody would care, she said, or believe me.
30|Mindy||a mother goes missing|The next September, a woman vanishes from those same streets. Melinda LaPree was twenty-two. Her family called her Mindy. Her baby was two weeks old. Her brother reports her missing, and this time there are two people who saw her go. She got into a station wagon with wood on its sides. They can describe the man who was driving.
31|cemetery||found|They found her about five weeks later. She was in a small family cemetery, a few yards from the road.
32|witness stand|a|the witness can't speak|The police pick him up. And now they go and find the women who lived, and they bring them to court. Hilda Nelson is eight months pregnant. She gets as far as the witness stand, and she is so frightened that she can't do it. They excuse her. Leila McClain is waiting for her turn. She gets up, and she leaves with Hilda.
33|turned loose||turned loose|In Mississippi, he never stood trial. Decades later the BBC found the detective who had led the case. He had had Little in custody one time, he told them. And that's when I had to turn him loose.
34|Florida 1984||on trial for murder|But Florida wants him too. Patricia Ann Mount was twenty-six. She was found strangled in a hayfield near Gainesville. People had seen her leave a bar with him. There were hairs on her clothes that matched his. In January, nineteen eighty-four, for the first time in his life, Samuel Little is on trial for murder.
35|thirty minutes||not guilty|A deputy remembered how long the jury was out. Thirty minutes. Not guilty.
36|drive west|a|back to the beginning|So he goes to California. And one night that September, in San Diego, a young woman is walking by herself. He pulls up behind her.
37|in the car|a|she keeps him talking|Laurie Barros said that he had her in a headlock before she could move, and shoved her into the car. So she started having a conversation with him. He told her that he was a traveller. Then it got worse. Keep going along, she told herself. Don't let him know you're afraid.
38|prison photo 1985||nobody tries again|After that jury broke up, nobody put him on trial for it a second time. He pleaded guilty to less. Assault, and false imprisonment. Four years. This is the prison photograph. He did about two and a half.
39|his words||how he chose|It would be easy to call those jurors fools. But look at what they had. There was no camera. There was no DNA, because no court in America had used it yet. There was what two women said, and there was what two officers had seen. And nobody could ask the others. He had chosen carefully. I'm not going to go over in the white neighbourhood, he told the police, pick like a little young teenage girl.
40|who they were|||Most of the women he killed were black. Some of them sold sex, and some used drugs. He thought that nobody would come looking. Too often, he was right.
41|Los Angeles 1987|a|a knock on the door|He walks out of prison in February, nineteen eighty-seven, and goes to Los Angeles. Five months later, a young woman called Brenda is woken by somebody banging on her front door. Brenda is pregnant. It is her neighbour. Get up. Put something on. It's about your mother.
42|Carol Alford||silence from the police|Her mother was Carol Alford. She was forty-one. Somebody had strangled her and left her in an alley. Brenda was asked what the police told her after that. I didn't hear from anyone, she said, for a long time.
43|three names||three women|Two years later, in August, Audrey Nelson is found strangled. She was thirty-five. Three weeks after that a boy is kicking a ball against an empty repair shop, and he looks in through the window. Guadalupe Apodaca was forty-six.
44|fingernails||what Carol Alford kept|Three women, and nobody is arrested. But somebody had been careful with Carol Alford. They had kept what was under her fingernails. It went into a storeroom, and it stayed there for twenty-five years.
46|lab||one man|Los Angeles, two thousand and twelve. Mitzi Roberts is a detective who works on old murders. She has sent evidence off to the laboratory. And now two of them come back together. Audrey Nelson. Guadalupe Apodaca. It is the same man.
47|sixteen photographs||where is he?|So she has a name. She has nearly a hundred arrests to read. What she doesn't have is an address. Samuel Little is seventy-two years old, and he has spent his life on the road.
48|payments|a|the money|But he is old, and he is poor, and once a month the government pays him. They follow the money. It is going to Louisville, in Kentucky.
49|shelter|a|the Marshals go in|The fifth of September. United States Marshals walk into a shelter for the homeless. There he is. He is wanted on an old drugs charge, and for now that is all that they can hold him for. They take him to California, and there they get a sample of his own.
50|three||not two, three|It is him. And it isn't two women. It is three. It was his DNA under Carol Alford's fingernails.
51|Pascagoula again||who is still alive?|Roberts wants a jury to hear more than a laboratory. She goes looking for the ones who got away. In Pascagoula she puts a set of photographs in front of two women. Hilda Nelson picks him out. So does Leila McClain. Would they come to Los Angeles, and say it again?
52|court 2014|a|Leila stands up|The late summer of two thousand and fourteen. He is seventy-four, and he says that he is innocent. Leila McClain walks in. She is fifty-four now. The last time, she left the court without saying a word. This time she sits down, and she starts to talk.
53|court|a|she tells them all of it|He beat her in the car, she says, and he tried to strangle her. This time she stays until she has said it. The jury hears about three more women, from Mississippi and from San Diego. All four of them had lived.
54|counting the juries|a|the third jury|The jury goes out. The last time that he was tried for murder, this took thirty minutes.
55|two hours|a|guilty|Two hours. Guilty, for Carol Alford. Guilty, for Audrey Nelson. Guilty, for Guadalupe Apodaca.
56|sentencing|a|he shouts|Three weeks later they bring him back to be sentenced. Guadalupe Apodaca had a goddaughter, and she gets up to speak. He has no conscience, she says, and no soul. And across the courtroom, he starts to shout. I didn't do it. The judge gives him three life sentences.
57|closed door|||He had still not admitted to a single murder.
58|album laid out||the album|But two women in the government have been looking at his whole life. Christie Palazzolo works for the FBI, and Angela Williamson for the Department of Justice. They have the arrests, the towns and the dates. And next to those they lay the women who were found dead.
59|Odessa||Odessa, Texas|One of them is in Odessa, in Texas. Denise Brothers, nineteen ninety-four. She had two children. Her son was fourteen when he had to look at her body. There is no evidence against anybody. But Little had been passing through.
60|interview room|a|he rages|In May, two thousand and eighteen, they go to the prison to ask him. They take a Texas Ranger along, James Holland. He sits down across from Little, and it goes wrong at once. In court, the prosecutors had called him a sexual predator. For half an hour he rages that he is no rapist.
61|interview room|a|one word|Holland lets him. And then he agrees. No, he tells him, you are not a rapist. You are a killer.
62|his eyes|a|he stops|And the old man stops shouting, and looks at him.
63|Texas|a|three in Texas|He didn't seem to mind it, Holland said. Little sits back. He starts to talk. There might be three, he says, in Texas. One of them was in Odessa.
64|across the hall|a|the false teeth|Across the hall the two analysts are listening. They grab the file. He is telling Holland that the woman wore false teeth. That had never been in the papers. They turn to the page from the autopsy. Denise Brothers wore a denture.
65|the letter|a|he needs a letter|Little wants to be moved to another prison, and for that he will talk. But Texas has the death penalty. Holland tells him that he can get it taken off the table. Then he telephones a district attorney he has never met, and asks for a letter that says so. That's a pretty tall order, the man tells him. But he writes it. The next morning, it is in Little's hands.
66|48 days||forty-eight days|They fly him to Texas. And for forty-eight days in a row, two men sit in a small room with pizza and Doctor Pepper, and one of them talks. Sixty-five murders. This is the woman from the first drawing.
67r|FBI film, his voice|r|his own voice again|I met her in a nightclub in New Orleans. Her and her sister, two, she had two sisters. Her youngest sister was having a birthday party.
67b|drawing New Orleans||she still has no name|It was her sister's birthday. And when the FBI published that film, nobody could say who she was.
68|map of ninety-three||ninety-three|In the end it came to ninety-three. The first was in nineteen seventy, and the last in two thousand and five. No one in the history of the United States is known to have killed more people. If it is true.
69|checking||is it true?|There is a man in Texas who says that the same Ranger talked him into a false confession. So look at what could be checked. The false teeth. Some unusual arches near Miami, which detectives drove out and found. And there were cases that he turned down. Nope, he would say. That's not mine.
70|death certificates||no crime on paper|The FBI says that it believes all ninety-three. By two thousand and nineteen it had verified fifty. And many of those deaths had never been called murder. An overdose, somebody had written. Or an accident. Or cause unknown.
71|700 hours||seven hundred hours|Holland listened to him for seven hundred hours. And detectives drove out to fields and ditches, all over the country, and checked what he had said. In San Diego, Laurie Barros had one turn in a witness box.
72|green dress||a face above a green dress|And they had the drawings. Look at this one. A woman in green. In nineteen ninety, a fisherman had found her at the edge of the Mississippi, and for nearly thirty-two years she had no name.
73|her name||her family knows her|Then a family saw this picture, and knew who it was.
74|Zena Jones||Zena|Her name was Zena Marie Jones. She was thirty.
75|Clara Birdlong||Clara|He drew this one as well. These are the bones from Pascagoula, from nineteen seventy-seven. She was Clara Birdlong.
75b|Mindy's family||Mindy's son|And he told the police about Mindy LaPree. Where she had got into his car, and where he had left her. Her baby was in his thirties by then. This is all I've ever known, he said.
76|Florida||the question|And so at last somebody came from Florida. He sat down across from Little, and he asked him about Patricia Mount.
77|his words||the answer|He remembered her. He remembered what he had been thinking, with her beside him in the front of the car. My mind, he said, was on killing her.
78|scales||the jury was wrong|The jury that needed thirty minutes was wrong. And it made no difference. You can't be tried twice for the same murder. He did plead guilty to five others, in Texas and in Ohio. But he died not guilty of killing Patricia Mount.
79|last photograph||he dies|Samuel Little died in hospital, on the thirtieth of December, two thousand and twenty. He was eighty. A year later, thirty-one of the killings that he had described had still not been matched to anybody.
80|Leila||Leila never knew|Leila McClain never heard any of this. She died in January, two thousand and eighteen. It was four months before he started to talk. She had been right about him for thirty-six years.
81|Laurie||doing it afraid|Laurie Barros did hear it. For a long time she had thought that it was her own fault. Now she goes and tells it out loud, to strangers. I'm doing it afraid, she says. I'm doing it anyway.
82|question||the question for the viewer|So here is the jury room in San Diego. You have heard Laurie Barros. You know that two officers found him with Tonya Jackson. Nobody has told you about any of the others. Is it attempted murder? Tell us how you would have voted, and why.
83|names, drawings|||Carol Alford. Audrey Nelson. Guadalupe Apodaca. Denise Brothers. Melinda LaPree. Patricia Mount. Clara Birdlong. Zena Jones.
84|the unnamed drawings|||And these are some of the women who were still without a name when the FBI published their faces. If you know one of them, call the FBI. We are back tomorrow with another case. Subscribe, and we will see you then.
'''
B = []
for l in S.strip().split("\n"):
    i, scr, fl, turn, txt = l.split("|", 4); b = {"id": i, "screen": scr, "text": txt}
    if "a" in fl: b["scene"] = "action"
    if "r" in fl: b["real"] = True
    if turn: b["turn"] = turn
    B.append(b)
V = os.path.dirname(os.path.abspath(__file__)); json.dump(B, open(V + "/beats.json", "w"), indent=1, ensure_ascii=False)
open(V + "/script.md", "w").write("# Script: Samuel Little\n\nAngle: the women who got away told juries the truth and were not believed; the killer told it at 78 and was. Three juries are counted, and the two testimonies meet.\nCliffhanger raised in beat 14 (was the Florida jury right?), reopened in 54, answered in 77-78.\n\n" + "\n\n".join(f"**{b['id']}** [ON SCREEN: {b['screen']}]{' [HIS RECORDED VOICE, FBI film]' if b.get('real') else ''}\n{b['text']}" for b in B) + "\n")
print(len(B), "beats", sum(len(b["text"].split()) for b in B), "words")
