"""credits.json and credits.md: where every picture comes from and why we may use it."""
import glob, json, os, re, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__)); I = D + "/assets/img/"; sys.argv = ["x", "x"]
src = open(D + "/crops.py").read(); C = {}
def add(date, page, w, h, **k):
    for n in k: C[n] = (date, page)
for line in src.splitlines():
    if re.match(r"(add|E)\(\"19", line): exec(line.replace("E(", "add(", 1).replace(", ", ", 1, 1, ", 2).replace("1, 1, ", "", 1) if line.startswith("E(") else line)
WT = "Washington Times (Washington, D.C.), %s, p. %s"; LCN = "https://www.loc.gov/item/sn84026749/%s/ed-1/"
PD = "Public domain: published in the United States before 1931. Library of Congress, Chronicling America"
par = dict(re.findall(r'press\("(\w+)", "(\w+)"', open(D + "/plates.py").read())); par = {b: a for a, b in re.findall(r'press\("(\w+)", "(\w+)"', open(D + "/plates.py").read())}
SE = ("Object from the Sears, Roebuck catalogue No. 157, Fall 1928 (illustrative)", "https://archive.org/details/sears-roebuck-catalog-157-fall-1928", "Public domain: published in the United States before 1931", "Sears, Roebuck and Co.", "Internet Archive")
LC = {"berth": ("2012649450", "Sleeping berth in a railway car"), "diner": ("99401038", "Dining car, c. 1905"), "foyer": ("2007682413", "The Waldorf-Astoria, New York, 1902"), "palm": ("2007682416", "Palm garden, the Waldorf-Astoria, New York, 1902"), "waldorf": ("2002698719", "The Waldorf-Astoria, New York"), "observation": ("2014684539", "Observation car"), "singsing": ("2014711448", "Sing Sing prison"),
      "yard": ("2004665728", "Snapshot, in the New York Central yards, 1907"), "clinton": ("2016805431", "Clinton Square, Syracuse, 1905"), "penn": ("2004670", "Pennsylvania Station, New York, 1911"), "stair": ("2013649608", "The hall, Roosevelt House, New York, 1923"), "stair2": ("2004679226", "Interior, staircase, 1913")}
lc = json.load(open("/tmp/lc/credits.json")) if os.path.exists("/tmp/lc/credits.json") else {}
if "penn" in lc: LC["penn"] = (re.search(r"item/(\w+)", lc["penn"]["page"]).group(1), LC["penn"][1])
def one(n):
    if n[:4] == "rec_": return ("People v. Ruth Snyder and Henry Judd Gray, printed trial record, 1927: page with our highlight", "https://archive.org/details/peopleofstateofn01snyd", "Public domain (1927 court record)", "Supreme Court, Queens County", "Lloyd Sealy Library, John Jay College of Criminal Justice, via the Internet Archive (volumes 1 to 6)")
    if re.match(r"f0\d", n): d = f"{'1928' if n == 'f0113' else '1927'}-{n[1:3]}-{n[3:]}"; return ("Front page, " + WT % (d, 1), LCN % d, PD, "", "Library of Congress")
    if n == "o_chloro": return ("Chloroform drop bottle", "https://wellcomecollection.org/works/vghap8t6", "Public domain", "", "Wellcome Collection")
    if n == "o_bottle": return ("Green glass poison bottle", "https://wellcomecollection.org/works/uspmqt23", "CC BY 4.0", "Science Museum, London", "Wellcome Collection")
    if n[:2] == "o_": return SE
    b = re.sub(r"^[pnl]_", "", n); b = {"rail": "stair", "win": "house", "porch": "house", "gable": "house", "street": "crowd_street", "street2": "crowd_street", "door": "house", "roof": "house", "cars": "house"}.get(b, b)
    if b in LC and n not in ("n_door",): return (LC[b][1], f"https://www.loc.gov/item/{LC[b][0]}/", "No known restrictions on publication", "", "Library of Congress, Prints & Photographs Division")
    seen = set()
    while b not in C and b in par and b not in seen: seen.add(b); b = par[b]
    if b in ("ruth_wide", "ruth_studio", "eyes_ruth") and b not in C or b.startswith("ruth_wide") or b.startswith("ruth_studio"): return ("Ruth Snyder, 1927", "https://archive.org/details/doomed-ship-judd-gray", "Public domain: published in the United States before 1931", "", "from Judd Gray, Doomed Ship (1928), Internet Archive; also Wikimedia Commons, May Ruth Snyder")
    if b in ("judd_studio",): return ("Henry Judd Gray, 1927", "https://archive.org/details/doomed-ship-judd-gray", "Public domain: published in the United States before 1931", "", "from Judd Gray, Doomed Ship (1928), Internet Archive")
    if b in C: d, p = C[b]; return ("Press photograph (%s), " % b.replace("_", " ") + WT % (d, p), LCN % d, PD, "International Newsreel and others", "Library of Congress")
J = {}; bad = []
for f in sorted(glob.glob(I + "*.jpg")):
    n = os.path.basename(f)[:-4]
    if ".bg" in n or n.startswith("asis_"): continue
    c = one(n[2:] if n[:2] == "c_" else "o_x" if n == "story_door" else n)
    if c: J[n] = dict(zip(("title", "page", "license", "artist", "credit"), c))
    else: bad.append(n)
FT = {"tunnel": ("Interior, New York subway, 14th Street to 42nd Street, 1905", "00694394"), "empire1": ("Empire State Express, 1896", "mp73013300"), "el": ("104th Street curve, New York, elevated railway, 1899", "00694262"), "empire2": ("Empire State Express, 1905", "2021604051"), "diamond": ("Black Diamond Express, 1900 (illustrative)", "00694259")}
json.dump(J, open(D + "/credits.json", "w"), indent=1); o = ["# Credits", "", "## Pictures", ""]
g = {}
for n, c in J.items(): g.setdefault((c["title"], c["page"], c["license"], c["artist"], c["credit"]), []).append(n)
for k, v in sorted(g.items()): o.append(f"- **{k[0]}**. {k[3] + '. ' if k[3] else ''}{k[4]}. {k[2]}. {k[1]} ({', '.join(v)})")
o += ["", "## Film (Library of Congress, no known restrictions)", ""] + [f"- **{t}**. https://www.loc.gov/item/{i}/" for t, i in FT.values()]
o += ["", "## Drawings", "", "- Floor plans, doors and maps: our own (plan.py). Coastlines and borders in the maps: Natural Earth / GSHHS through basemap.", "", "Press photographs were cropped, cleaned of newsprint grain and, where they stand for night scenes, darkened. Sound is recreated. The narration is AI-generated. No AI pictures."]
open(D + "/credits.md", "w").write("\n".join(o) + "\n"); print(len(J), "credited; without:", bad)
