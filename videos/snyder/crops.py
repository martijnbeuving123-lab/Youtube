"""Cuts every press photograph from the Washington Times scans at the Library of Congress (sn84026749) at full resolution."""
import json, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
D = os.path.dirname(os.path.abspath(__file__)); NP = sys.argv[1]; P = "sn84026749"
# name: (date, page, x0, y0, x1, y1 in 636 x 784 units)
C = {}
def add(date, page, w, h, **k):
    for n, (a, b, c, d) in k.items(): C[n] = (date, page, a * 636 / w, b * 784 / h, c * 636 / w, d * 784 / h)
add("1927-03-22", 1, 1598, 2000, ruth_blonde=(97, 258, 428, 716), ruth_pony=(92, 832, 430, 1346), albert=(642, 650, 968, 1100), gray_det=(1187, 650, 1512, 1262), hide=(655, 1214, 972, 1556), head_deny=(262, 78, 1535, 244), cap_hjgray=(1190, 1280, 1530, 1346))
add("1927-03-22", 2, 1591, 2000, albert_fish=(68, 1320, 396, 1836), house=(430, 1464, 940, 1836))
E = lambda d, p, **k: add(d, p, 636, 784, **k)
E("1927-03-23", 1, ruth_crowd=(330, 347, 458, 506))
E("1927-03-23", 2, ruth_cell=(32, 55, 160, 272), crowd_court=(167, 56, 376, 178), gray_sig=(384, 56, 598, 178), ruth_hat=(250, 254, 342, 512), mrs_gray=(353, 254, 446, 512))
E("1927-03-24", 1, haddon_stand=(178, 552, 237, 696), head_loveless=(172, 222, 606, 248))
E("1927-03-24", 2, gray_big=(34, 62, 166, 270), gray_a=(177, 66, 280, 188), gray_b=(287, 66, 386, 188), gray_c=(497, 66, 600, 186))
E("1927-04-18", 1, gray_specs=(179, 312, 310, 540), ruth_profile=(325, 155, 598, 486), scudder=(467, 515, 603, 651), head_trial=(25, 153, 317, 300))
E("1927-04-19", 1, ruth_leaves=(110, 290, 244, 530), sketch_court=(36, 548, 390, 756))
E("1927-04-19", 2, newcombe=(139, 73, 187, 186), crowd_street=(192, 73, 346, 186), crowd_cam=(378, 73, 503, 186), hazelton=(249, 226, 378, 459))
E("1927-04-20", 1, ruth_seated=(32, 298, 162, 594), ruth_glare=(250, 294, 378, 581), ruth_finger=(250, 602, 378, 751))
E("1927-04-26", 1, sketch_full=(38, 60, 606, 250), head_drunk=(100, 340, 612, 408))
E("1927-04-27", 1, ruth_table=(34, 202, 314, 382), fidgeon=(107, 420, 238, 636), head_confession=(28, 30, 606, 120))
E("1927-04-28", 1, haddon_sit=(477, 552, 606, 711))
E("1927-04-29", 1, ruth_chin=(178, 302, 383, 566))
E("1927-04-29", 2, hanson=(165, 65, 268, 234), exhibit=(275, 65, 395, 234), willis=(402, 65, 497, 234), neighbours=(34, 288, 161, 588), schneider=(325, 290, 458, 554), mathis=(544, 292, 603, 411))
E("1927-04-30", 1, jurors_walk=(110, 458, 313, 588))
E("1927-05-05", 1, gray_star=(402, 150, 600, 510))
E("1927-05-05", 2, haddon_det=(470, 508, 600, 716))
E("1927-05-07", 1, eyes_ruth=(108, 293, 317, 355), eyes_judd=(108, 401, 317, 463))
E("1927-05-07", 2, jury_return=(390, 296, 598, 431))
E("1927-05-09", 1, jurors12=(32, 710, 603, 754))
E("1927-05-10", 1, ruth_read=(32, 145, 236, 371), verdict3=(32, 433, 236, 694), head_fit=(28, 26, 470, 86))
E("1927-05-13", 1, pair=(102, 255, 528, 520), head_die=(20, 26, 610, 98))
E("1928-01-12", 2, albert_boat=(254, 72, 350, 226))
E("1928-01-13", 1, crowd_night=(182, 556, 598, 730), head_forgive=(176, 138, 612, 312))
E("1928-01-13", 2, gates=(107, 555, 383, 724))
def get(it):
    n, (d, p, a, b, c, e) = it; o = f"{D}/assets/img/{n}.jpg"
    if os.path.exists(o) and os.path.getsize(o) > 15000 and "--force" not in sys.argv: return n, "have"
    base = json.load(open(f"{NP}/{P}_{d}.json"))["page"][0]["info"].rsplit("/info.json", 1)[0]; k = int(re.search(r"(\d{4})$", base).group(1)) + p - 1
    r = f"pct:{a / 6.36:.3f},{b / 7.84:.3f},{(c - a) / 6.36:.3f},{(e - b) / 7.84:.3f}"
    for t in range(4):
        x = subprocess.run(["curl", "-sS", "-m", "45", f"{base[:-4]}{k:04d}/{r}/pct:80/0/default.jpg"], capture_output=True).stdout
        if x[:2] == b"\xff\xd8": open(o, "wb").write(x); return n, len(x)
        time.sleep(2 * t + 1)
    return n, "FAIL"
if __name__ == "__main__":
    with ThreadPoolExecutor(6) as ex:
        for r in ex.map(get, C.items()): print(*r, end=" | ")
