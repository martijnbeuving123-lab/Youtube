"""Cards, timelines and schematic maps for the Chapman video (our own graphics).

    python3 videos/chapman/make_graphics.py

Writes videos/chapman/assets/cards/*.png (1920x1080). Words and figures are from the Old Bailey
record (t19030309-318); maps and plans are schematic, positions approximate.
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
SRC = "Source: Old Bailey Proceedings, t19030309-318"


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
    n = len(items); bw = 480 if n < 4 else 380; gap = (W - n * bw) / (n + 1)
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



# ---------- Chapman video cards ----------
TYPE = font(MONO, 44)


def letter(name, head, body, foot, hi=()):
    """Typed excerpt of a letter read at the trial (our transcription, not a facsimile)."""
    img, d = canvas()
    d.rectangle((260, 120, 1660, 960), fill=(222, 210, 182))
    d.text((310, 160), head, font=font(MONO_B, 40), fill=(60, 40, 30))
    y = 250
    for ln in textwrap.wrap(body, 46):
        d.text((310, y), ln, font=TYPE, fill=(40, 30, 24))
        for h in hi:
            if h in ln:
                x = 310 + d.textlength(ln[:ln.index(h)], font=TYPE)
                d.line((x, y + 52, x + d.textlength(h, font=TYPE), y + 52), fill=ACCENT, width=5)
        y += 62
    centered(d, 1000, foot, font(SERIF_I, 30), DIM)
    save(img, name, 0.35)


def quote(name, words, who):
    C.quote(P(name), words, who)


def contested(name, big, small, src):
    img, d = canvas()
    label(d, "CONTESTED", 260)
    for i, ln in enumerate(textwrap.wrap(big, 26)):
        centered(d, 400 + i * 110, ln, font(SERIF_B, 90), INK)
    centered(d, 700, small, font(SERIF_I, 46), DIM)
    centered(d, 900, src, font(SERIF_I, 30), DIM)
    save(img, name)


def doc(name, head, rows, foot, hi=()):
    """Typed reconstruction of a record entry (not a facsimile)."""
    img, d = canvas()
    d.rectangle((260, 140, 1660, 940), fill=(222, 210, 182))
    d.text((310, 180), head, font=font(MONO_B, 42), fill=(60, 40, 30))
    d.line((310, 245, 1610, 245), fill=(120, 90, 70), width=2)
    y = 290
    for k, v in rows:
        d.text((310, y), k, font=font(MONO, 34), fill=(110, 85, 65))
        y += 46
        for ln in textwrap.wrap(v, 44):
            d.text((340, y), ln, font=TYPE, fill=(40, 30, 24))
            for h in hi:
                if h in ln:
                    x = 340 + d.textlength(ln[:ln.index(h)], font=TYPE)
                    d.ellipse((x - 18, y - 10, x + d.textlength(h, font=TYPE) + 18, y + 64), outline=ACCENT, width=5)
            y += 60
        y += 24
    centered(d, 990, foot, font(SERIF_I, 30), DIM)
    save(img, name, 0.35)


def big(name, tag, lines, sub="", subcol=None):
    img, d = canvas()
    label(d, tag, 200, DIM)
    y = 380
    for i, (t, col) in enumerate(lines):
        centered(d, y, t, font(SERIF_B, 84), col); y += 120
    if sub:
        centered(d, y + 60, sub, font(SERIF_I, 44), subcol or DIM)
    save(img, name)


R = "Reconstruction from the trial record · " + SRC

quote("c02_perfect.png", "The only difference was that her hair had grown a little longer on the forehead. The face was perfect.",
      "Elizabeth Waymark, nurse · Old Bailey, 1903")
doc("c03_cert1.png", "DEATH · MARY ISABELLA CHAPMAN", [
    ("Date", "25 December 1897, the Prince of Wales, St Luke's"),
    ("Cause as certified", "phthisis (consumption)"),
    ("Certified by", "Dr Rogers")], R, hi=("phthisis",))
timeline("c04_three.png", "THREE DEATHS · THREE CERTIFICATES",
         [("1897", "'phthisis' · signed"), ("1901", "'intestinal obstruction' · signed"), ("1902", "no certificate · refused")], hi=2)
REG = [("Date", "April 3rd 1897"), ("Name of purchaser", "Mr. G. Chapman"),
       ("Name and quantity of poison", "1 ounce of tartar emetic"),
       ("Purpose for which it is required", "'take'?  'teke'?  (illegible)")]
doc("c05_register.png", "POISONS REGISTER · W. H. DAVIDSON, CHEMIST, HASTINGS", REG, R, hi=("illegible",))
doc("c13_register.png", "POISONS REGISTER · HASTINGS, 1897", REG, R, hi=("tartar emetic", "illegible"))
C.title(P("c06_title.png"), "PRECINCT ARCHIVE", "Case file: George Chapman · The Borough poisonings, 1897–1902")
quote("c10_ward.png", "Oh, our laws are different to your laws.", "George Chapman to John Ward · Old Bailey record")
img, d = canvas()
d.rectangle((560, 300, 1360, 760), fill=(196, 40, 30))
d.rectangle((590, 330, 1330, 730), outline=(240, 225, 200), width=4)
centered(d, 380, "POISON", font(SERIF_B, 110), (245, 232, 210))
centered(d, 520, "TARTAR EMETIC", font(MONO_B, 56), (245, 232, 210))
centered(d, 610, "Dose: … grain to … grain", font(MONO, 40), (245, 232, 210))
centered(d, 670, "To be used with caution", font(SERIF_I, 40), (245, 232, 210))
centered(d, 860, "The red label, found at the Crown, 25 October 1902 · reconstruction, not a photograph", font(SERIF_I, 32), DIM)
centered(d, 920, SRC, font(SERIF_I, 30), DIM)
save(img, "c14_label.png")
big("c15_grains.png", "ANALYSIS · THE DOSE", [("2 grains: 'might be fatal'", INK), ("12 grains: 'certainly'", INK),
    ("1 ounce: more than 400 grains", ACCENT)], "W. H. Davidson, chemist · interpretation: a register names, it does not warn")
quote("c18_doctor.png", "He said he had been a bit of a doctor.", "Jane Mumford · Old Bailey record")
quote("c19_knew.png", "He did not make me no answer—he said he knew.", "Elizabeth Waymark, nurse · Old Bailey record")
img, d = canvas()
label(d, "COFFIN PLATE · AS READ AT THE EXHUMATION", 150, DIM)
d.rounded_rectangle((520, 330, 1400, 650), 14, outline=CREAM, width=5, fill=(40, 34, 28))
centered(d, 380, "MARY ISABELLA CHAPMAN", font(SERIF_B, 62), CREAM)
centered(d, 470, "AGED 41 YEARS", font(SERIF_B, 54), CREAM)
centered(d, 550, "DIED DECEMBER 25TH, 1897", font(SERIF_B, 54), CREAM)
centered(d, 740, "certificate: phthisis", font(SERIF_I, 48), ACCENT)
centered(d, 960, R, font(SERIF_I, 30), DIM)
save(img, "c20_plate.png")
analysis("c21_analysis.png", "Why did Dr Rogers sign?", "drink, a wasting woman · interpretation")
quote("c24_capital.png", "Capital!", "Dr Stoker, finding Bessie Taylor at the piano · Old Bailey record")
tags("c25_four.png", [("STOKER", "intestinal obstruction"), ("SUNDERLAND", "trouble of the womb"),
                      ("THORPE", "hysteria"), ("COTTER", "cancer · none found")], "FOUR DOCTORS, FOUR OPINIONS · BESSIE TAYLOR, 1901")
letter("c26_pocket.png", "HIS POCKET BOOK · 13 FEBRUARY 1901",
       "February 13th, 1901, Wednesday. Bessie Taylor dead, at 1.30 a.m., with great sorrow, by G. Chapman.",
       "As read at the trial · our transcription · " + SRC, hi=("great sorrow",))
doc("c27_cert2.png", "DEATH · BESSIE CHAPMAN (BESSIE TAYLOR)", [
    ("Date", "13 February 1901, the Monument, Borough High Street"),
    ("Cause as certified", "intestinal obstruction, vomiting, and exhaustion"),
    ("Certified by", "J. M. Stoker")], R, hi=("obstruction",))
analysis("c28_analysis.png", "Four opinions, no post-mortem", "warning, or hindsight? · interpretation")
big("c30_crown.png", "THE CROWN · 213 BOROUGH HIGH STREET", [("A public house", INK), ("a landlord,", INK), ("a barmaid", ACCENT)],
    "1901–1902 · Maud Marsh, nineteen, answers his advertisement")
quote("c34_rabbit.png", "…unless it was the rabbit she had eaten.", "Eliza Marsh, her mother · Old Bailey record")
quote("c35_water.png", "I did not like him getting the water, and giving everything to her himself.", "Robert Marsh, her father · Old Bailey record")
quote("c36_never.png", "She will never get up no more.", "George Chapman, as recorded at the trial")
analysis("c38_analysis.png", "\"Tantamount to accusing someone of murder\"", "Dr Grapel's silence · interpretation")
big("c39_dead.png", "WEDNESDAY 22 OCTOBER 1902", [("12.30 p.m.", ACCENT), ("Maud Marsh dies", INK)],
    "about 3 p.m.: the Crown is open for business")
big("c40_landing.png", "ON THE LANDING", [("\"What use is it?\"", INK), ("he made no answer", ACCENT)],
    "Dr Stoker and George Chapman · Old Bailey record")
contested("c41_why.png", "Why this time?", "'perfectly ready to give a certificate' · '…had not Dr. Grapel been called in'",
          "Dr Stoker's evidence points both ways · " + SRC)
big("c44_procession.png", "SATURDAY 25 OCTOBER 1902", [("Royal Procession day", INK), ("coroner's office shut", INK),
    ("4.19 a.m.: telegram to the coroner", ACCENT)])
quote("c45_godley.png", "I know nothing about it … she has been in Guy's Hospital for the same sort of sickness.",
      "George Chapman to Inspector Godley · Old Bailey record")
lines_card("c46_found.png", "FOUND AT THE CROWN · 25 OCTOBER 1902", [
    "Medical books, a Pharmacopoeia, two syringes",
    "A book signed Klosowski; papers in Polish",
    "Funeral bills for Mary Isabella Spink and Bessie Taylor",
    "The red label from Hastings"], SRC)
lines_card("c47_marsh.png", "MAUD MARSH · DR THOMAS STEVENSON", [
    "Antimony in every part tested, even the brain",
    "Recovered: about 7¼ grains of the metal, equal to about 20 grains of tartar emetic",
    "Whole body, estimated: 25 to 30 grains",
    "Most in the bowel: a large dose within hours of death"], SRC)
big("c48_lymm.png", "LYMM, CHESHIRE · 22 NOVEMBER 1902", [("Bessie Taylor's grave", INK), ("is opened", ACCENT)],
    "St Mary's churchyard · 21 months after burial")
quote("c49_fresh.png", "No putrefaction and no odour.", "Dr Thomas Stevenson on Bessie Taylor, 21 months after burial")
tags("c50_bodies.png", [("SPINK", "5 years · 'almost life-like'"), ("TAYLOR", "21 months · 'fresh'"),
                        ("MARSH", "8 days · less decay than expected")], "THREE BODIES")
analysis("c51_analysis.png", "Preserved by poison?", "for: antimony in every organ · against: dry soil, elm coffin, an 18-foot grave")
doc("c52_charge.png", "CHARGE · 31 DECEMBER 1902", [
    ("Name", "Severino Klosowski, otherwise George Chapman"),
    ("Charged", "the murders of Mary Isabella Spink and Bessie Taylor (never tried)"),
    ("Reply", "\"I do not know the other fellow.\"")], R)
quote("c54_davidson.png", "I am positive he is the man.", "W. H. Davidson, chemist of Hastings, to the jury")
contested("c55_legend.png", "\"You've got Jack the Ripper at last!\"", "reported long after; not in the trial record",
          "No evidence links George Chapman to the murders of 1888")
big("c56_three.png", "THREE CERTIFICATES", [("consumption", INK), ("obstruction", INK), ("refused", ACCENT)],
    "what changed: a father, a second doctor, a post-mortem")
big("c57_names.png", "REMEMBERED", [("Mary Isabella Spink, 41", INK), ("Bessie Taylor, 36", INK), ("Maud Marsh, 19", INK)],
    "died 1897 · 1901 · 1902")
C.title(P("c58_end.png"), "PRECINCT ARCHIVE", "This case file is closed")

# ---------- schematic maps (positions approximate) ----------
def smap(name, head, pts, route=True, hi=None, box=(50.80, 51.95, -0.80, 0.70), note=""):
    img, d = canvas()
    label(d, head, 60, DIM)
    la0, la1, lo0, lo1 = box
    xy_ = lambda la, lo: (300 + (lo - lo0) / (lo1 - lo0) * 1320, 980 - (la - la0) / (la1 - la0) * 800)
    xs = [xy_(la, lo) for _, la, lo in pts]
    if route:
        d.line(xs, fill=ACCENT, width=5, joint="curve")
    for i, ((n, la, lo), (x, y)) in enumerate(zip(pts, xs)):
        col = ACCENT if i == hi else CREAM
        d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=col)
        d.text((x + 26, y - 26), n, font=font(SERIF_B, 40), fill=col)
    d.text((140, 1010), "Schematic, positions approximate · not to scale" + (" · " + note if note else ""), font=font(SERIF_I, 28), fill=DIM)
    save(img, name)

smap("m16_moves.png", "HASTINGS TO LONDON · 1897",
     [("Hastings, 1897", 50.856, 0.573), ("Prince of Wales, St Luke's", 51.526, -0.095)], hi=1)
timeline("m22_pubs.png", "FROM PUB TO PUB · 1897–1902",
         [("St Luke's", "the Prince of Wales"), ("Bishop's Stortford", "the Grapes"),
          ("Borough", "the Monument"), ("Borough", "the Crown")], hi=3)
smap("m32_stoker.png", "THE CROWN TO DR STOKER'S SURGERY · OCTOBER 1902",
     [("The Crown, 213 Borough High Street", 51.4985, -0.0925), ("221 New Kent Road", 51.4950, -0.0835)],
     hi=1, box=(51.490, 51.503, -0.100, -0.075), note="about half a mile")
smap("m09_leytonstone.png", "LEYTONSTONE · 1895",
     [("Wenzel's barber's shop, Church Lane", 51.5685, 0.0115), ("St Patrick's Cemetery", 51.5600, 0.0150)],
     route=False, hi=0, box=(51.552, 51.575, -0.005, 0.030))
