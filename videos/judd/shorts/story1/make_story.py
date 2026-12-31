import json, os
D=os.path.dirname(os.path.abspath(__file__)); I="videos/judd/assets/img/asis_s_"; il="1928 catalogue, illustrative"; od="our drawing"
def s(n,tag=None,w=1,a=1.0,b=1.08,cy=.56): d={"src":I+n+".jpg","c":[.5,cy],"z":[a,b],"w":w}; d.update({"tag":tag} if tag else {}); return d
J={"speed":1.10,"cta":"3","hits":["1","6","11"],
 "heads":[{"line":"1","text":"ESCAPED THE ASYLUM|7 TIMES. *KNOCKED* TWICE."},{"line":"9","text":"WHY SHE|*CAME BACK*"},{"line":"11","text":"THE HIDDEN|*LETTER*"}],
 "shots":{
 "1":[s("face",None,.62,1.12,1.3,.42)]+[s("dooropen" if i==1 else "door7" if i==7 else f"d{i}",od,.155) for i in range(1,8)]+[s("knock",od,.75),s("door","Ruth Judd, back again, 1939",.95)],
 "2":[s("o_trunks",il,1.2),s("tag","the real baggage tag, 1931",1.2),s("ruth","Ruth Judd, 1931",1.3),s("key",od,1)],
 "3":[s("face","Ruth Judd at her trial, 1932"),s("cell","in her cell, 1933"),s("box",od,1)],
 "4":[s("o_trunk",il),s("annesammy","Anne LeRoi and Hedvig Samuelson",1.5),s("trunkpic","police with the trunk, 1931",1)],
 "5":[s("table"),s("jury","the trial jury, 1932"),s("gallows","the trap at the state prison, 1932",1.2)],
 "6":[s("bnf","leaving court, 1932",1),s("oval"),s("hearing","the sanity hearing, 1933",1.2),s("eyes"),s("t_insane","24 April 1933",1.2)],
 "7":[s("moodc"),s("t_regain","13 April 1933",1.4),s("gallows",None,1,1.25,1.4,.72)],
 "8":[s("doorshut",od,.75),s("dooropen",od,.65),s("t_bed","25 October 1939",1.0),s("rope","a nurse with the rope, 1952",1.4),s("key",od,1.3)],
 "9":[s("knock",od,.8),s("here","31 October 1939",1.1),s("t_here",None,1.1),s("t_induce","29 October 1939",1.3)],
 "10":[s("t_back","8 February 1952",1.1),s("stand","on the witness stand, 1933",1),s("t_commute","28 November 1952",1.2)],
 "11":[s("judd33"),s("table"),s("box",od,1.2),s("anne","the letter: she planned to kill Anne LeRoi",1.3),s("ruth39",None,.9),s("o_trunks",il,1)],
 "12":[s("hands"),s("smile"),s("bnf"),s("eyes")]},
 "moods":{"1":"tension","4":"dread","5":"tension","6":"chase","7":"dread","8":"chase","9":"tension","10":"reveal","11":"silence","12":"tension"},"amb":{"2":"crowd","5":"room","8":"night","9":"night"},
 "fx":{"1":[{"at":.05,"kind":"stamp"},{"at":.45,"kind":"stamp"}],"8":[{"at":.8,"kind":"door"}],"9":[{"at":.2,"kind":"stamp"},{"at":.6,"kind":"stamp"}],"11":[{"at":2.8,"kind":"door"}]}}
json.dump(J,open(D+"/story.json","w"),indent=1); print(sum(map(len,J["shots"].values())),[x["src"] for v in J["shots"].values() for x in v if not os.path.exists(D+"/../../../../"+x["src"])])
