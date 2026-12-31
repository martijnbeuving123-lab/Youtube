"""Real newspaper close-ups: finds a phrase by its ALTO word coordinates (Library of Congress), crops the column 16:9 and marks the words.
python videos/gillette/clips.py <folder with idx.json> [name ...]"""
import json, re, subprocess, sys, os, io
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageFile, ImageDraw, ImageFilter, ImageOps
import xml.etree.ElementTree as ET
P = sys.argv[1]; V = os.path.dirname(os.path.abspath(__file__)); idx = json.load(open(f"{P}/idx.json")); os.makedirs(f"{P}/alto", exist_ok=True)
J = {  # name: (page, start words, number of words marked, width in units, vertical shift)
 "n_web": ("1906-11-23_sn83030272_6", "PROSECUTOR SPRINGS", 0, 3900, .35), "n_520": ("1906-11-23_sn83030272_6", "far inside of", 0, 3700, 0, [("620", 5), ("between them", 6), ("wna a suit", 3), ("was a suit", 3)]), "n_boys": ("1906-11-23_sn83030272_6", "keeping close", 10, 3700, 0),
 "n_racket": ("1906-11-22_sn83030272_1", "tennis racket in a", 7, 3700, 0), "n_cry": ("1906-11-22_sn83030272_1", "two syllable cry", 3, 3700, 0), "n_sharp": ("1906-11-22_sn83030272_1", "penetrating", 1, 3700, 0),
 "n_anyold": ("1906-11-22_sn83030272_2", "hotel will do that", 8, 3700, 0), "n_tonight": ("1906-11-22_sn83030272_2", "forget to come for", 5, 3700, 0), "n_register": ("1906-11-22_sn83030272_2", "Carl Graham Albany", 3, 3700, 0),
 "n_lovely": ("1906-11-22_sn83030272_2", "having a lovely", 4, 3700, 0), "n_hatrack": ("1906-11-22_sn83030272_2", "The girl took", 7, 3700, 0), "n_eat": ("1906-11-22_sn83030272_2", "Eat enough", 2, 3700, 0),
 "n_fixhat": ("1906-11-23_sn83030272_6", "fix my hat", 3, 3700, 0), "n_afraid": ("1906-11-23_sn83030272_6", "was afraid that if", 12, 3700, 0), "n_log": ("1906-11-23_sn83030272_6", "hidden under a log", 4, 3700, 0), "n_reward": ("1906-11-23_sn83030272_6", "reward of", 3, 3700, 0),
 "n_story": ("1906-11-29_sn83030272_5", "TELLS HIS STORY", 0, 3900, .35), "n_end": ("1906-11-29_sn83030272_5", "stood up in the boat", 5, 3700, 0), "n_expensive": ("1906-12-01_sn83030272_2", "wore expensive", 2, 3700, 0), "n_carl": ("1906-12-01_sn83030272_2", "Big Moose Lake with", 6, 3700, 0),
 "n_swamp": ("1906-12-01_sn83030272_2", "infested with", 3, 3700, 0), "n_ashore": ("1906-12-01_sn83030272_2", "swam ashore and left", 5, 3700, 0), "n_eleven": ("1906-12-05_sn83030272_2", "eleven votes", 2, 3700, 0), "n_wardracket": ("1906-12-05_sn83030272_2", "tennis racket that I", 6, 3700, 0),
 "n_premed": ("1906-12-01_sn83030193_8", "premeditated murder was ever", 8, 0, 0), "n_arrest": ("1906-07-15_sn83030272_1", "GILLETTE ARRESTED", 0, 3900, .35), "n_guilty": ("1906-12-05_sn83030272_1", "GILLETTE GUILTY", 0, 3900, .3), "n_billy": ("1906-11-20_sn83030272_2", "Billy Brown", 2, 3700, 0),
 "n_trust": ("1906-12-27_sn87057928_3", "thought I could trust", 5, 0, 0), "n_dead": ("1906-12-27_sn87057928_3", "back dead", 2, 0, 0), "n_goodby": ("1906-12-27_sn87057928_3", "bidding good-by to", 5, 0, 0), "n_busi": ("1906-12-27_sn87057928_3", "so businesslike that", 2, 0, 0), "n_happy": ("1906-12-27_sn87057928_3", "can then be happy", 4, 0, 0),
 "n_nolegal": ("1908-03-31_sn82014248_1", "legal mistake was", 3, 0, 0), "n_nomistake": ("1908-03-31_sn82014248_1", "NO MISTAKE IN", 0, 0, .3), "n_laundry": ("1906-07-15_sn83030272_1", "laundry", 1, 3700, 0)}
T_OF = {"t_520": "n_520", "t_boys": "n_boys", "t_log": "n_log", "t_ward": "n_wardracket", "t_register": "n_register", "t_tonight": "n_tonight", "t_hatrack": "n_hatrack", "t_eleven": "n_eleven", "t_end": "n_end", "t_racket": "n_racket", "t_cry": "n_cry", "t_exp": "n_expensive"}
for a, b in T_OF.items(): J[a] = J[b]
TALL = set(T_OF)
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
def alto(k):
    f = f"{P}/alto/{k}.xml"; m = re.search(r"iiif/service:(.*?)/full", idx[k][0])[1].replace(":", "/")
    if not os.path.exists(f) or os.path.getsize(f) < 5000: subprocess.run(["curl", "-s", "-m", "80", "-o", f, f"https://tile.loc.gov/storage-services/service/{m}.xml"])
    t = re.sub(r'xmlns="[^"]*"', "", open(f, encoding="utf8", errors="ignore").read(), count=1); r = ET.fromstring(t); pg = r.find(".//Page"); W, H = float(pg.get("WIDTH")), float(pg.get("HEIGHT")); L = []
    for ln in r.iter("TextLine"):
        for w in ln.iter("String"): L.append((norm(w.get("CONTENT", "")), float(w.get("HPOS")), float(w.get("VPOS")), float(w.get("WIDTH")), float(w.get("HEIGHT")), float(ln.get("HPOS")), float(ln.get("WIDTH"))))
    return L, W, H
def job(n):
    k, ph, cnt, wid, sh = J[n][:5]; extra = J[n][5] if len(J[n]) > 5 else []
    try:
        L, W, H = A[k]; q = [norm(x) for x in ph.split()]; hit = None
        for i in range(len(L)-len(q)):
            if all(L[i+j][0] == q[j] or (len(q[j]) > 4 and (L[i+j][0].startswith(q[j]) or q[j].startswith(L[i+j][0]) and len(L[i+j][0]) > 3)) for j in range(len(q))): hit = i; break
        if hit is None: return n, "NOT FOUND"
        ws = L[hit:hit+max(cnt, 1)]; x0 = min(w[1] for w in ws); cy = sum(w[2] for w in ws)/len(ws)
        near = [w for w in L if abs(w[2]-cy) < 1500 and abs(w[5]-L[hit][5]) < 700 and w[6] > 1200]; c0 = sorted(w[5] for w in near)[len(near)//2] if near else L[hit][5]; cw = max([w[6] for w in near] or [2800])
        wid = max(cw*1.22, 2600); tall = n in TALL; wid = cw*1.12 if tall else wid; left = min(max(0, c0+cw/2-wid/2), W-wid); ht = wid*(1.6 if tall else 9/16); top = max(0, cy-ht*(.5-sh))
        m = re.search(r"iiif/(service:.*?)/full", idx[k][0])[1]
        b = subprocess.run(["curl", "-s", "-m", "80", f"https://tile.loc.gov/image-services/iiif/{m}/pct:{left/W*100:.3f},{top/H*100:.3f},{wid/W*100:.3f},{ht/H*100:.3f}/full/0/default.jpg"], capture_output=True).stdout
        ImageFile.LOAD_TRUNCATED_IMAGES = True; im = Image.open(io.BytesIO(b)).convert("L"); im = ImageOps.autocontrast(im, cutoff=(1, 4)).resize((1920, 3072) if tall else (1920, 1080), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
        col = ImageOps.colorize(im, black=(26, 20, 16), white=(244, 234, 208)); s = 1920/wid
        for e, c in extra:
            q2 = [norm(x) for x in e.split()]
            for i in range(max(0, hit-120), min(len(L)-6, hit+160)):
                if all(L[i+j][0] == q2[j] for j in range(len(q2))): ws = (ws if cnt else []) + L[i:i+c]; cnt = 1; break
        bx = [[(w[1]-left)*s-7, (w[2]-top)*s-7, (w[1]+w[3]-left)*s+9, (w[2]+w[4]-top)*s+9] for w in ws] if cnt else []
        os.makedirs(f"{V}/assets/marks", exist_ok=True); json.dump(bx, open(f"{V}/assets/marks/{n}.json", "w"))
        col.save(f"{V}/assets/img/{n}.jpg", quality=92); return n, "ok"
    except Exception as e: return n, repr(e)[:150]
names = sys.argv[2:] or list(J); A = {}
with ThreadPoolExecutor(5) as ex:
    ks = sorted({J[n][0] for n in names}); A = dict(zip(ks, ex.map(alto, ks))); print([r for r in ex.map(job, names) if r[1] != "ok"])
