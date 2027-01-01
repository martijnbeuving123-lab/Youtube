import re
p="script_src.py"; t=open(p).read()
def sub(i,line):
    global t
    n=re.subn(r'(?m)^'+re.escape(i)+r'\|.*$',lambda m:line,t); assert n[1]==1,i; t=n[0]
def cut(i):
    global t
    n=re.subn(r'(?m)^'+re.escape(i)+r'\|.*\n','',t); assert n[1]==1,i; t=n[0]
sub('04',"04|description|a|she tells|Hours later, a friend tells her to go to the police. So she does, and she gives them everything she has. His face. His car. The exact place.")
sub('05',"05|the lot at night|a|back to the same place|A month later, just before five in the morning, two patrol officers turn in at that place, a vacant lot near a highway in San Diego. One of them, Wayne Spees, is still in training. There is a car.")
sub('10',"10|Little's face||caught in the act|Samuel Little. Two women, about a month apart, on the same piece of ground. One of them had already given the police his description. The other was lying in his car.")
sub('11',"11|twelve chairs||nine to three|He is tried for both. Laurie Barros tells twelve people what he did to her. And they can't agree. By one account, three of them believe that it was attempted murder, and nine of them do not. There is no verdict.")
sub('12',"12|her words|||I wasn't telling the truth, according to the jury, she said, years later. They didn't believe me.")
sub('13',"13|sixteen photographs||the question|That was nineteen eighty-four. By his own account, he had been killing women for fourteen years, and he had another twenty to go. Police in eleven states had arrested him. So how do you catch a man again and again, and keep on letting him go?")
sub('14',"14|Florida map||the thing to wait for|In January of that year, another jury had looked at the same man. That was in Florida, and it was for murder. They needed half an hour to let him go. Stay to the end, because one day a detective will ask him whether they were right.")
sub('15',"15|FBI film||the old man|This is him, more than thirty years later. A wall of painted blocks, and a grey woollen hat. A Texas Ranger has asked him about a woman he met in New Orleans.")
sub('17',"17|wall of drawings||fifty faces|He drew about fifty women he said he had killed. These are some of the real drawings. The FBI published them for one reason. Somebody, somewhere, might know a face.")
sub('20',"20|the car|a|he is asleep|The police go out to look for him. They don't have to go far. The car is still there, and he is in it. He has gone to sleep.")
sub('22b',"22b|his car||the car|He lived out of his car, and sold stolen clothes and stolen meat from the boot. There were mice in it. His sister's partner knew him for twenty years. And he liked him.")
sub('28',"28|her words||why she told nobody|She did not go to the police. Many years afterwards she told a jury why. Because I didn't think anybody would care, she said, or believe me.")
sub('33',"33|turned loose||turned loose|In Mississippi, he never stood trial. Decades later the BBC found the detective who had led the case. He had had Little in custody one time, he told them. And that's when I had to turn him loose.")
sub('34',"34|Florida 1984||on trial for murder|But Florida wants him too. Patricia Ann Mount was twenty-six. She was found strangled in a hayfield near Gainesville. People had seen her leave a bar with him. There were hairs on her clothes that matched his. In January, nineteen eighty-four, for the first time in his life, Samuel Little is on trial for murder.")
sub('36',"36|drive west|a|back to the beginning|So he goes to California. And one night that September, in San Diego, a young woman is walking by herself. He pulls up behind her.")
sub('37',"37|in the car|a|she keeps him talking|Laurie Barros said that he had her in a headlock before she could move, and shoved her into the car. So she started having a conversation with him. He told her that he was a traveller. Then it got worse. Keep going along, she told herself. Don't let him know you're afraid.")
sub('38',"38|prison photo 1985||nobody tries again|After that jury broke up, nobody put him on trial for it a second time. He pleaded guilty to less. Assault, and false imprisonment. Four years. This is the prison photograph. He did about two and a half.")
sub('39',"39|his words||how he chose|It would be easy to call those jurors fools. But look at what they had. There was no camera. There was no DNA, because no court in America had used it yet. There was what two women said, and there was what two officers had seen. And nobody could ask the others. He had chosen carefully. I'm not going to go over in the white neighbourhood, he told the police, pick like a little young teenage girl.")
sub('40',"40|who they were|||Most of the women he killed were black. Some of them sold sex, and some used drugs. He thought that nobody would come looking. Too often, he was right.")
sub('43',"43|three names||three women|Two years later, in August, Audrey Nelson is found strangled. She was thirty-five. Three weeks after that a boy is kicking a ball against an empty repair shop, and he looks in through the window. Guadalupe Apodaca was forty-six.")
sub('46',"46|lab||one man|Los Angeles, two thousand and twelve. Mitzi Roberts is a detective who works on old murders. She has sent evidence off to the laboratory. And now two of them come back together. Audrey Nelson. Guadalupe Apodaca. It is the same man.")
sub('47',"47|sixteen photographs||where is he?|So she has a name. She has nearly a hundred arrests to read. What she doesn't have is an address. Samuel Little is seventy-two years old, and he has spent his life on the road.")
sub('53',"53|court|a|she tells them all of it|He beat her in the car, she says, and he tried to strangle her. This time she stays until she has said it. The jury hears about three more women, from Mississippi and from San Diego. All four of them had lived.")
sub('57',"57|closed door|||He had still not admitted to a single murder.")
sub('58',"58|album laid out||the album|But two women in the government have been looking at his whole life. Christie Palazzolo works for the FBI, and Angela Williamson for the Department of Justice. They have the arrests, the towns and the dates. And next to those they lay the women who were found dead.")
sub('59',"59|Odessa||Odessa, Texas|One of them is in Odessa, in Texas. Denise Brothers, nineteen ninety-four. She had two children. Her son was fourteen when he had to look at her body. There is no evidence against anybody. But Little had been passing through.")
sub('60',"60|interview room|a|he rages|In May, two thousand and eighteen, they go to the prison to ask him. They take a Texas Ranger along, James Holland. He sits down across from Little, and it goes wrong at once. In court, the prosecutors had called him a sexual predator. For half an hour he rages that he is no rapist.")
sub('65',"65|the letter|a|he needs a letter|Little wants to be moved to another prison, and for that he will talk. But Texas has the death penalty. Holland tells him that he can get it taken off the table. Then he telephones a district attorney he has never met, and asks for a letter that says so. That's a pretty tall order, the man tells him. But he writes it. The next morning, it is in Little's hands.")
sub('67r',"67r|FBI film, his voice|r|his own voice again|I met her in a nightclub in New Orleans. Her and her sister, two, she had two sisters. Her youngest sister was having a birthday party.")
sub('67b',"67b|drawing New Orleans||she still has no name|It was her sister's birthday. And when the FBI published that film, nobody could say who she was.")
sub('69',"69|checking||is it true?|There is a man in Texas who says that the same Ranger talked him into a false confession. So look at what could be checked. The false teeth. Some unusual arches near Miami, which detectives drove out and found. And there were cases that he turned down. Nope, he would say. That's not mine.")
sub('70',"70|death certificates||no crime on paper|The FBI says that it believes all ninety-three. By two thousand and nineteen it had verified fifty. And many of those deaths had never been called murder. An overdose, somebody had written. Or an accident. Or cause unknown.")
sub('71',"71|700 hours||seven hundred hours|Holland listened to him for seven hundred hours. And detectives drove out to fields and ditches, all over the country, and checked what he had said. In San Diego, Laurie Barros had one turn in a witness box.")
sub('72',"72|green dress||a face above a green dress|And they had the drawings. Look at this one. A woman in green. In nineteen ninety, a fisherman had found her at the edge of the Mississippi, and for nearly thirty-two years she had no name.")
sub('79',"79|last photograph||he dies|Samuel Little died in hospital, on the thirtieth of December, two thousand and twenty. He was eighty. A year later, thirty-one of the killings that he had described had still not been matched to anybody.")
sub('82',"82|question||the question for the viewer|So here is the jury room in San Diego. You have heard Laurie Barros. You know that two officers found him with Tonya Jackson. Nobody has told you about any of the others. Is it attempted murder? Tell us how you would have voted, and why.")
t=t.replace("were still waiting for a name when the FBI published their faces","were still without a name when the FBI published their faces")
open(p,"w").write(t)
import json
S=json.load(open("shorts/story1/beats.json")); N={"1":"An old man drew fifty faces. He said he had killed them all.",
"2":"But Laurie got away. He strangled her, pushed her out of his car, and she played dead.",
"5":"Then she told a jury. They couldn't agree. So he never stood trial for it again.",
"6":"It was his second escape that year. In Florida, he had been tried for murder. Thirty minutes. Not guilty.",
"7":"He did about two and a half years. Then he went on killing.",
"8":"Two dead women had the same man's DNA on them. It lay in storage for more than twenty years.",
"9":"It led to a homeless shelter, and to him. Three life sentences.",
"10":"And now he talked. Ninety-three, he said. And he drew their faces.",
"11":"A family saw this one. After nearly thirty-two years, she was Zena again.",
"12":"Laurie's jury never heard about the others. They had two women, and the officers who caught him. How would you have voted?"}
for b in S: b["text"]=N.get(b["id"],b["text"])
json.dump(S,open("shorts/story1/beats.json","w"),indent=1,ensure_ascii=False); print("short",sum(len(b["text"].split()) for b in S))
