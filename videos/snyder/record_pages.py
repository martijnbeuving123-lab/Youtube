"""Real pages of the printed trial record (Internet Archive, John Jay College), cropped to the sentence the voice quotes, with that sentence marked."""
import json, os, subprocess, sys, io
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFilter, ImageOps, ImageEnhance
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); OFF = int(sys.argv[2]) if len(sys.argv) > 2 else 0
PICK = dict(loose=0, noneatall=3, jessie=1, try_=1, years=0, hello=0, boat=0, disturb=1, basket=0, jg=0)
H = {h[0]: h for h in json.load(open(D + "/sources/record_hits.json")) if h[4]}
def one(n):
    h = H[n]; v = h[1]; hit = h[3][PICK.get(n, 0)].split(" ")[0]; pg, xy = hit.split(":"); x, y, w, hh = map(int, xy.split(","))
    ID = f"peopleofstateofn0{v}snyd"; k = int(pg) + OFF
    base = f"https://iiif.archive.org/image/iiif/3/{ID}%2F{ID}_jp2.zip%2F{ID}_jp2%2F{ID}_{k:04d}.jp2"
    if not os.path.exists(f"{D}/sources/pg_{n}.jpg"):
        for _ in range(3):
            r = subprocess.run(["curl", "-sSL", "-m", "50", base + "/full/max/0/default.jpg"], capture_output=True).stdout
            if r[:2] == b"\xff\xd8": open(f"{D}/sources/pg_{n}.jpg", "wb").write(r); break
        else: return n, "FAIL"
    im = Image.open(f"{D}/sources/pg_{n}.jpg").convert("RGB"); W, Hh = im.size
    cw = 1500; ch = cw * 9 // 16; cx = min(max(x + w / 2, cw / 2), W - cw / 2) if W > cw else W / 2; cy = min(max(y + hh / 2, ch / 2), Hh - ch / 2)
    ov = Image.new("L", im.size, 0); d = ImageDraw.Draw(ov)
    rows = [(x - 10, y - 4, x + w + 10, y + hh + 6)] if hh < 80 else [(x - 10, y - 4, x + w + 10, y + hh // 2 + 2), (x - 10, y + hh // 2 + 4, x + w + 10, y + hh + 6)]
    for r in rows: d.rounded_rectangle(r, 8, fill=255)
    a = np.asarray(im, np.float32); m = np.asarray(ov.filter(ImageFilter.GaussianBlur(1.5)), np.float32)[..., None] / 255
    a = a * (1 - m) + a * np.array([1.0, .86, .28]) * m
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8)).crop((int(cx - cw / 2), int(cy - ch / 2), int(cx + cw / 2), int(cy + ch / 2))).resize((1920, 1080), Image.LANCZOS)
    im = ImageEnhance.Contrast(im).enhance(1.12); im.save(f"{D}/assets/img/rec_{n.strip('_')}.jpg", quality=93); return n, (W, Hh)
if __name__ == "__main__":
    N = list(H) if sys.argv[1] == "all" else sys.argv[1].split(",")
    with ThreadPoolExecutor(6) as ex: print(list(ex.map(one, N)))
