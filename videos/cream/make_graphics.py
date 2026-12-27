"""Cards, diagrams and the orientation maps for the Cream video (our own graphics).

    python3 videos/cream/make_graphics.py

Writes videos/pearcey/assets/cards/*.png (1920x1080). Words and figures are from the Old Bailey
record (t18921017-962); maps and plans are schematic, positions approximate.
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
SRC = "Source: Old Bailey Proceedings, t18921017-962"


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



# ---------- Cream video cards ----------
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


img, d = canvas()
label(d, "LONDON · LAST WEEK OF NOVEMBER 1891", 150, DIM)
centered(d, 330, "ONLY ONE PERSON KNEW", font(SERIF_B, 110), INK)
centered(d, 500, "that Matilda Clover, 27, of 27 Lambeth Road,", font(SERIF_I, 56), CREAM)
centered(d, 580, "had been poisoned", font(SERIF_I, 56), CREAM)
d.line((660, 700, 1260, 700), fill=ACCENT, width=4)
centered(d, 760, "her death certificate said otherwise", font(SERIF_I, 44), DIM)
save(img, "c01_onlyone.png")

img, d = canvas()
label(d, "CERTIFIED CAUSE OF DEATH · MATILDA CLOVER · 21 OCTOBER 1891", 150, DIM)
centered(d, 360, "\"primarily, delirium tremens,", font(SERIF_B, 84), INK)
centered(d, 480, "secondly, syncope\"", font(SERIF_B, 84), INK)
centered(d, 640, "syncope: the heart's action failing", font(SERIF_I, 46), DIM)
centered(d, 960, "Dr Robert Graham, certificate as read at the trial · " + SRC, font(SERIF_I, 30), DIM)
save(img, "c02_certificate.png")

BROAD = ("London, November 26th, 1891. Dr. W. H. Broadbent. Sir, Miss Clover, who until a short time ago lived at "
         "27, Lambeth Road, S.E., died at the above address on the 20th October (last month) through being poisoned "
         "by strychnine. ... This evidence is in the hands of one of our detectives, who will give the evidence either "
         "to you or to the police authorities for the sum of £2,500 ...")
letter("c04_letter.png", "TO DR W. H. BROADBENT · 26 NOVEMBER 1891",
       BROAD, "Excerpt, as read at the trial · our transcription · " + SRC, hi=("strychnine", "Clover"))
letter("c23_letterfull.png", "THE BROADBENT LETTER (EXCERPT)",
       "Miss Clover ... died at the above address on the 20th October (last month) through being poisoned by "
       "strychnine. After her death a search of her effects was made, and evidence was found which showed that you "
       "not only gave her the medicine which caused her death, but that you had been hired for the purpose of "
       "poisoning her.", "As read at the trial · our transcription · " + SRC, hi=("strychnine", "20th October"))

timeline("c05_gap.png", "NOVEMBER 1891 – JUNE 1892",
         [("30 Nov", "letter handed to police"), ("Jan–Mar", "he is in Canada"), ("11 Apr", "two more deaths"),
          ("28 Apr", "inspector first hears Clover's name"), ("June", "arrest")], hi=0)
C.title(P("c06_title.png"), "PRECINCT ARCHIVE", "Case file: Dr Thomas Neill Cream · Lambeth, 1892")
lines_card("c11_illinois.png", "ILLINOIS · 1881", [
    "Convicted of the murder of Daniel Stott, by strychnine",
    "Sentenced to life, Joliet penitentiary",
    "Sentence commuted by the governor; released July 1891",
    "Earlier deaths in Canada and Chicago: suspicion only, never tried"], "Background: Wikipedia, 'Thomas Neill Cream'; McLaren (1995)")
img, d = canvas()
label(d, "HOLD ON TO THAT", 260)
centered(d, 420, "A death put down to natural causes.", font(SERIF_B, 76), INK)
centered(d, 540, "Then a letter from Cream himself.", font(SERIF_B, 76), ACCENT)
centered(d, 720, "Illinois, 1881", font(SERIF_I, 46), DIM)
save(img, "c12_hold.png")

# ---------- schematic map of Lambeth ----------
PL = {"103 Lambeth Palace Road": (51.4975, -0.1180), "27 Lambeth Road": (51.4952, -0.1105),
      "8 Duke Street": (51.4998, -0.1085), "118 Stamford Street": (51.5062, -0.1098),
      "St Thomas's Hospital": (51.4995, -0.1188)}
RIVER = [(51.4920, -0.1240), (51.4965, -0.1228), (51.5008, -0.1225), (51.5060, -0.1210),
         (51.5085, -0.1170), (51.5092, -0.1110), (51.5098, -0.1040)]


def xy(lat, lon):
    return 260 + (lon + 0.1300) / 0.0300 * 1400, 980 - (lat - 51.4910) / 0.0200 * 860


def base(head):
    img, d = canvas()
    label(d, head, 50, DIM)
    pts = [xy(*p) for p in RIVER]
    d.line(pts, fill=(40, 56, 70), width=70, joint="curve")
    d.text((xy(51.5040, -0.1290)[0], xy(51.5040, -0.1290)[1]), "THAMES", font=font(MONO_B, 36), fill=(90, 110, 125))
    d.text(xy(51.5020, -0.1285), "Westminster", font=font(SERIF_I, 34), fill=DIM)
    d.text((140, 1010), "Schematic, positions approximate · not to scale", font=font(SERIF_I, 28), fill=DIM)
    return img, d


def dot(d, n, col=CREAM, r=12, dx=24, dy=-24):
    x, y = xy(*PL[n]); d.ellipse((x - r, y - r, x + r, y + r), fill=col)
    d.text((x + dx, y + dy), n, font=font(SERIF_B, 38), fill=col)
    return x, y


img, d = base("LAMBETH, 1891–92")
dot(d, "St Thomas's Hospital", DIM, 10, -420, -10); dot(d, "103 Lambeth Palace Road", ACCENT, 16, 24, 10)
dot(d, "27 Lambeth Road", CREAM, 12, 24, -10); dot(d, "8 Duke Street", CREAM, 12, 24, -30)
dot(d, "118 Stamford Street", CREAM, 12, 24, -30)
save(img, "m14_lambeth.png")
img, d = base("THE LODGER'S ROOM AND MATILDA CLOVER'S HOUSE")
a = dot(d, "103 Lambeth Palace Road", ACCENT, 16, 24, 10); b = dot(d, "27 Lambeth Road", CREAM, 14, 24, -10)
d.line((a, b), fill=ACCENT, width=5)
save(img, "m26_walk.png")
img, d = base("118 STAMFORD STREET · 1.45 A.M., 12 APRIL 1892")
dot(d, "103 Lambeth Palace Road", DIM, 10, 24, 10); dot(d, "118 Stamford Street", ACCENT, 16, 24, -30)
x, y = xy(*PL["118 Stamford Street"]); d.text((x + 24, y + 30), "PC Cumley's beat", font=font(SERIF_I, 34), fill=INK)
save(img, "m33_stamford.png")

lines_card("c15_letters1.png", "THE LETTERS, I", [
    "19 Oct 1891 · to the Donworth coroner, signed \"A. O'Brien, Detective\": £300,000 \"for my services\"",
    "5 Nov 1891 · to Frederick Smith, W. H. Smith & Son, 186 Strand: \"poisoned with strychnine\"",
    "26 Nov 1891 · to Dr W. H. Broadbent: Matilda Clover \"poisoned by strychnine\""], SRC)
analysis("c16_analysis.png", "Every letter names the poison", "an inference, not a fact from the file")
quote("c18_rose.png", "tall and broad … a heavy moustache … a high silk hat", "Lucy Rose · Old Bailey record")
quote("c20_baby.png", "I think I am going to die, and I should like to see my baby.", "Matilda Clover, 21 October 1891, as told by Lucy Rose")
quote("c21_graham.png", "I only saw her when she was dead.", "Dr Robert Graham, who signed the certificate · Old Bailey, 1892")
analysis("c22_analysis.png", "Nobody had put strychnine in his mind", "interpretation")
img, d = canvas()
label(d, "TWO DATES", 150, DIM)
d.text((330, 360), "THE LETTER", font=font(MONO_B, 44), fill=DIM); d.text((330, 440), "\"the 20th October\"", font=font(SERIF_B, 84), fill=ACCENT)
d.text((1050, 360), "THE RECORD", font=font(MONO_B, 44), fill=DIM); d.text((1050, 440), "21 October,", font=font(SERIF_B, 84), fill=INK)
d.text((1050, 550), "8.45 a.m.", font=font(SERIF_B, 84), fill=INK)
centered(d, 800, "an inference, not a fact from the file", font(SERIF_I, 44), DIM)
save(img, "c24_dates.png")
quote("c27_russell.png", "he said he knew who poisoned the young lady … it was Lord Russell",
      "Emily Sleaper, his landlady's daughter")
quote("c29_harvey.png", "I pretended to take them … I threw the pills away behind me",
      "Louisa Harris (\"Loo Harvey\") · Old Bailey record")
quote("c32_mcculloch.png", "That is poison.", "John McCulloch, Quebec, 1892 · Old Bailey record")
quote("c34_cumley.png", "he had glasses; he had a moustache, no whiskers",
      "PC George Cumley · Old Bailey record")
lines_card("c36_letters2.png", "THE LETTERS, II", [
    "25 Apr 1892 · to Dr Joseph Harper, Barnstaple: his son Walter accused, cuttings enclosed",
    "2 May 1892 · \"Wm. H. Murray\" to the coroner's jury: \"positive proof that Walter Harper\" is \"responsible\""], SRC)
quote("c37_harper.png", "I had never spoken to the prisoner — I knew him by sight.", "Walter Harper, medical student")
analysis("c39_analysis.png", "\"It was not forwarded to me\"", "Inspector George Harvey · half a year in the file")
img, d = canvas()
label(d, "EXHUMATION · TOOTING · 5 MAY 1892", 150, DIM)
d.rounded_rectangle((610, 360, 1310, 560), 12, outline=CREAM, width=5, fill=(40, 34, 28))
centered(d, 410, "M. CLOVER,", font(SERIF_B, 72), CREAM); centered(d, 480, "27 YEARS", font(SERIF_B, 60), CREAM)
centered(d, 680, "coffin plate, as noted by Dr Thomas Stevenson", font(SERIF_I, 44), DIM)
centered(d, 960, SRC, font(SERIF_I, 30), DIM)
save(img, "c40_exhume.png")
img, d = canvas()
label(d, "THE LAST TEST WAS A LIVING ONE", 150, DIM)
for i, (k, v) in enumerate([("1", "organs: stomach, liver, brain, chest fluid"), ("2", "alkaloid extracted by chemistry"),
                            ("3", "injected beneath the skin of a frog's back"), ("4", "\"tetanic convulsions … forelegs clasped across the chest\"")]):
    y = 300 + i * 150
    d.ellipse((330, y, 410, y + 80), outline=ACCENT, width=5); d.text((356, y + 6), k, font=font(SERIF_B, 56), fill=ACCENT)
    d.text((450, y + 8), v, font=font(SERIF, 54), fill=INK)
centered(d, 960, "Our diagram from Dr Stevenson's evidence · " + SRC, font(SERIF_I, 30), DIM)
save(img, "c42_frog.png")
img, d = canvas()
label(d, "DR STEVENSON'S WEIGHING", 150, DIM)
for i, (a_, b_, col) in enumerate([("1/16 grain", "found, from about two pounds of material", ACCENT),
                                   ("1/12 grain", "maximum medicinal dose", INK), ("about 1 grain", "usually a fatal dose", INK)]):
    y = 320 + i * 170
    d.text((300, y), a_, font=font(SERIF_B, 96), fill=col); d.text((960, y + 30), b_, font=font(SERIF_I, 50), fill=DIM)
centered(d, 960, "She had vomited repeatedly; her stomach was empty · " + SRC, font(SERIF_I, 30), DIM)
save(img, "c43_dose.png")
img, d = canvas()
label(d, "ANALYSIS · WHAT THE SYMPTOMS SAY", 150, DIM)
d.text((260, 330), "DELIRIUM TREMENS", font=font(MONO_B, 50), fill=INK)
para(d, 260, 420, "\"there is no real intermission\" — flurried, excited, tremulous throughout", font(SERIF_I, 50), DIM, 26, 64)
d.text((1020, 330), "STRYCHNINE", font=font(MONO_B, 50), fill=ACCENT)
para(d, 1020, 420, "spasms pass; between them the patient is \"perfectly sensible\"", font(SERIF_I, 50), CREAM, 26, 64)
d.line((960, 320, 960, 820), fill=DIM, width=2)
centered(d, 960, "Dr Thomas Stevenson · " + SRC, font(SERIF_I, 30), DIM)
save(img, "c44_dt.png")
letter("c46_haynes.png", "JOHN HAYNES'S NOTES · MAY 1892",
       "Walter J. Harper, M.R.C.S., L.R.C.R., student at St. Thomas's ... lived at time of murder at 103, Lambeth "
       "Palace Road ... Stamford Street girls aware of this ... W.J.H. weeks before tried to purchase strychnine ...",
       "Notes taken down from the prisoner's account, May 1892 · as read at the trial · " + SRC, hi=("strychnine", "103, Lambeth"))
quote("c47_mcintyre.png", "as he would serve them as he had done the girls Clover and Harvey",
      "as Cream told Sgt McIntyre, 24 May 1892")
img, d = canvas()
label(d, "THE NAMES HE GAVE", 150, DIM)
d.text((360, 340), "CLOVER", font=font(SERIF_B, 120), fill=INK); d.text((1000, 370), "certified as drink", font=font(SERIF_I, 56), fill=DIM)
d.text((360, 560), "HARVEY", font=font(SERIF_B, 120), fill=ACCENT); d.text((1000, 590), "alive", font=font(SERIF_I, 72), fill=ACCENT)
save(img, "c48_names.png")
quote("c49_hand.png", "in the handwriting of the same person",
      "W. de Grey Birch, British Museum · Old Bailey record")
lines_card("c51_kept.png", "WHAT THE JURY DID NOT HEAR", [
    "The letter Lucy Rose read on Matilda's table, which then vanished: nothing tied it to the prisoner",
    "Matilda's words that she had been poisoned by pills: not admitted as a dying declaration",
    "Admitted instead: the other deaths and the attempt on Loo Harvey"], "Rulings of Mr Justice Hawkins · " + SRC, tag="ANALYSIS")
quote("c52_witness.png", "I said, \"Loo Harvey\"; and upon that, he did not speak again, but walked sharp away",
      "Louisa Harris, Old Bailey, October 1892")
img, d = canvas()
label(d, "OLD BAILEY · 21 OCTOBER 1892", 150, DIM)
centered(d, 300, "GUILTY — DEATH", font(SERIF_B, 120), ACCENT)
centered(d, 500, "commended by the court and the grand jury:", font(SERIF_I, 46), DIM)
centered(d, 580, "Inspectors Tunbridge, Harvey, McIntyre", font(SERIF_B, 58), INK)
centered(d, 660, "Sergeant Ward · Constables Cumley and Eversfield", font(SERIF_B, 58), INK)
centered(d, 960, SRC, font(SERIF_I, 30), DIM)
save(img, "c53_verdict.png")
contested("c55_legend.png", "\"I am Jack the…\"", "one source: the hangman · Cream was in prison in Illinois in 1888",
          "Wikipedia; J. Bloomfield, 'Gallows Humor', Ripper Notes 23 (2005)")
lines_card("c56_caught.png", "WHAT CAUGHT HIM", [
    "His own letters and talk about deaths only the killer knew were murders",
    "An inspector's door-to-door inquiries; a constable's memory of a silk hat",
    "Old methods, used well: a frog, a balance, a handwriting expert"], "interpretation", tag="ANALYSIS")
img, d = canvas()
for i, (n, a_) in enumerate([("Ellen Donworth", "19"), ("Matilda Clover", "27"), ("Alice Marsh", "21"), ("Emma Shrivell", "18")]):
    centered(d, 200 + i * 130, f"{n}, {a_}", font(SERIF_B, 84), CREAM)
centered(d, 760, "and Louisa Harris, who lived to testify", font(SERIF_I, 50), DIM)
centered(d, 880, "remembered with respect", font(SERIF_I, 44), DIM)
save(img, "c57_names.png")
C.title(P("c58_end.png"), "PRECINCT ARCHIVE", "Case file closed")
print("cards:", len(os.listdir(OUT)))
