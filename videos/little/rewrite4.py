import re,json
p="script_src.py"; t=open(p).read()
def sub(i,line):
    global t
    n=re.subn(r'(?m)^'+re.escape(i)+r'\|.*$',lambda m:line,t); assert n[1]==1,i; t=n[0]
sub('13',"13|sixteen photographs||the question|He had been arrested there in nineteen eighty-four. By his own account, he had been killing women for fourteen years, and he had another twenty to go. Police in eleven states had arrested him. So how do you catch a man again and again, and keep on letting him go?")
sub('15r',"15r|FBI film, his voice|r|his own voice|She was pretty. Light skinned, brown, honey-colored skin.")
sub('20',"20|the car|a|he is asleep|The police go out to look for him. They find the car, and he is in it. He has gone to sleep.")
sub('39',"39|his words||how he chose|It would be easy to call those jurors fools. But look at what they had. There was no camera. There was no DNA, because no court in America had used it yet. There was what Laurie Barros said, and there was what two officers had seen. And he had chosen carefully. I'm not going to go over in the white neighbourhood, he told the police, pick like a little young teenage girl.")
sub('59',"59|Odessa||Odessa, Texas|One of them is in Odessa, in Texas. Denise Brothers, nineteen ninety-four. She had two children. There is nothing that ties Little to her. But he had been passing through.")
sub('65',"65|the letter|a|he needs a letter|Little wants to be moved to another prison, and for that he will talk. But Texas has the death penalty. Holland tells him that he can ask for it to be taken off the table, and that he believes the answer will be yes. Then he telephones a district attorney he has never met, and asks for a letter that says so. That's a pretty tall order, the man tells him. But he writes it. The next morning, it is in Little's hands.")
sub('67r',"67r|FBI film, his voice|r|his own voice again|I met her in a nightclub in New Orleans. Her and her sister, two, she had two sisters. Her younger sister was having a birthday party.")
sub('71',"71|700 hours||seven hundred hours|Holland listened to him for seven hundred hours. And detectives all over the country went out and checked what he had said. In San Diego, Laurie Barros had one turn in a witness box.")
sub('72',"72|West Memphis drawing||a face from West Memphis|And they had the drawings. The FBI lists this one under West Memphis. In nineteen ninety, a fisherman had found a woman near there, at the edge of the Mississippi, and for nearly thirty-two years she had no name.")
sub('73',"73|her name||her family knows her|Then a family saw the drawing he had made of her, and knew who it was.")
sub('82',"82|question||the question for the viewer|So here is the jury room in San Diego. You have heard Laurie Barros. You know that two officers found him with Tonya Jackson. You can't know what he will say as an old man. Is it attempted murder? Tell us how you would have voted, and why.")
open(p,"w").write(t)
N={"6":"He had walked free before. In Florida, he had been tried for murder. Thirty minutes. Not guilty.",
"7":"For Laurie, he pleaded guilty to less, and did about two and a half years. Then he went on killing.",
"10":"And now he talked. Ninety-three, he said. He drew about fifty of them.",
"11":"A family recognised one drawing. After nearly thirty-two years, she was Zena again.",
"12":"Laurie's jury couldn't know what he would say later. They had her word, and the officers who caught him. How would you have voted?"}
B=json.load(open("shorts/story1/beats.json"))
for b in B: b["text"]=N.get(b["id"],b["text"])
json.dump(B,open("shorts/story1/beats.json","w"),indent=1,ensure_ascii=False); print("short",sum(len(b["text"].split()) for b in B))
