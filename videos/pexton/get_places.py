"""Real places of the case from Wikimedia Commons, by file name (Special:FilePath), licence read from the file page. Run from repo root."""
import sys, os, re, html, time, urllib.request, urllib.parse, io
sys.path.insert(0, "tools"); import credits as cr
from PIL import Image
UA = "PrecinctArchiveBot/0.2 (https://www.youtube.com/@precinctarchive) python-urllib"; V = "videos/pexton"
WANT = {
 "place_tree": "Tree at the corner of Albert Street and Mornington Place, Camden, April 2026.jpg",
 "place_row": "3-7 Mornington Place, Camden Town, April 2026.jpg",
 "place_street": "Mornington Place, Camden Town - geograph.org.uk - 1069455.jpg",
 "crescent": "2-12 Mornington Crescent, Camden Town, April 2026.jpg",
 "crescent_sign": "Mornington Crescent street sign.jpg",
 "station": "Mornington Crescent tube station 2024-02-08.jpg",
 "bailey": "Old Bailey October 2022.jpg",
 "bailey_roof": "Old Bailey with roof of Central Criminal Court.jpg",
 "bailey_sign": "Old bailey sign.jpg",
 "bailey_street": "View up Old Bailey from Ludgate Hill - geograph.org.uk - 5165223.jpg",
 "gloucester": "151-179 Gloucester Place, Marylebone, April 2021.jpg",
 "rcj1": "1264258 I Royal Courts of Justice, The Strand WC2A 2LL London 20250615 0001.jpg",
 "rcj2": "1264258 I Royal Courts of Justice, The Strand WC2A 2LL London 20250615 0005.jpg",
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
