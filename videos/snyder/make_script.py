"""Writes beats.json (what the voice speaks) and script.md. B(id, screen, text, scene/turn)."""
import json, os
D = os.path.dirname(os.path.abspath(__file__)); B = []
def b(screen, text, turn=None, action=False):
    x = {"id": f"{len(B) + 1:02d}", "screen": screen, "text": " ".join(text.split())}
    if action: x["scene"] = "action"
    if turn: x["turn"] = turn
    B.append(x)

# ---- 1. the dark room
b("dark house, stairs", """A man is sitting on a bedroom floor in the dark. It is somebody else's bedroom, in somebody else's house. He has kept his gloves on.""", action=True)
b("pillow, iron weight, pliers", """Three things have been left for him under the pillow. A pair of pliers. A small bottle. And five pounds of solid iron, the kind of weight that hangs inside a window
frame.""", None, True)
b("stairs, headlights", """He empties the bottle. He finds the whiskey. Then he starts down the stairs, and he is almost at the bottom when he hears a car, and sees its lights outside the front door. He turns round and runs back up. It is not
the car he is waiting for.""", "a car stops", True)
b("stairs again", """He drinks some more, and he changes his mind. He is going to leave this house. He gets as far as the stairs. And now it is the right car, and there are feet on the front steps.""", "the family is home", True)
b("watch, hall", """He gets back to the bedroom, and down on the floor. He tries to read his watch, and it is too dark. A child comes upstairs and goes into her room. Somebody else walks on, along the hall, and turns in at his
door.""", "someone comes in", True)
b("Ruth", """It is the child's mother. There is a man on her floor, in the dark, with his gloves on. She does not scream. She says: Are you there, dear?""", "she was expecting him", True)
b("the house, police", """Before eight the next morning that woman is lying at the top of the stairs, with a rope around her ankles. The drawers have been emptied over the floors. Her husband has been killed in his bed. She says that a stranger
did it, a big man with a black moustache.""", "now she is the victim")
b("rope", """She does not mention the man with the gloves, who is her lover. And a neighbour, who has come running, looks down at the rope. In court they will ask her if it was tight. Very loose, she says.""", "the loose rope")
b("Ruth and Judd; the pin", """If you have heard of this case, you have heard about the pin. It had two letters on it, J. G. The story goes that the police showed it to her, she thought of her lover, Judd Gray, and she gave them both away. The man who questioned her swore to something else, and that comes near the end. If you want a new case every day, like this film and subscribe. This is Precinct Archive.""", "the famous story is wrong")

# ---- 2. the morning
b("telephone; street", """Half past seven on a Sunday morning. A nine-year-old girl called Lorraine picks up the telephone and rings the family across the street. Harriet Mulhauser hurries over. Then her husband Louis comes, and he goes to look for
Lorraine's father.""", "a child rings the neighbours", True)
b("bedroom door, bedding", """The bedroom door is half closed, and all he can see is a heap of bedding. He puts an arm in, and touches something hard. He pulls down the sheet. Then he draws it up again, and goes back out to his wife. How is Mr Snyder? she
asks him. Dead, he says.""", "Albert is dead", True)
b("policemen, house", """The police go through the house room by room. It is very hot in there, for a March morning. Somebody has been at the furnace in the night. The windows have not been forced, not one of them. And Ruth Snyder says she was hit on the head,
so Mrs Mulhauser parts her hair and looks for the bruise. She cannot find one.""", "no bruise, nothing forced")
b("McLaughlin", """Before noon George McLaughlin walks in, the Police Commissioner of New York. Ruth has been put to bed in her daughter's room. He asks her about the revolver. Her husband kept one under his pillow. Why had she not called out to him? She could not explain it. Then he told
her that her husband was dead. She shed a few tears, McLaughlin said later, for a minute or so, and then she went on answering his questions.""", "no answer about the revolver")
b("jewellery, mattress", """And there was the matter of the jewellery. The burglar had killed a man and turned out his house, and he had not taken it. It was still in the bedroom, under a mattress.""", "the burglar left the jewels")
b("Ruth led away", """That evening the police took Ruth Snyder to the station in Jamaica. At about the same time, in Syracuse, Judd Gray was having a drink with friends. He was nearly three hundred miles from that house, and he could prove that he had been there all
weekend.""", "the lover has an alibi")

# ---- 3. room 743
b("Syracuse, two friends", """He had arranged the proof on the Saturday, over lunch. The man across the table was an old school friend, who sold insurance in Syracuse. He was called Gray as well, Haddon Gray, so let us call them Judd and Haddon. Judd sold corsets, and he
needed a favour.""", "a favour")
b("telephone, bed", """He was slipping away for the night, Judd said, to have dinner with a lady in Albany. The trouble was the telephone. His firm might call the hotel, or his wife might. Could Haddon make it look as though he had never gone out?""", "the lady in Albany")
b("sign, mail chute", """So on Saturday evening Haddon lets himself into Judd's room, number seven four three. He hangs the sign on the door, Do not disturb. He rings down to the desk and says he is not feeling well. Then he takes the letters that Judd has left for him, and drops them
into the mail chute.""", "Haddon plays Judd")
b("the letter", """One of those letters became an exhibit. It is headed Saturday, six p.m., and it is written to Ruth. How the dickens are you this bright beautiful day anyway? Well, old dear, I haven't much news. By six o'clock that Saturday the man who wrote it was on the train to New
York, with a bottle of chloroform in his briefcase.""", "the letter lies")
b("Grand Central, rain, walk", """He came out of Grand Central at about half past ten at night, and it started to rain. She had told him to take a bus. He could not find it. He walked down to Thirty-third Street to catch it there, and he could not find it there either. So he crossed Manhattan on
foot, in the rain, on his way to kill a man, and took the train.""", "walking to a murder in the rain", True)
b("room 743 on Sunday; note", """At eight on Sunday morning Haddon goes up to the room once more. He pulls back the covers of a bed that nobody has slept in. He rumples the pillow and drops a towel on the bathroom floor. Then he takes a sheet of hotel paper, and leaves a note for his friend.
Bud. Perfect. Call when you are ready.""", "Perfect", True)
b("Haddon Gray", """Albert Snyder had been dead for five hours. As far as Haddon knew, he was covering up a dinner.""")

# ---- 4. who they are
b("Albert, Ruth", """Albert was forty-four, and the art editor of a magazine about motor boats. He liked to fish, and he liked to be at home. Ruth was thirty-one, and she liked to go out. In nineteen twenty-five a friend introduced her to Judd Gray, in a restaurant in
Manhattan. He had a wife and a daughter in New Jersey. Soon the two of them were signing in at the Waldorf-Astoria, as Mr and Mrs Gray.""")
b("postman", """The postman could have told Albert. Letters kept arriving at the house for a Mrs Jane Gray. Ruth had asked him to give those to her in person. They were from one of her boy friends, she said. And there was one other kind of letter that
he had to put straight into her hand. Anything from the Prudential Life Insurance Company.""", "the insurance letters")
b("policy", """Albert had asked for a small policy, a thousand dollars. He signed the form for it. The agent gave him a second form, and he signed that as well, and it was blank. Did you tell him what the blank one was? asked the prosecutor. No, said the agent. I did
not.""", "the blank form")
b("policy sums; Exhibit 90", """Ruth and the agent filled it in later. If Albert died in an accident, it would pay her close to a hundred thousand dollars, and being killed by a burglar would count as an accident. There is a slip of paper in the evidence, in her handwriting, where she works out what that would
bring in. Seventy-eight dollars a week.""", "a burglar pays double")

# ---- 5. the attempts
b("garage, gas pipe", """Judd told the jury that she had been trying for months. That is his word, and he had every reason to blame her. She denied all of it. He said that she had told him about the gas: Albert asleep on the couch, and the hose off its tap. When she came home he was out in the street,
walking up and down to get some air. Ruth's answer was that she had stepped on the pipe by accident, reaching for the radio.""", "he says she had tried before")
b("medicine", """And he told them about the hiccups. Albert could not get rid of them, so his wife gave him something. According to Judd it was bichloride of mercury, which is a poison. Albert was sick fifteen or sixteen times that night. And the hiccups stopped. I told her, said Judd,
that it was a hell of a way to cure hiccups.""", "the hiccups")
b("Henry's restaurant, parcel", """On the fifth of March the two of them had lunch in Manhattan, and Judd put a parcel down on a chair. The iron weight was inside it. But Ruth had brought Lorraine along. So they talked about it on paper. She wrote him a question, over the child's head, and he wrote the answer, and then he
tore the paper up.""", "notes over a child's head")
b("7 March, street", """The first date they had picked was a Monday, the seventh of March. That night Judd Gray is walking up and down her street in the dark. He has most of a quart of whiskey inside him, and he is looking for a light. If Albert is asleep, there will be a lamp in the window upstairs.""", "the first attempt", True)
b("cellar light", """There is no lamp upstairs. There is a light on in the cellar. He walks round once more, and the cellar is still lit. Albert Snyder is down there, chopping wood.""", "Albert is still up", True)
b("street, watch, window", """This goes on for two hours. Judd has a sleeper to catch before midnight. At a quarter past eleven he is passing the house again when somebody knocks on the kitchen window from the inside. It is Ruth, in her nightgown. She kisses him, and gives him what is left in a bottle. Will he do it
tonight? she asks.""", "will he do it now?", True)
b("Gray", """No, he says. I do not think I can go through with it. And he runs for his train. Ruth wrote to him that week. It was too bad, she said, that the old man had been down in the cellar so late, chopping wood. Albert had twelve more days.""", "twelve more days", True)
b("Albert, pin", """On every one of those days he wore his pin. This part of the famous story is true. There was a pin, and it did say J. G. But it was older than his marriage, and it had nothing to do with Judd Gray.""", "the pin is Albert's")

# ---- 6. the night
b("party; glass", """On Saturday the nineteenth the Snyders took their daughter to a party. By her own account, Ruth was careful not to drink too much. When a glass came round for her, she had them give it to Albert.""", "her drink goes to Albert")
b("kitchen table, cigarettes", """Shortly after midnight Judd lets himself in through the side door, which she has left open. On the kitchen table there is a packet of cigarettes. Ruth has put it there as a signal. If the packet is on the table he must go up, and if it is not he must wait. Or is it the other way round? He cannot
remember.""", "he forgets the signal", True)
b("kitchen", """He stands in that kitchen for ten or fifteen minutes, listening, with a murder to commit, trying to remember what the cigarettes mean. In the end he picks them up, and goes upstairs.""", None, True)
b("dark room, Ruth", """That is how he came to be on the floor when she opened the door. Wait quietly, she told him, and I will be back shortly. She put Lorraine to bed. Albert came up and washed, and she lay down beside him until he was asleep. Then she got up again, and went along the hall.""", "she comes back", True)
b("Ruth's face", """She told Judd something funny. A man at the party had said that if the old crab didn't treat her better, he would kill him. And then she asked: You are going through with it tonight, are you not? I don't know whether I can or not, said Judd. I will try.""", "I will try")
b("hall, door", """They waited until after three. Then she took him by the hand.""", None, True)
b("dark; portraits", """The jury heard every minute of what followed, and we do not need to. The first blow did not kill him. Albert Snyder woke up and fought, and he got hold of Judd by the necktie. And it was Judd who called for help. Mommie, he shouted. That was his name for her. Mommie, for God's sake help
me.""", "Albert fights back", True)
b("two portraits", """Judd swore that she came, that she picked up the weight and struck her husband with it. Ruth swore that she was in the bathroom when she heard a thud, and that she ran in and tried to pull Judd away. Then she fainted, she said, and when she came round it was over.""", "two versions")
b("furnace, coal, weight", """They had three hours left before daylight. His shirt and her nightgown were burned in the furnace, and Judd put on more coal, which is why the house was so hot. The iron weight went into a box in the cellar. Judd sprinkled it with ashes, so that it would look as if it had been lying there for a long time. And beside the bed lay the pages of an Italian newspaper. When Ruth came to describe the burglar, he looked like an Italian.""", "they build a burglar")
b("Ruth, jewel box, rope", """She asked Judd to hit her on the head, so that there would be a mark. He said he couldn't. Then there was the jewellery. He swore that she had offered it to him, and he told her to hide it. She swore that he had demanded it, and that she hid it from him. It was getting light. He tied her up, and not very tightly, and he told her: It may be two months, it may be a year, and it may
be never, before you see me again.""", "why the rope was loose", True)

# ---- 7. the way home
b("dawn street, bus stop", """At six in the morning he is waiting at a bus stop on Hillside Avenue, with the briefcase in his hand. The bus is late. And across the road, a policeman is shooting.""", "a policeman, shooting", True)
b("policeman, bottles", """Officer Charles Smith is at the end of a night shift. He has stood a few bottles up against a sign, and he is missing them. An old man at the bus stop teases him about it. So Smith puts up three more, and hits all three. And a stranger beside the old man says: I would hate like hell to stand in front of him and have
him shoot at me.""", "the killer makes a joke", True)
b("taxi, coins", """At Jamaica station there is no train yet, so he takes a taxi to Manhattan. He has a ten-dollar bill, and the driver cannot change it, so he pays with what small money he has, and the tip comes to five cents. It is so small that the driver, Paul Mathis, looks up from the coins to see what kind of man this is, and whether he had done something wrong. He knew that face again in court.""", "a five-cent tip", True)
b("train, conductor, river", """Then the train north. The conductor takes his ticket and tells him: Wherever you are on this train, I will remember you. A little later, near Poughkeepsie, the line runs close beside the Hudson. Judd goes to the door at the end of the carriage, and throws his briefcase into the
river.""", "I will remember you", True)
b("Syracuse, room, note", """That afternoon he was back in room seven four three. The bed looked slept in, and there was a towel on the bathroom floor, and on the table he found the note that said Perfect.""")
b("Judd and Haddon", """In the evening Haddon came to fetch him for supper, and Judd told him that he was in trouble. The dinner in Albany had not happened. A telegram had sent him on to the lady's house, he said, and while he was there two burglars broke in. He had hidden in a closet, behind the dresses. They had reached right over his head, looking for something on the shelf. When it was quiet he crept out, and he bent over the husband, and that was how he came to have blood on his vest. Haddon helped him
to hide the clothes.""", "he tells his friend the burglar story")

# ---- 8. two confessions
b("police station, Ruth", """In the police station in Jamaica, McLaughlin was asking Ruth about her friends. She had been away for a week the year before. Who with? A Mr and Mrs Kehoe, she said. And what did Mr Kehoe do for a living? She was not able to say. Which hotels had they stayed in? She could not remember all of those
either.""", "friends without a job or a hotel")
b("the friend Ethel", """And the other nights, when she had not come home? Those she had spent with a friend called Ethel, who was married to a policeman. She even gave them his name, Pierson. That was a mistake. McLaughlin was the Police Commissioner. He sent for Pierson.""", "she names a policeman", True)
b("policeman, door", """Patrolman Pierson is brought into the room. McLaughlin asks Ruth whether this is the man she means, and she says yes. Then would you take a seat outside, he says to her, while I ask him a few questions? She goes out. Two or three minutes later, somebody comes in with a
message. Mrs Snyder would like to come back.""", "she wants to come back", True)
b("handkerchief, the table", """She has a handkerchief to her eyes. She says that she has not told the truth, and that now she wants to. McLaughlin is holding something, and he hands it to her. She looks at it. That is the party, she says. Has he confessed?""", "has he confessed?", True)
b("hotel corridor, detectives", """Now they had a name, and by half past two in the morning they had a room number. Three detectives knocked on the door in Syracuse. Judd told them about his weekend: lunch with Haddon, a few letters, early to bed. He told it again to the New York detectives, and again on the evening train that took him
back.""", "Judd is arrested")
b("train compartment", """He had paid for a private compartment himself, and he ordered dinner for all of them. Lieutenant McDermott showed him the newspaper, where it said that Ruth Snyder had named him. He asked why this woman should pick him, out of all other men. Judd said that he did not know. Judd's own account is harsher. He swore that in Syracuse they would not let him see a lawyer, and that on the train they grilled him.""")
b("basket", """So McDermott tried something else. Do you know, Judd, that we have the contents of your waste-paper basket? There was a long pause. Mac, he said, what did you find in the basket? McDermott would not tell him. They had found an envelope, with a postmark from Queens, from the night of the
murder.""", "the waste-paper basket", True)
b("ticket, river", """At Albany three more men got on, and they set up a table in the compartment and sat down around him, and took turns. The train was running down beside the Hudson in the dark. They were close to Poughkeepsie when McDermott spoke again. Do you know, Judd, that we have the Pullman ticket that you went back
on?""", "the train ticket", True)
b("silence, Gray's face", """He made no answer, and nobody else said anything. They all sat and watched him.""", None, True)
b("Gray's face", """Well, gentlemen, he said. I was at that house that night.""", "he confesses")

# ---- 9. the courtroom
b("courthouse crowd, Lorraine", """They were tried together, a month after the murder, and each of them blamed the other. His lawyer called her a poisonous serpent. Hers said that she was sandwiched between two prosecutors. And they put Lorraine on the witness stand. She was nine. Was it daylight or dark, when your mother called you? Light, she said. Then the
District Attorney got up. Not one question, he said, and he let her go.""", "the child in court")
b("Haddon Gray, cell", """Haddon came down from Syracuse, and he told the court how he had visited Judd in the jail. He had asked him if he had done this thing. I did, said Judd. And Haddon had said: Bud, why did you do it? I do not know, said Judd.""", None)
b("Ruth on the stand", """Then Ruth took the stand, and her own lawyer asked her about the pin. Had her husband always worn a pin with the initials J. G.? Yes, she said. They stood for Jessie, the woman he had been engaged to, who had died before he married Ruth. He used to tell his wife that Jessie was the finest woman he had ever met. And that is the pin, the lawyer said, that the Commissioner put in front of you
before you confessed? Yes, said Ruth.""", "J. G. was Jessie")
b("newspapers", """You can see why people have repeated it ever since. The dead woman and the lover have the same initials, and it is the dead woman who gives the lover away.""")
b("the record page", """But the prosecutor had the transcript. He read out to her what McLaughlin had sworn a few days before, about the thing he was holding when she came back into the room. It was not a pin. It was a slip of paper, with a name and address that had come from one of his detectives. H. J. Gray, thirty-seven Wayne
Avenue, East Orange, New Jersey. Henry Judd Gray.""", "it was a slip of paper")
b("the record, both", """So Ruth said that it was a pin, and the man who had held it said that it was paper. In his testimony there is no pin at all. That does not make him right. But it is his evidence that the jury heard under oath, and the famous story leaves it out. What the record has, instead of a ghost, is a loose rope and a train ticket.""", "what really caught them")
b("jury, sentence", """The jury found them both guilty of murder. In January, nineteen twenty-eight, they were put to death at Sing Sing on the same night. A photographer had smuggled in a camera, and the picture he took of Ruth is the reason that many people know her name. We have left it out.""", "the picture we leave out")
b("Albert, water, boat", """When Albert Snyder got married he had a boat, and the boat was called Jessie G. Ruth asked him to change it. A month or so after the wedding he did, and from then on the boat was called Ruth. But he went on wearing the pin.""", "he kept the pin")
b("two portraits", """Judd swore that she picked up the weight and struck her husband. Ruth swore that she tried to stop it. One of them was lying. Which of them do you believe, and why? Write it below. Tomorrow there is another case, so subscribe if you want to hear it, and the next film is waiting
here.""", "which one lied?")

json.dump(B, open(f"{D}/beats.json", "w"), indent=1, ensure_ascii=False)
with open(f"{D}/script.md", "w") as f:
    f.write(open(f"{D}/script_head.md").read() if os.path.exists(f"{D}/script_head.md") else "# Script\n")
    for x in B: f.write(f"\n**{x['id']}** [ON SCREEN: {x['screen']}]{' · ACTION' if x.get('scene') else ''}{' · turn: ' + x['turn'] if x.get('turn') else ''}\n{x['text']}\n")
print(len(B), "beats", sum(len(x["text"].split()) for x in B), "words")
