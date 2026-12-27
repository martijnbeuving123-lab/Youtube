"""Cards, diagrams and the orientation map for the Seddon video (our own graphics).

    python3 videos/seddon/make_graphics.py

Writes videos/seddon/assets/cards/*.png (1920x1080). Figures are from the Old Bailey record
(t19120227-48); the map is schematic, positions approximate.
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


def contested(name, title, rows=()):
    img, d = canvas()
    label(d, "CONTESTED", 200 if rows else 330)
    y = 300 if rows else 440
    for ln in textwrap.wrap(title, 32):
        centered(d, y, ln, font(SERIF_B, 84), INK); y += 100
    y += 40
    for who, what in rows:
        d.text((360, y), who, font=font(MONO_B, 40), fill=ACCENT)
        d.text((760, y), what, font=font(SERIF_I, 48), fill=INK); y += 90
    save(img, name)


def lines_card(name, head, rows, sub=""):
    img, d = canvas()
    label(d, head, 150, DIM)
    y = 290
    for r in rows:
        d.text((300, y + 8), "—", font=font(SERIF_B, 54), fill=ACCENT)
        y = para(d, 380, y, r, font(SERIF, 56), INK, 46, 72) + 28
    if sub:
        centered(d, 960, sub, font(SERIF_I, 34), DIM)
    save(img, name)


def doc(name, header, sub, body, foot):
    C.telegram(P(name), body, header, sub, foot)


# ---------- simple cards ----------
C.text(P("c01_grains.png"), "2.01 grains", "arsenic that nobody ever weighed")
C.title(P("c05_title.png"), "PRECINCT ARCHIVE", "Case file: Seddon · London, 1911–1912")
C.quote(P("c08_price.png"), "I am always open to buy property at a price.", "F. H. Seddon, autumn 1911")
lines_card("c10_ledger.png", "ELIZA BARROW'S PROPERTY, 1910",
           ["£1,600 India Stock (3½ per cent)", "Lease of the Buck's Head public house — £105 a year",
            "The barber's shop next door — £50 a year", "Finsbury Savings Bank — over £200",
            "A cash box of coin and banknotes"], "Source: Old Bailey Proceedings, t19120227-48")
# the deal: two columns
img, d = canvas()
label(d, "THE BARGAIN, 1910–1911", 150, DIM)
for x, head, rows in [(220, "BARROW GAVE", ["£1,600 India Stock", "The Buck's Head lease", "The barber's shop"]),
                      (1040, "SEDDON GAVE", ["An annuity for life:", "\"about £3 a week\"", "Her rooms"])]:
    d.text((x, 300), head, font=font(MONO_B, 44), fill=ACCENT)
    for i, r in enumerate(rows):
        d.text((x, 400 + i * 95), r, font=font(SERIF, 60), fill=INK)
d.line((W / 2, 300, W / 2, 700), fill=DIM, width=2)
centered(d, 820, "The payments stop when she dies.", font(SERIF_I, 56), CREAM)
save(img, "c12_deal.png")
analysis("c13_analysis.png", "A legal bargain?", "the prosecution's reading of the annuity")
C.text(P("c15_bags.png"), "Two bags of £100 in gold", "June 1911 · Finsbury Savings Bank")
doc("c17_packet.png", "MATHER'S ARSENICAL FLYPAPERS", "PACKET WORDING, READ IN COURT · EXHIBIT 136",
    "To poison flys, wasps, ants, mosquitos, etc. Can only be sold by registered chemists. Poison.",
    "Wording as read into the record · our reconstruction, not the packet")
contested("c18_contested.png", "Who bought the flypapers?",
          [("CHEMIST", "identified Maggie Seddon, 15"), ("MAGGIE", "denied it"),
           ("DEFENCE", "nothing linked it to her parents")])
# timeline
img, d = canvas()
label(d, "SEPTEMBER 1911", 150, DIM)
pts = [("1", "falls ill"), ("2", "doctor called"), ("7–11", "improving"), ("13", "worse"), ("14", "dies, about 6 a.m.")]
x0, x1, y = 220, 1700, 560
d.line((x0, y, x1, y), fill=DIM, width=4)
for i, (day, what) in enumerate(pts):
    x = x0 + (x1 - x0) * i / (len(pts) - 1)
    col = ACCENT if i == len(pts) - 1 else CREAM
    d.ellipse((x - 16, y - 16, x + 16, y + 16), fill=col)
    w = d.textlength(day, font=font(SERIF_B, 70))
    d.text((x - w / 2, y - 130), day, font=font(SERIF_B, 70), fill=INK)
    for j, ln in enumerate(textwrap.wrap(what, 12)):
        w = d.textlength(ln, font=font(SERIF_I, 44))
        d.text((x - w / 2, y + 50 + j * 54), ln, font=font(SERIF_I, 44), fill=DIM)
save(img, "c20_timeline.png")
doc("c21_will.png", "LETTER OF F. H. SEDDON, 21 SEPTEMBER 1911", "TO THE RELATIVES OF THE LATE MISS ELIZA MARY BARROW",
    "She made a will on the 11th inst. leaving what she died possessed of to Hilda and Ernest Grant and appointed myself as sole executor under the will.",
    "Text as read in court · reconstruction, not the original letter")
doc("c23_certificate.png", "CERTIFICATE OF DEATH · DR H. G. SWORN", "ELIZA MARY BARROW · 14 SEPTEMBER 1911",
    "Cause of death epidemic diarrhoea and exhaustion. Duration of illness, ten days.",
    "Wording as given in evidence · reconstruction, not the certificate")
analysis("c24_analysis.png", "The doctor's certificate", "\"amply justified\" — the Crown's own analyst")
C.quote(P("c26_wages.png"), "Here, Smith, here's your wages.", "F. H. Seddon, evening of 14 September 1911")
contested("c27_gold.png", "How much gold was on the desk?",
          [("TAYLOR", "\"over £200\" (may be wrong)"), ("SMITH", "about £100 loose"),
           ("SEDDON", "\"the company's money and my own\"")])
C.text(P("c29_grave.png"), "Common grave No. 19,453", "Section Q · Islington Cemetery · 16 September 1911")
C.quote(P("c31_fullup.png"), "I thought it was full up.", "F. H. Seddon, on the family vault at Highgate")
lines_card("c34_spilsbury.png", "POST-MORTEM · 15 NOVEMBER 1911",
           ["Body \"very well preserved\" — \"very abnormal\"", "No disease to account for death",
            "Stomach and intestines reddened", "No signs of slow, chronic poisoning"],
           "B. H. Spilsbury, in evidence")

# Marsh test diagram
img, d = canvas()
label(d, "MARSH'S TEST FOR ARSENIC", 110, DIM)
d.rectangle((260, 420, 560, 780), outline=CREAM, width=5)                      # flask
d.rectangle((300, 600, 520, 775), fill=(70, 62, 50))
d.text((268, 800), "tissue dissolved,", font=font(SERIF_I, 38), fill=DIM)
d.text((268, 845), "zinc + acid → hydrogen", font=font(SERIF_I, 38), fill=DIM)
d.line((560, 470, 1540, 470), fill=CREAM, width=8)                              # tube
d.line((560, 500, 1540, 500), fill=CREAM, width=8)
for i in range(7):                                                              # flame
    x = 900 + i * 18
    d.polygon([(x, 640), (x + 9, 560), (x + 18, 640)], fill=(200, 120, 50))
d.text((840, 660), "heat", font=font(SERIF_I, 40), fill=DIM)
d.rectangle((1100, 474, 1260, 496), fill=(20, 20, 20))                          # mirror
d.rectangle((1100, 474, 1260, 496), outline=ACCENT, width=3)
d.text((1060, 300), "the \"mirror\"", font=font(SERIF_B, 56), fill=ACCENT)
d.line((1180, 370, 1180, 460), fill=ACCENT, width=3)
for x in range(640, 1050, 90):                                                  # gas arrows
    d.polygon([(x, 485), (x - 26, 476), (x - 26, 494)], fill=DIM)
d.text((1100, 560), "arsenic deposits as a black film", font=font(SERIF_I, 40), fill=INK)
d.text((1100, 610), "inside the heated tube", font=font(SERIF_I, 40), fill=INK)
centered(d, 960, "It shows that arsenic is there — not easily how much.", font(SERIF, 44), CREAM)
save(img, "d35_marsh.png")

# the arithmetic
img, d = canvas()
label(d, "WILLCOX'S ARITHMETIC", 90, DIM)
xs = [300, 520, 740]
for x, lab, shade in zip(xs, ["1/40 mg", "1/50 mg", "1/60 mg"], [40, 70, 100]):
    d.rectangle((x, 250, x + 160, 280), fill=(shade, shade - 6, shade - 14), outline=CREAM, width=2)
    d.text((x + 20, 300), lab, font=font(MONO_B, 34), fill=INK)
d.text((300, 380), "standard mirrors, made for the case", font=font(SERIF_I, 38), fill=DIM)
d.rectangle((1180, 250, 1340, 280), fill=(70, 64, 56), outline=ACCENT, width=3)
d.text((1100, 300), "sample, matched by eye", font=font(SERIF_I, 38), fill=ACCENT)
rows = [("Stomach", "× 200"), ("Kidneys", "× 60"), ("Lungs", "× 50"), ("Heart", "× 50"), ("Spleen", "× 13"),
        ("Muscle (6 g sample)", "× about 1,940")]
y = 480
d.text((300, y), "MULTIPLYING FACTORS", font=font(MONO_B, 36), fill=ACCENT); y += 70
for a, b in rows:
    col = ACCENT if a.startswith("Muscle") else INK
    d.text((300, y), a, font=font(SERIF, 50), fill=col)
    d.text((1000, y), b, font=font(SERIF_B, 50), fill=col); y += 68
centered(d, 990, "Source: W. H. Willcox, in evidence, March 1912", font(SERIF_I, 32), DIM)
save(img, "d37_arithmetic.png")
C.quote(P("c38_assumption.png"), "I take the assumption that the weight of the muscle is 2-5th of the weight of the body.",
        "W. H. Willcox, in evidence")
# two columns: defence vs crown
img, d = canvas()
for x, head, body, col in [(160, "DEFENCE", "\"The Marsh test was a qualitative, not a quantitative, test.\"", INK),
                           (1010, "CROWN", "About three-quarters of a grain in the stomach and intestines alone, not touched by the muscle assumption.", INK)]:
    d.text((x, 260), head, font=font(MONO_B, 48), fill=ACCENT)
    para(d, x, 360, body, font(SERIF_I, 54), col, 26, 74)
d.line((W / 2, 260, W / 2, 860), fill=DIM, width=2)
save(img, "c39_columns.png")
C.quote(P("c40_chief.png"), "The chief reason for my opinion as to the cause of death is the amount found in the stomach and intestines.",
        "W. H. Willcox")
C.quote(P("c41_bismuth.png"), "It would take at least 2 cwt. to produce two grains of arsenic.",
        "W. H. Willcox, on the doctor's bismuth")
# hair diagram
img, d = canvas()
label(d, "ARSENIC IN THE HAIR", 110, DIM)
d.line((260, 520, 1660, 520), fill=CREAM, width=10)
d.ellipse((230, 495, 290, 545), fill=CREAM)
d.text((200, 580), "ROOT", font=font(MONO_B, 40), fill=INK)
d.text((200, 640), "1/80 mg", font=font(SERIF_B, 56), fill=ACCENT)
d.text((1500, 580), "TIP", font=font(MONO_B, 40), fill=INK)
d.text((1460, 640), "1/300 mg", font=font(SERIF_B, 56), fill=ACCENT)
d.line((420, 400, 1500, 400), fill=DIM, width=3)
d.polygon([(420, 400), (450, 388), (450, 412)], fill=DIM)
centered(d, 330, "older growth is further from the root  →  arsenic at the tip suggests months or more",
         font(SERIF_I, 38), DIM)
centered(d, 820, "But the hair had lain in the coffin, \"more or less soaked\".", font(SERIF_I, 52), CREAM)
centered(d, 900, "Willcox: the results \"may be a little higher\".", font(SERIF_I, 46), DIM)
save(img, "d42_hair.png")
C.text(P("c43_arrest.png"), "4 December 1911 · 7 p.m.", "Arrested in the street, Tollington Park")
# two glasses (our illustration)
img, d = canvas()
for x, lab, sub in [(560, "EXHIBIT 140", "water from boiled flypapers"), (1160, "EXHIBIT 142", "meat juice + flypaper water")]:
    d.polygon([(x, 360), (x + 200, 360), (x + 180, 760), (x + 20, 760)], outline=CREAM, width=5)
    d.polygon([(x + 12, 470), (x + 188, 470), (x + 180, 755), (x + 20, 755)], fill=(118, 84, 48))
    w = d.textlength(lab, font=font(MONO_B, 40)); d.text((x + 100 - w / 2, 800), lab, font=font(MONO_B, 40), fill=ACCENT)
    w = d.textlength(sub, font=font(SERIF_I, 38)); d.text((x + 100 - w / 2, 860), sub, font=font(SERIF_I, 38), fill=DIM)
centered(d, 170, "\"exactly similar in colour\"", font(SERIF_I, 78), INK)
centered(d, 980, "Our illustration of the court exhibits", font(SERIF_I, 30), DIM)
save(img, "c46_glasses.png")
C.quote(P("c47_tittle.png"), "The minutest fraction of margin of error would altogether vitiate the calculation.",
        "Marshall Hall's submission, as recorded")
C.quote(P("c48_proceed.png"), "The case must proceed.", "Mr Justice Bucknill")
C.quote(P("c50_degenerate.png"), "I am not a degenerate. That would make it out that I was a greedy, inhuman monster.",
        "F. H. Seddon, in evidence")
analysis("c51_analysis.png", "Did his own evidence hang him?")
# verdict
img, d = canvas()
label(d, "14 MARCH 1912 · VERDICTS", 250, DIM)
centered(d, 420, "Frederick Henry Seddon — GUILTY", font(SERIF_B, 80), INK)
centered(d, 560, "Margaret Ann Seddon — NOT GUILTY", font(SERIF_B, 80), CREAM)
save(img, "c52_verdict.png")
C.quote(P("c53_architect.png"), "I declare, before the Great Architect of the Universe, I am not guilty.", "F. H. Seddon, before sentence")
analysis("c57_analysis.png", "What the case proved — and what it did not")
C.text(P("c58_barrow.png"), "Eliza Mary Barrow", "died 14 September 1911, Tollington Park")
C.title(P("c59_end.png"), "PRECINCT ARCHIVE", "Case file closed")

# schematic map of north London (positions approximate)
img, d = canvas()
label(d, "NORTH LONDON, 1911 · positions approximate", 70, DIM)
places = {"Finsbury Park": (1080, 300), "Tollington Park": (980, 430), "Crouch Hill": (700, 240),
          "Hornsey Road": (1110, 520), "Holloway": (880, 600), "Highgate Cemetery": (380, 380),
          "Islington": (1060, 820), "Pentonville": (960, 920), "The City · Old Bailey": (1300, 960)}
d.line((980, 430, 700, 240), fill=DIM, width=2)
for n, (x, y) in places.items():
    col = ACCENT if n == "Tollington Park" else CREAM
    r = 16 if n == "Tollington Park" else 10
    d.ellipse((x - r, y - r, x + r, y + r), fill=col)
    d.text((x + 26, y - 26), n, font=font(SERIF_B if col == ACCENT else SERIF, 44), fill=col)
d.text((1040, 465), "No. 63 — the Seddons' house", font=font(SERIF_I, 36), fill=ACCENT)
d.text((140, 1000), "Schematic, not to scale", font=font(SERIF_I, 28), fill=DIM)
save(img, "m06_london.png")
print("cards:", len(os.listdir(OUT)))
