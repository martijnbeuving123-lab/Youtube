"""Real places of the case from Wikimedia Commons, by file name (Special:FilePath), licence read from the file page. Run from repo root."""
import sys, os, re, html, time, urllib.request, urllib.parse, io
sys.path.insert(0, "tools"); import credits as cr
from PIL import Image
UA = "PrecinctArchiveBot/0.2 (https://www.youtube.com/@precinctarchive) python-urllib"; V = "videos/little"
WANT = {
 "sd94a": "28-san-diego-highway-94.jpg", "sd94b": "36-san-diego-highway-94-805-interchange.jpg", "sd94c": "37-san-diego-fairmount-park-ridgeview-webster-highway-94-805.jpg",
 "sd94d": "California State Route 94, San Diego, California (15632693006).jpg", "sd94sign": "California 94 Sign.jpg", "sd94e": "Junction of Interstate 805 and California State Route 94, San Diego, California (15470848740).jpg",
 "gautier_cem": "Historic Gautier Cemetery.jpg", "birdlong_recon": "1977 Jackson MS BlkFem Skeletal Recon.jpg",
 "pas_depot": "L. and N. Depot, Pascagoula, Miss., March 1974 (28556076104).jpg", "pas_sign": "Pascagoula sign.jpg", "pas_bridge": "Night Bridge - panoramio.jpg", "ingalls": "Ingalls Shipbuilding.JPEG",
 "sunset_a": "Interstate 44 East at Exit 277A, Route 366 East, Watson Rd exit (1991).jpg", "sunset_b": "Interstate 270 North at Exits 5B-A, Interstate 44 & US 50, Route 366 East exits (1989).jpg",
 "lw1": "LITTLE WOODS AREA - NARA - 544302.jpg", "lw2": "LittleWoodsCamps1972.jpg", "lw3": "Little Woods.jpg",
 "court_la": "Clarashortridgefoltzcriminaljusticecenter.JPG", "court_la2": "C.S. Foltz Criminal Justice Center.jpg",
 "fbi1": "FBI Headquarters.jpg", "fbi2": "Edgar Hoover Building in Washington DC at sunset.jpg",
 "wise": "Decatur June 2018 01 (Wise County Courthouse).jpg", "wise2": "Wise County Courthouse Decatur, TX.JPG",
 "missriver": "Fog on Mississippi River.jpg", "missriver2": "Record Lows of the Mississippi River by Memphis.jpg",
 "la1": "Florence, Los Angeles, California 01.jpg", "la2": "Hooper and 20th.jpg", "la3": "Florence, Los Angeles, California 02.jpg", "harbor": "Harbor Freeway.jpg",
 "sdmarket": "San Diego 415 Market Street.jpg", "alachua": "Alachua Army Airfield - 1949 - Florida.jpg",
}
def get(u, n=8):
    for i in range(n):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=40).read()
        except Exception as e:
            if i == n - 1 or getattr(e, 'code', 0) in (400, 404): raise
            w = int(getattr(e, "headers", {}).get("Retry-After") or 12) if hasattr(e, "headers") else 8; time.sleep(min(w, 600) + 2)
c = cr.load(V); strip = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()
for k, f in WANT.items():
    if k in c and os.path.exists(f"{V}/assets/img/{k}.jpg"): continue
    try:
        q = urllib.parse.quote(f.replace(" ", "_")); page = f"https://commons.wikimedia.org/wiki/File:{q}"
        t = html.unescape(get(page).decode("utf8", "replace")); m = re.search(r'licensetpl_short"[^>]*>([^<]+)', t); lic = m.group(1).strip() if m else ""
        a = re.search(r'id="fileinfotpl_aut".*?</td>\s*<td[^>]*>(.*?)</td>', t, re.S); art = strip(a.group(1))[:80] if a else ""
        if not re.match(r"(CC0|CC BY(-SA)? \d|Public domain)", lic): print("NO", k, lic); continue
        m5 = __import__("hashlib").md5(f.replace(" ", "_").encode()).hexdigest(); raw = None
        for w in (1920, 1280, 960, 500):
            try: raw = get(f"https://upload.wikimedia.org/wikipedia/commons/thumb/{m5[0]}/{m5[:2]}/{q}/{w}px-{q}"); break
            except Exception as e: print("  ", k, w, e, flush=True)
        im = Image.open(io.BytesIO(raw)).convert("RGB")
        im.thumbnail((2600, 2600)); im.save(f"{V}/assets/img/{k}.jpg", quality=93)
        c[k] = {"title": f, "page": page, "license": lic, "artist": art, "credit": "Wikimedia Commons", "kind": "case"}; cr.save(V, c)
        print("OK", k, im.size, lic, art, flush=True)
    except Exception as e: print("FAIL", k, e, flush=True)
    time.sleep(5)
