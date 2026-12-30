import json, os
D = os.path.dirname(os.path.abspath(__file__)); I = "videos/snyder/assets/img/"; il = "illustrative"
def s(n, cx, cy, a, b, tag=None, w=1): d = {"src": I + n + ".jpg", "c": [cx, cy], "z": [a, b], "w": w}; d.update({"tag": tag} if tag else {}); return d
J = {"speed": 1.12, "cta": "3", "hits": ["1", "9", "11"],
 "heads": [{"line": "1", "text": "WHY HIDE|THE *JEWELS?*"}, {"line": "9", "text": "HER ONE|*QUESTION*"}, {"line": "10", "text": "WHO *LIED?*"}],
 "shots": {
 "1": [s("asis_mattress", .5, .5, 1, 1.12, "1928 catalogue, illustrative", 1.5), s("p_albert", .5, .4, 1, 1.15, "Albert Snyder"), s("asis_ring", .5, .52, 1.05, 1.25, il, 1.2)],
 "2": [s("p_house", .5, .5, 1, 1.18, "the Snyder house, 1927"), s("p_albert_smile", .5, .45, 1, 1.12), s("ruth_studio", .45, .3, 1.15, 1.35, "Ruth Snyder"), s("f0322", .2, .55, 1.0, 1.2, "22 March 1927"), s("p_ruth_eyes", .5, .5, 1, 1.12)],
 "3": [s("p_ruth_cell", .4, .3, 1.1, 1.35, "Ruth Snyder under arrest"), s("p_crowd_cam", .5, .5, 1, 1.15), s("p_ruth_hand", .4, .4, 1, 1.2)],
 "4": [s("rec_loose", .5, .5, 1.0, 1.1, "the trial record"), s("p_house_door", .35, .45, 1, 1.2), s("asis_ring", .6, .7, 1.4, 1.15, il)],
 "5": [s("p_pair_ruth", .5, .4, 1.05, 1.2), s("p_judd_studio", .45, .35, 1, 1.18, "Judd Gray"), s("p_eyes_judd", .5, .5, 1, 1.1)],
 "6": [s("p_clinton", .7, .5, 1, 1.15, "Syracuse, 1905"), s("p_haddon_face", .45, .4, 1, 1.12, "his friend, Haddon Gray"), s("story_door", .5, .5, 1, 1.1, "our drawing")],
 "7": [s("o_phone", .4, .5, 1.05, 1.2, il), s("p_yard", .6, .55, 1, 1.2, "New York, 1907"), s("o_chloro", .5, .5, 1, 1.2, il)],
 "8": [s("n_stair", .5, .5, 1, 1.2, il), s("p_albert_boat", .5, .4, 1, 1.15), s("p_gray_star", .5, .3, 1, 1.15), s("rec_ex90", .5, .5, 1, 1.12, "in her own handwriting")],
 "9": [s("p_ruth_leaves", .5, .3, 1, 1.2), s("p_ruth_glare2", .5, .4, 1, 1.12), s("rec_slip", .5, .5, 1, 1.1, "the trial record"), s("ruth_wide", .5, .45, 1, 1.15), s("rec_party", .5, .5, 1.05, 1.2, "the trial record", 1.4)],
 "10": [s("p_gray_det", .6, .3, 1, 1.15, "Judd Gray, arrested"), s("p_pair_judd", .5, .4, 1, 1.15), s("o_sash", .5, .5, 1, 1.15, il), s("p_ruth_chin", .5, .4, 1, 1.15)],
 "11": [s("p_crowd_night", .3, .5, 1, 1.12, "outside Sing Sing, 1928"), s("p_ruth_eyes", .5, .5, 1.05, 1.2), s("p_judd_eyes", .5, .5, 1.05, 1.2)]},
 "moods": {"1": "tension", "4": "dread", "5": "tension", "7": "chase", "9": "silence", "10": "reveal"}, "amb": {"2": "crowd", "4": "room", "7": "train", "9": "room"},
 "fx": {"1": [{"at": .1, "kind": "door"}], "6": [{"at": 3.4, "kind": "door"}], "9": [{"at": 3.2, "kind": "paper"}]}}
json.dump(J, open(D + "/story.json", "w"), indent=1)
import sys; sys.path.insert(0, D + "/../../../..")
from PIL import Image
print(sum(map(len, J["shots"].values())), "shots;", [x["src"] for v in J["shots"].values() for x in v if not os.path.exists(D + "/../../../../" + x["src"])])
