"""Cards, diagrams and the orientation maps for the Pearcey video (our own graphics).

    python3 videos/pearcey/make_graphics.py

Writes videos/pearcey/assets/cards/*.png (1920x1080). Words and figures are from the Old Bailey
record (t18901124-43); maps and plans are schematic, positions approximate.
"""
import os, sys, textwrap
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../tools"))
import cards as C
from cards import W, H, BG, INK, DIM, ACCENT, font, centered, grain, vignette

OUT = os.path.join(HERE, "assets/cards")
os.makedirs(OUT, exist_ok=True)
P = lambda n: os.path.join(OUT, n)
MONO, MONO_B, SERIF, SERIF_B, SERIF_I = C.MONO, C.MONO_B, C.SERIF, C.SERIF_B, C.SERIF_I
CREAM = (226, 214, 184)
SRC = "Source: Old Bailey Proceedings, t18901124-43"


def canvas():
    img = Image.new("RGB", (W, H), BG)
    return img, ImageDraw.Draw(img)


def save(img, name, s=0.5):
    vignette(grain(img), s).save(P(name))


def label(d, text, y=90, color=ACCENT):
    f = font(MONO_B, 38)
    centered(d, y, text, f, color)
    w = d.textlength(text, font=f)
    d.line((W / 2 - w / 2, y + 56, W / 2 + w / 2, y + 56), fill=color, width=2)


def para(d, x, y, text, f, fill, width, step):
    for ln in textwrap.wrap(text, width):
        d.text((x, y), ln, font=f, fill=fill); y += step
    return y


def analysis(name, title, sub=""):
    img, d = canvas()
    label(d, "ANALYSIS", 330)
    for i, ln in enumerate(textwrap.wrap(title, 30)):
        centered(d, 440 + i * 110, ln, font(SERIF_B, 92), INK)
    if sub:
        centered(d, 700, sub, font(SERIF_I, 46), DIM)
    save(img, name)


def lines_card(name, head, rows, sub="", tag=None):
    img, d = canvas()
    if tag:
        label(d, tag, 110)
    label(d, head, 200 if tag else 150, DIM)
    y = 340 if tag else 290
    for r in rows:
        d.text((300, y + 8), "—", font=font(SERIF_B, 54), fill=ACCENT)
        y = para(d, 380, y, r, font(SERIF, 56), INK, 46, 72) + 28
    if sub:
        centered(d, 960, sub, font(SERIF_I, 34), DIM)
    save(img, name)


def tags(name, items, head=""):
    img, d = canvas()
    if head:
        label(d, head, 120, DIM)
    n = len(items); bw = 480; gap = (W - n * bw) / (n + 1)
    for i, (t, sub) in enumerate(items):
        x = gap + i * (bw + gap); y = 360
        d.rounded_rectangle((x, y, x + bw, y + 360), 18, outline=CREAM, width=4, fill=(30, 27, 23))
        d.ellipse((x + 30, y + 30, x + 60, y + 60), outline=ACCENT, width=4)
        yy = y + 100
        for ln in textwrap.wrap(t, 14):
            d.text((x + 36, yy), ln, font=font(MONO_B, 50), fill=ACCENT); yy += 62
        para(d, x + 36, yy + 20, sub, font(SERIF_I, 38), INK, 22, 48)
    centered(d, 960, SRC, font(SERIF_I, 30), DIM)
    save(img, name)


def timeline(name, head, pts, hi=None):
    img, d = canvas()
    label(d, head, 150, DIM)
    x0, x1, y = 220, 1700, 560
    d.line((x0, y, x1, y), fill=DIM, width=4)
    for i, (k, what) in enumerate(pts):
        x = x0 + (x1 - x0) * i / (len(pts) - 1)
        col = ACCENT if i == hi else CREAM
        d.ellipse((x - 16, y - 16, x + 16, y + 16), fill=col)
        w = d.textlength(k, font=font(SERIF_B, 64))
        d.text((x - w / 2, y - 120), k, font=font(SERIF_B, 64), fill=col if i == hi else INK)
        for j, ln in enumerate(textwrap.wrap(what, 16)):
            w = d.textlength(ln, font=font(SERIF_I, 40))
            d.text((x - w / 2, y + 50 + j * 50), ln, font=font(SERIF_I, 40), fill=DIM)
    save(img, name)


# ---------- quotes and text cards ----------
C.quote(P("c01_mammal.png"), "All I can say is that it was the blood of a mammal.",
        "A. J. Pepper, surgeon · Old Bailey, December 1890")
img, d = canvas()
label(d, "WHAT A LABORATORY COULD PROVE IN 1890", 150, DIM)
for i, (w_, ok) in enumerate([("BLOOD", "yes"), ("A MAMMAL", "yes"), ("HUMAN", "no test until 1901")]):
    y = 330 + i * 150
    d.text((420, y), w_, font=font(SERIF_B, 90), fill=INK if i < 2 else ACCENT)
    d.text((1100, y + 20), ok, font=font(SERIF_I, 64), fill=CREAM if i < 2 else ACCENT)
d.line((420, 760, 1500, 760), fill=ACCENT, width=4)
save(img, "c03_proof.png")
C.title(P("c05_title.png"), "PRECINCT ARCHIVE", "Case file: Mary Pearcey · Camden Town, 1890")
C.quote(P("c09_letter.png"),
        "I would see you married fifty times over… I could bear that far better than parting with you for ever.",
        "Letter to Frank Hogg, 2 October 1888")
timeline("c10_timeline.png", "1888 – 1890",
         [("Oct 1888", "letters to Frank"), ("Nov 1888", "Frank marries Phoebe Styles"),
          ("Apr 1889", "Phoebe Hanslope born"), ("Dec 1889", "Christmas at Priory Street"),
          ("Oct 1890", "Friday the 24th")], hi=4)
analysis("c11_analysis.png", "His evidence and her letters do not agree", "a conflict in the record, not a finding")
C.text(P("c13_nursing.png"), "January – February 1890", "141 Prince of Wales Road · three weeks of nursing")
img, d = canvas()
label(d, "TEN MINUTES' WALK APART", 150, DIM)
for x, a, b in [(240, "141 PRINCE OF WALES ROAD", "Frank and Phoebe Hogg, Tiggy, his mother and sister"),
                (1010, "2 PRIORY STREET", "Mrs Pearcey, ground floor")]:
    d.text((x, 380), a, font=font(MONO_B, 44), fill=ACCENT)
    para(d, x, 470, b, font(SERIF_I, 50), INK, 26, 66)
d.line((W / 2, 360, W / 2, 760), fill=DIM, width=2)
save(img, "c14_addresses.png")
C.telegram(P("c15_note.png"), "A note in pencil, shown to her sister and then burned. Its words are not in the record.",
           "THURSDAY 23 OCTOBER 1890", "FINCHLEY ROAD STATION", "What the record says about it · not the note")
C.text(P("c16_mouse.png"), "Friday, 10 – 11 a.m.", "a mouse on the dresser · she goes out and buys a trap")
img, d = canvas()
label(d, "CONTESTED", 260)
centered(d, 400, "When did the glass break?", font(SERIF_B, 90), INK)
for i, (who, what) in enumerate([("AT THE TRIAL", "\"between three and four\""),
                                 ("POLICE COURT", "\"between four and half-past\"")]):
    d.text((420, 560 + i * 100), who, font=font(MONO_B, 42), fill=ACCENT)
    d.text((900, 556 + i * 100), what, font=font(SERIF_I, 52), fill=INK)
centered(d, 900, "Charlotte Piddington, next door · " + SRC, font(SERIF_I, 30), DIM)
save(img, "c19_contested.png")
C.text(P("c20_passage.png"), "6 p.m. · the passage lamp is out", "\"Mind.\"")
tags("c24_nut.png", [("BRASS NUT", "found by lamplight beside the body, Crossfield Road")], "FRIDAY 24 OCTOBER · 8.15 PM")
# nut fits the wheel (our diagram)
img, d = canvas()
label(d, "THE NUT FITTED", 120, DIM)
cx, cy = 760, 560
d.ellipse((cx - 260, cy - 260, cx + 260, cy + 260), outline=CREAM, width=10)
for a in range(0, 360, 30):
    import math
    d.line((cx, cy, cx + 250 * math.cos(math.radians(a)), cy + 250 * math.sin(math.radians(a))), fill=DIM, width=4)
d.ellipse((cx - 50, cy - 50, cx + 50, cy + 50), fill=(60, 54, 46), outline=CREAM, width=4)
hx = [(1260 + 60 * math.cos(math.radians(a)), 560 + 60 * math.sin(math.radians(a))) for a in range(0, 360, 60)]
d.polygon(hx, fill=(150, 120, 60), outline=ACCENT)
d.ellipse((1235, 535, 1285, 585), fill=BG)
d.line((1180, 560, 830, 560), fill=ACCENT, width=4)
d.polygon([(830, 560), (860, 546), (860, 574)], fill=ACCENT)
d.text((1160, 680), "nut from Crossfield Road", font=font(SERIF_I, 42), fill=INK)
d.text((520, 860), "the bassinette's wheel: \"corresponded in every way\"", font=font(SERIF_I, 42), fill=INK)
centered(d, 990, "Our diagram · " + SRC, font(SERIF_I, 30), DIM)
save(img, "c26_nutfits.png")
C.telegram(P("c27_note.png"), "About twenty past ten; cannot stop longer.", "PENCIL NOTE ON AN ENVELOPE",
           "LEFT BY FRANK HOGG · 2 PRIORY STREET · 24 OCTOBER", "Words as given in evidence · reconstruction")
C.text(P("c29_mortuary.png"), "Hampstead Mortuary", "Saturday 25 October · about 11 a.m.")
C.quote(P("c32_remark.png"), "Mrs. Hogg made some remark which I did not like; one word brought up another.",
        "as reported by the police searcher, Sarah Sawtell")
analysis("c33_analysis.png", "A remark written down by nobody", "reported five days later")
C.text(P("c34_sunday.png"), "Sunday 26 October", "building land beside the Finchley Road")
C.quote(P("c36_bond.png"),
        "They were round spots, similar in shape to splashes of mud that you see on walls or windows.",
        "Thomas Bond, FRCS, on the kitchen ceiling")
# window diagram
img, d = canvas()
label(d, "BROKEN FROM THE INSIDE", 110, DIM)
d.rectangle((700, 260, 1220, 860), outline=CREAM, width=10)
d.line((960, 260, 960, 860), fill=CREAM, width=6); d.line((700, 560, 1220, 560), fill=CREAM, width=6)
for (x0, y0) in [(705, 565), (965, 265)]:
    d.polygon([(x0 + 30, y0 + 40), (x0 + 200, y0 + 120), (x0 + 120, y0 + 260), (x0 + 60, y0 + 180)], fill=(28, 26, 22))
for i in range(9):
    x = 1300 + (i % 3) * 70; y = 420 + (i // 3) * 110
    d.polygon([(x, y), (x + 40, y + 12), (x + 18, y + 46)], fill=DIM)
d.text((1290, 300), "YARD", font=font(MONO_B, 44), fill=ACCENT)
d.text((380, 300), "KITCHEN", font=font(MONO_B, 44), fill=ACCENT)
d.line((560, 600, 690, 600), fill=ACCENT, width=5); d.polygon([(690, 600), (662, 586), (662, 614)], fill=ACCENT)
d.text((1260, 780), "fragments fell outside", font=font(SERIF_I, 42), fill=INK)
d.text((240, 780), "blood on the glass\nstill in the frame", font=font(SERIF_I, 42), fill=INK)
centered(d, 990, "Our diagram from Bond's evidence · not to scale", font(SERIF_I, 30), DIM)
save(img, "c37_window.png")
tags("c39_finds.png", [("NOVELETTES", "burnt under the copper, \"matted together with blood\""),
                       ("BUTTON", "in the dust-bin ashes; the jacket on the body lacked one"),
                       ("HAT", "charred remains under the kitchen fireplace")], "SECOND SEARCH · 30 OCTOBER")
img, d = canvas()
label(d, "A. J. PEPPER'S ANALYSIS · OCTOBER–NOVEMBER 1890", 150, DIM)
centered(d, 330, "35", font(SERIF_B, 220), INK)
centered(d, 580, "articles analysed", font(SERIF_I, 56), DIM)
centered(d, 680, "28", font(SERIF_B, 160), ACCENT)
centered(d, 870, "with blood on them", font(SERIF_I, 56), DIM)
save(img, "c40_tally.png")
C.quote(P("c43_mammal.png"),
        "All I can say is that it was the blood of a mammal; I can not say that any of the hairs were human.",
        "A. J. Pepper, on the spot from the prisoner's jacket")
analysis("c44_analysis.png", "Her explanation fitted the laboratory exactly", "an inference, not a fact from the file")
timeline("c45_timeline.png", "TELLING BLOOD APART",
         [("1853", "haemin crystals: it is blood"), ("1861", "measuring corpuscles"),
          ("1890", "Pearcey: \"a mammal\""), ("1901", "precipitin test: it is human")], hi=3)
lines_card("c46_pattern.png", "WHAT CONVICTED HER: A PATTERN",
           ["The pram at her door, then pushed from it", "The wheel nut where the body lay",
            "The dead woman's button in her dust-bin", "Blood on walls, ceiling, skirt and apron",
            "Scratched hands; a story that changed"], tag="ANALYSIS")
lines_card("c47_defence.png", "THE DEFENCE'S BEST POINTS",
           ["Mrs Rogers never picked her out of a line", "The grey skirt in the bedroom had no blood",
            "The searcher's account came five days late", "Phoebe Hogg was ill and \"not … very strong\""],
           SRC, tag="ANALYSIS")
analysis("c48_analysis.png", "Frank Hogg in the record", "in a furniture van all afternoon · never charged")
C.text(P("c53_2026.png"), "2026", "a novel, a BBC radio series, podcasts — the case returns")
img, d = canvas()
centered(d, 330, "Phoebe Hogg", font(SERIF_B, 110), CREAM)
centered(d, 520, "Phoebe Hanslope Hogg, \"Tiggy\"", font(SERIF_B, 96), CREAM)
centered(d, 650, "eighteen months old", font(SERIF_I, 56), DIM)
centered(d, 820, "remembered with respect", font(SERIF_I, 48), DIM)
save(img, "c55_names.png")
C.title(P("c56_end.png"), "PRECINCT ARCHIVE", "Case file closed")

# ---------- schematic maps (approximate lat/lon projected) ----------
PL = {"2 Priory Street": (51.5395, -0.1405), "141 Prince of Wales Road": (51.5455, -0.1500),
      "Crossfield Road": (51.5460, -0.1735), "Hamilton Terrace": (51.5320, -0.1815),
      "Finchley Road field": (51.5620, -0.1990), "Regent's Park": (51.5270, -0.1530),
      "Hampstead Heath": (51.5630, -0.1650)}


def xy(lat, lon):
    return 260 + (lon + 0.205) / 0.075 * 1400, 960 - (lat - 0.0 - 51.522) / 0.045 * 800


def base(head):
    img, d = canvas()
    label(d, head, 60, DIM)
    for n in ("Regent's Park", "Hampstead Heath"):
        x, y = xy(*PL[n]); d.ellipse((x - 120, y - 70, x + 120, y + 70), fill=(34, 40, 30))
        d.text((x - 110, y - 20), n, font=font(SERIF_I, 32), fill=DIM)
    d.text((140, 1010), "Schematic, positions approximate · not to scale", font=font(SERIF_I, 28), fill=DIM)
    return img, d


def dot(d, n, col=CREAM, r=12, dx=24, dy=-24):
    x, y = xy(*PL[n]); d.ellipse((x - r, y - r, x + r, y + r), fill=col)
    d.text((x + dx, y + dy), n, font=font(SERIF_B, 40), fill=col)
    return x, y


img, d = base("CAMDEN TOWN AND KENTISH TOWN, 1890")
dot(d, "2 Priory Street", ACCENT, 16); dot(d, "141 Prince of Wales Road", CREAM, 12, 24, -60)
save(img, "m07_camden.png")
img, d = base("FRIDAY 24 OCTOBER · ABOUT 3 P.M.")
a = dot(d, "141 Prince of Wales Road", CREAM, 12, 24, -60); b = dot(d, "2 Priory Street", ACCENT, 16)
d.line((a, b), fill=ACCENT, width=5)
d.text((b[0] - 300, b[1] + 40), "Phoebe and Tiggy, with the pram", font=font(SERIF_I, 38), fill=INK)
save(img, "m17_route1.png")
img, d = base("WHERE THINGS WERE FOUND · DISTANCES BY THE POLICE")
pts = [dot(d, "2 Priory Street", ACCENT, 16), dot(d, "Crossfield Road", CREAM, 12, 24, -60),
       dot(d, "Hamilton Terrace", CREAM, 12, -330, 20), dot(d, "Finchley Road field", CREAM, 12, 24, -24)]
for p, q, lab in [(pts[0], pts[1], "1 mile 1,660 yds"), (pts[1], pts[2], "1 mile 810 yds")]:
    for k in range(0, 20, 2):
        t0, t1 = k / 20, (k + 1) / 20
        d.line((p[0] + (q[0] - p[0]) * t0, p[1] + (q[1] - p[1]) * t0, p[0] + (q[0] - p[0]) * t1, p[1] + (q[1] - p[1]) * t1), fill=ACCENT, width=5)
    d.text(((p[0] + q[0]) / 2 + 10, (p[1] + q[1]) / 2 + 10), lab, font=font(MONO_B, 34), fill=INK)
d.text((pts[1][0] + 24, pts[1][1] - 10), "body, 7.10 pm", font=font(SERIF_I, 32), fill=DIM)
d.text((pts[2][0] - 330, pts[2][1] + 70), "pram, 7.30 pm", font=font(SERIF_I, 32), fill=DIM)
d.text((pts[3][0] + 24, pts[3][1] + 24), "child, Sunday", font=font(SERIF_I, 32), fill=DIM)
save(img, "m22_routes.png")

# kitchen plan (schematic)
img, d = canvas()
label(d, "2 PRIORY STREET · GROUND FLOOR (SCHEMATIC)", 80, DIM)
d.rectangle((300, 220, 1620, 900), outline=CREAM, width=6)
rooms = [((300, 220, 760, 900), "FRONT PARLOUR"), ((760, 220, 1180, 640), "BEDROOM\n(back parlour)"),
         ((1180, 220, 1620, 900), "KITCHEN")]
for (x0, y0, x1, y1), n in rooms:
    d.rectangle((x0, y0, x1, y1), outline=CREAM, width=4)
    d.text((x0 + 30, y0 + 30), n, font=font(MONO_B, 36), fill=ACCENT if n == "KITCHEN" else INK)
d.rectangle((760, 640, 1180, 900), outline=DIM, width=2); d.text((800, 740), "passage", font=font(SERIF_I, 38), fill=DIM)
d.line((1620, 400, 1620, 560), fill=ACCENT, width=14); d.text((1640, 450), "window\n(2 panes\nbroken)", font=font(SERIF_I, 32), fill=ACCENT)
d.rectangle((1220, 820, 1420, 890), outline=CREAM, width=3); d.text((1230, 780), "fireplace / copper", font=font(SERIF_I, 30), fill=INK)
d.rectangle((1500, 600, 1600, 860), outline=CREAM, width=3); d.text((1440, 560), "dresser", font=font(SERIF_I, 30), fill=INK)
d.text((1230, 330), "blood on walls\nand ceiling", font=font(SERIF_I, 40), fill=INK)
centered(d, 960, "Room layout simplified from the police evidence · not to scale", font(SERIF_I, 30), DIM)
save(img, "c31_plan.png")
print("cards:", len(os.listdir(OUT)))
