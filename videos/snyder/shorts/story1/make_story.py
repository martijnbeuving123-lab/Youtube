import json, os
D = os.path.dirname(os.path.abspath(__file__)); I = "videos/snyder/assets/img/"; il = "illustrative"
def s(n, cx, cy, a, b, tag=None, w=1): d = {"src": I + n + ".jpg", "c": [cx, cy], "z": [a, b], "w": w}; d.update({"tag": tag} if tag else {}); return d
J = {"speed": 1.12, "cta": "3", "hits": ["1", "9", "11"],
 "heads": [{"line": "1", "text": "KILLED HIM.|HID THE *JEWELS?*"}, {"line": "9", "text": "HER ONE|*QUESTION*"}, {"line": "10", "text": "WHO *LIED?*"}],
 "shots": {
 "1": [s("asis_mattress", .5, .56, 1, 1.12, "1928 catalogue, illustrative", 1.5), s("asis_s_p_albert", .5, .56, 1, 1.08, "Albert Snyder"), s("asis_ring", .5, .58, 1, 1.1, il, 1.2)],
 "2": [s("asis_s_p_house", .5, .56, 1, 1.08, "the Snyder house, 1927", 1.1), s("asis_s_p_albert_boat", .5, .56, 1, 1.08, "Albert Snyder on his boat", 1.6), s("asis_s_ruth_studio", .5, .56, 1, 1.08, "Ruth Snyder", 1.2), s("asis_s_f0322", .5, .56, 1, 1.08, "22 March 1927"), s("asis_s_p_ruth_eyes", .5, .56, 1, 1.08)],
 "3": [s("asis_s_p_ruth_profile", .5, .56, 1, 1.08, "Ruth Snyder, March 1927"), s("asis_s_p_crowd_cam", .5, .56, 1, 1.08), s("asis_s_p_ruth_finger", .5, .56, 1, 1.08)],
 "4": [s("asis_s_rec_loose", .5, .56, 1, 1.08, "the trial record"), s("asis_s_p_house_door", .5, .56, 1, 1.08), s("asis_ring", .6, .7, 1.4, 1.15, il)],
 "5": [s("asis_s_p_pair_ruth", .5, .56, 1, 1.08), s("asis_s_p_judd_studio", .5, .56, 1, 1.08, "Judd Gray"), s("asis_s_p_eyes_judd", .5, .56, 1, 1.08)],
 "6": [s("asis_s_p_clinton", .5, .56, 1, 1.08, "Syracuse, 1905"), s("story_door", .5, .5, 1, 1.04, "our drawing", 1.2)],
 "7": [s("asis_s_p_haddon_face", .5, .56, 1, 1.08, "his friend, Haddon Gray"), s("asis_s_o_phone", .5, .56, 1, 1.08, il), s("asis_s_p_yard", .5, .56, 1, 1.08, "New York, 1907"), s("asis_s_o_chloro", .5, .56, 1, 1.08, il)],
 "8": [s("n_stair", .5, .5, 1, 1.2, il), s("asis_s_p_albert_fish", .5, .56, 1, 1.08), s("asis_s_p_gray_star", .5, .56, 1, 1.08), s("asis_s_rec_ex90", .5, .56, 1, 1.08, "her sums, as printed in the record")],
 "9": [s("asis_s_p_ruth_table2", .5, .56, 1, 1.08), s("asis_s_p_ruth_glare2", .5, .56, 1, 1.08), s("asis_s_rec_slip", .5, .56, 1, 1.08, "the trial record"), s("asis_s_ruth_wide", .5, .56, 1, 1.08), s("asis_s_rec_party", .5, .56, 1, 1.08, "the trial record", 1.4)],
 "10": [s("asis_s_p_gray_det", .5, .56, 1, 1.08, "Judd Gray, arrested"), s("asis_s_p_pair_judd", .5, .56, 1, 1.08), s("asis_sash", .5, .5, 1, 1.12, il), s("asis_s_p_ruth_chin", .5, .56, 1, 1.08)],
 "11": [s("asis_s_p_crowd_night", .5, .56, 1, 1.08, "outside Sing Sing, 1928"), s("asis_s_p_ruth_eyes", .5, .56, 1, 1.08), s("asis_s_p_judd_eyes", .5, .56, 1, 1.08)]},
 "moods": {"1": "tension", "4": "dread", "5": "tension", "7": "chase", "9": "silence", "10": "reveal"}, "amb": {"2": "crowd", "4": "room", "7": "train", "9": "room"},
 "fx": {"1": [{"at": .1, "kind": "door"}], "6": [{"at": 3.4, "kind": "door"}], "9": [{"at": 3.2, "kind": "paper"}]}}
json.dump(J, open(D + "/story.json", "w"), indent=1)
import sys; sys.path.insert(0, D + "/../../../..")
from PIL import Image
print(sum(map(len, J["shots"].values())), "shots;", [x["src"] for v in J["shots"].values() for x in v if not os.path.exists(D + "/../../../../" + x["src"])])
