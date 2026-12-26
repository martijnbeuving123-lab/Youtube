#!/usr/bin/env python3
"""Real photos and video of a modern case, from sources whose licence we can show.

    python3 tools/case_media.py --search-police "murder jailed"          # Met Police newsroom: images and licence
    python3 tools/case_media.py --search-commons "bodycam 2021"          # Wikimedia Commons: photos and video
    python3 tools/case_media.py videos/<slug> <name>=<page url> [...]    # download + credit

<page url> is a Met Police newsroom image page (https://news.met.police.uk/images/...) or a Wikimedia Commons file
page. Images go to assets/img/, video to assets/casefootage/ (never graded, slowed or altered by tools/render.py).
Accepted licences only: "Media Use" (Met Police), public domain, CC0, CC BY, CC BY-SA, OGL. Everything else is
refused: a photo found on a news site belongs to that agency and gets the video claimed or removed.
"""
import html
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import credits as cr  # noqa: E402

UA = "PrecinctArchiveBot/0.2 (https://www.youtube.com/@precinctarchive) python-urllib"
MET = "https://news.met.police.uk"
COMMONS = "https://commons.wikimedia.org/w/api.php"
FREE = re.compile(r"^(public domain|pd\b|cc0|cc by(-sa)? \d|cc-by(-sa)?-\d|ogl|open government)", re.I)


def get(url, tries=3):
    for i in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code != 429 or i == tries - 1:
                sys.exit(f"{url}: HTTP {e.code}" + (" (rate limit: try again later in the run)" if e.code == 429 else ""))
            wait = min(int(e.headers.get("Retry-After") or 20), 120)
            print(f"  rate limit, waiting {wait}s", file=sys.stderr, flush=True)
            time.sleep(wait)


def strip(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()


def allowed(licence):
    return licence == "Media Use" or bool(FREE.match(licence or ""))


def met_page(url):
    t = get(url).decode("utf-8", "replace")
    lic = re.search(r'license_name">\s*([^<]+)', t)
    title = re.search(r'panel__title">([^<]+)', t)
    dl = re.search(r'https://mnd-assets\.mynewsdesk\.com/image/upload/fl_attachment/[\w./-]+', t)
    return {"title": strip(title.group(1)) if title else url, "license": lic.group(1).strip() if lic else "",
            "url": dl.group(0) if dl else "", "artist": "Metropolitan Police", "credit": "Metropolitan Police newsroom", "page": url}


def commons_info(titles=None, search=None):
    q = {"action": "query", "format": "json", "prop": "imageinfo", "iiprop": "url|mime|extmetadata", "iiurlwidth": 1920}
    q.update({"titles": titles} if titles else {"generator": "search", "gsrnamespace": 6, "gsrlimit": 30, "gsrsearch": search})
    out = []
    for p in json.loads(get(COMMONS + "?" + urllib.parse.urlencode(q))).get("query", {}).get("pages", {}).values():
        if not p.get("imageinfo"):
            continue
        ii = p["imageinfo"][0]
        m = {k: strip(v.get("value", "") if isinstance(v.get("value"), str) else "") for k, v in ii["extmetadata"].items()}
        video = ii["mime"].startswith("video") or ii["mime"] == "application/ogg"
        out.append({"title": p["title"], "license": m.get("LicenseShortName", ""), "mime": ii["mime"], "video": video,
                    "url": ii["url"] if video else ii.get("thumburl") or ii["url"], "artist": m.get("Artist", ""),
                    "credit": m.get("Credit", "")[:200], "page": ii["descriptionurl"], "date": m.get("DateTimeOriginal", "")[:20]})
    return out


def fetch(vdir, name, page, credits):
    host = urllib.parse.urlparse(page).netloc
    if host == "news.met.police.uk":
        info = met_page(page)
    elif host == "commons.wikimedia.org":
        found = commons_info(titles=urllib.parse.unquote(page.split("/wiki/", 1)[1]).replace("_", " "))
        info = found[0] if found else sys.exit(f"{name}: not on Commons")
    else:
        sys.exit(f"{name}: {host} is not an accepted source (see the top of this file)")
    if not allowed(info["license"]):
        sys.exit(f"{name}: licence '{info['license'] or 'unknown'}' is not free to use; choose another picture")
    if not info["url"]:
        sys.exit(f"{name}: no download on {page}")
    video = info.get("video")
    out = f"{vdir}/assets/casefootage/{name}.mp4" if video else f"{vdir}/assets/img/{name}.jpg"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    raw = out + ".raw"
    open(raw, "wb").write(get(info["url"]))
    opts = ["-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p"] if video else ["-frames:v", "1", "-q:v", "2"]
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", raw, *opts, out], check=True)
    os.remove(raw)
    credits[name] = {k: info[k] for k in ("title", "page", "license", "artist", "credit")} | {"kind": "casefootage" if video else "case"}
    print(f"{name} -> {out}  [{info['license']}]  {info['title'][:80]}")


def main():
    a = sys.argv[1:]
    if len(a) < 2:
        sys.exit(__doc__)
    if a[0] == "--search-police":
        t = get(f"{MET}/search?" + urllib.parse.urlencode({"q": a[1]})).decode("utf-8", "replace")
        print("\n".join(sorted({MET + u for u in re.findall(r'(/(?:images|pressreleases|news)/[\w-]+-\d+)', t)})) or "nothing found")
        return
    if a[0] == "--search-commons":
        for i in commons_info(search=a[1]):
            print(f"{'OK ' if allowed(i['license']) else 'NO '} {'video' if i['video'] else 'image'}  {i['license'][:16]:16} {i['page']}")
        return
    vdir = a[0].rstrip("/")
    credits = cr.load(vdir)
    for spec in a[1:]:
        name, page = spec.split("=", 1)
        fetch(vdir, name, page, credits)
        cr.save(vdir, credits)


if __name__ == "__main__":
    main()
