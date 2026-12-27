"""Cards, timelines and schematic maps for the Alfred Rouse video (our own graphics).

    python3 videos/chapman/make_graphics.py

Writes videos/chapman/assets/cards/*.png (1920x1080). Words and figures are from the Old Bailey
record (t18641024-920); maps and plans are schematic, positions approximate.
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
SRC = "Sources: Trial of Alfred Arthur Rouse (Notable British Trials, 1931); Wikipedia; University of Leicester 2014"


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



# ---------- Alfred Rouse video cards ----------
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


SRCW = "Old Bailey Proceedings t18790630-653 · Trial of Kate Webster (1925)"
REC = "RECONSTRUCTION from the record · not a facsimile"
import math
REC = "RECONSTRUCTION · not a facsimile"
AS = "as reported · wording varies between accounts"
HEADL = "reconstruction of headline wording"


def nut(name, turn=True, gap=False, sub="one full turn", fade=None):
    """Our diagram: a hex union nut on a petrol pipe, seen side-on, with a turn arrow."""
    img, d = canvas()
    cy = 520
    d.rectangle((160, cy - 34, 1760, cy + 34), fill=(150, 98, 60))          # copper pipe
    d.rectangle((160, cy - 34, 1760, cy - 20), fill=(190, 130, 85))
    x0 = 800 if not gap else 860
    d.rectangle((700, cy - 70, 1000, cy + 70), fill=(120, 110, 80))         # threaded body
    for x in range(705, 1000, 22):
        d.line((x, cy - 70, x + 12, cy + 70), fill=(90, 80, 60), width=3)
    hx = 1210 if gap else x0 + 100
    d.polygon([(hx - 120, cy - 150), (hx + 120, cy - 150), (hx + 160, cy), (hx + 120, cy + 150), (hx - 120, cy + 150), (hx - 160, cy)], fill=(196, 160, 70), outline=(240, 210, 120))
    d.line((hx - 120, cy - 150, hx - 120, cy + 150), fill=(150, 120, 50), width=4)
    d.line((hx + 120, cy - 150, hx + 120, cy + 150), fill=(150, 120, 50), width=4)
    if gap:
        d.rectangle((1000, cy - 60, hx - 160, cy + 60), outline=ACCENT, width=5)
        centered(d, cy + 200, "about one full turn loose", font(SERIF_B, 56), ACCENT)
    if turn:
        d.arc((hx - 260, cy - 260, hx + 260, cy + 260), 200, 160 + 360 - 10, fill=ACCENT if fade is None else fade, width=10)
        a = math.radians(150)
        ex, ey = hx + 260 * math.cos(a), cy + 260 * math.sin(a)
        d.polygon([(ex - 30, ey - 10), (ex + 26, ey - 26), (ex + 6, ey + 30)], fill=ACCENT if fade is None else fade)
    label(d, "THE PETROL UNION · OUR DIAGRAM", 110, DIM)
    if sub:
        centered(d, 900, sub, font(SERIF_I, 52), INK)
    save(img, name)


def feed(name, crown=False, top_missing=False):
    img, d = canvas()
    label(d, "PETROL FEED · SIMPLIFIED, OUR DIAGRAM", 110, DIM)
    d.rounded_rectangle((180, 260, 560, 480), 20, outline=CREAM, width=5); centered_x = lambda x, y, t: d.text((x, y), t, font=font(MONO_B, 44), fill=INK)
    centered_x(270, 345, "TANK")
    d.line((560, 420, 1000, 420, 1000, 640, 1240, 640), fill=(170, 110, 70), width=14, joint="curve")
    d.ellipse((900, 340, 1080, 500), outline=ACCENT, width=7)
    d.text((820, 250), "union nut", font=font(SERIF_I, 46), fill=ACCENT)
    d.text((600, 340), "feed pipe", font=font(SERIF_I, 40), fill=DIM)
    d.rectangle((1240, 540, 1560, 760), outline=CREAM, width=5)
    if top_missing:
        d.rectangle((1270, 470, 1530, 540), outline=DIM, width=3)
        for x in range(1270, 1530, 26): d.line((x, 505, x + 12, 505), fill=CREAM, width=3)
        d.text((1250, 400), "top missing", font=font(SERIF_I, 42), fill=ACCENT)
    else:
        d.rectangle((1270, 470, 1530, 540), fill=(90, 84, 70))
    d.text((1260, 780), "carburettor", font=font(SERIF_I, 44), fill=INK)
    if crown:
        for i in range(5):
            y = 520 + i * 70
            d.ellipse((975, y, 1001, y + 38), fill=(200, 170, 90))
        d.line((180, 900, 1740, 900), fill=DIM, width=3)
        d.text((870, 920), "car floor", font=font(SERIF_I, 36), fill=DIM)
        centered(d, 990, "THE CROWN'S CASE: petrol released at the joint · a match", font(SERIF_I, 40), ACCENT)
    save(img, name)


def headline(name, big_, small, foot):
    img, d = canvas()
    d.rectangle((200, 150, 1720, 930), fill=(214, 204, 180))
    d.line((240, 250, 1680, 250), fill=(40, 30, 24), width=4)
    d.text((240, 180), "THE DAILY PAPERS · 1930–31", font=font(SERIF_I, 40), fill=(80, 60, 50))
    y = 320
    for ln in textwrap.wrap(big_, 18):
        w = d.textlength(ln, font=font(SERIF_B, 110)); d.text((W / 2 - w / 2, y), ln, font=font(SERIF_B, 110), fill=(20, 16, 12)); y += 130
    for ln in textwrap.wrap(small, 34):
        w = d.textlength(ln, font=font(SERIF_B, 56)); d.text((W / 2 - w / 2, y + 20), ln, font=font(SERIF_B, 56), fill=(60, 40, 30)); y += 70
    for k in range(4):
        d.line((260, 780 + k * 34, 1660, 780 + k * 34), fill=(150, 135, 115), width=10)
    centered(d, 980, foot, font(SERIF_I, 30), DIM)
    save(img, name, 0.35)


def scheme(name, title, kind):
    """Schematic map, not to scale."""
    img, d = canvas()
    label(d, title, 90, DIM)
    if kind == "england":
        d.line((960, 900, 900, 260), fill=ACCENT, width=6)
        for (x, y, t) in [(960, 900, "London · Friern Barnet"), (900, 260, "Northampton")]:
            d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=CREAM); d.text((x + 34, y - 30), t, font=font(SERIF_B, 52), fill=INK)
        d.text((560, 560), "about 65 miles north", font=font(SERIF_I, 44), fill=DIM)
        centered(d, 1000, "5 November 1930 · evening · schematic, not to scale", font(SERIF_I, 32), DIM)
    elif kind == "lane":
        d.line((960, 200, 960, 980), fill=(110, 104, 92), width=26)        # London road
        d.text((990, 210), "to Northampton", font=font(SERIF_I, 40), fill=DIM)
        d.text((990, 930), "London road", font=font(SERIF_I, 40), fill=DIM)
        d.line((960, 560, 400, 640), fill=(110, 104, 92), width=16)        # lane
        d.text((420, 690), "Hardingstone Lane", font=font(SERIF_B, 48), fill=INK)
        d.ellipse((560, 560, 620, 620), fill=ACCENT); d.text((480, 500), "the car", font=font(SERIF_I, 40), fill=ACCENT)
        d.text((1100, 520), "Hardingstone village →", font=font(SERIF_I, 40), fill=DIM)
        centered(d, 1010, "schematic, not to scale · positions approximate", font(SERIF_I, 30), DIM)
    elif kind == "walk":
        d.line((960, 200, 960, 980), fill=(110, 104, 92), width=26)
        d.line((960, 560, 400, 640), fill=(110, 104, 92), width=16)
        d.ellipse((560, 560, 620, 620), fill=ACCENT)
        for i in range(8):
            d.ellipse((640 + i * 36, 586 - i * 5, 656 + i * 36, 602 - i * 5), fill=CREAM)
        d.text((820, 480), "the man: towards the main road", font=font(SERIF_I, 40), fill=CREAM)
        for i in range(8):
            d.ellipse((330 + i * 28, 700 - i * 10, 346 + i * 28, 716 - i * 10), fill=(140, 170, 190))
        d.text((200, 760), "the cousins: towards the glow", font=font(SERIF_I, 40), fill=(140, 170, 190))
        centered(d, 1010, "schematic, not to scale · from the cousins' evidence, as reported", font(SERIF_I, 30), DIM)
    elif kind == "wales":
        pts = [(420, 640, "Gellygaer · Glamorgan"), (1500, 560, "Hammersmith")]
        d.line((420, 640, 1500, 560), fill=ACCENT, width=6)
        for x, y, t in pts:
            d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=CREAM); d.text((x - 80, y + 30), t, font=font(SERIF_B, 50), fill=INK)
        centered(d, 1000, "7 November 1930 · by coach to London · schematic", font(SERIF_I, 32), DIM)
    save(img, name)


def silhouette(name):
    img, d = canvas()
    d.rectangle((0, 700, W, H), fill=(26, 24, 20))
    d.polygon([(0, 700), (W, 700), (W, 760), (0, 780)], fill=(40, 37, 32))
    x, y = 900, 470
    d.ellipse((x - 40, y - 140, x + 40, y - 60), fill=(4, 4, 4))
    d.polygon([(x - 70, y - 60), (x + 70, y - 60), (x + 60, y + 180), (x - 60, y + 180)], fill=(4, 4, 4))
    d.rectangle((x + 70, y + 60, x + 190, y + 150), fill=(4, 4, 4))
    d.line((x + 60, y - 40, x + 120, y + 60), fill=(4, 4, 4), width=22)
    d.ellipse((1500, 380, 1900, 780), fill=(70, 40, 18))
    d.ellipse((1600, 480, 1800, 680), fill=(140, 80, 30))
    centered(d, 120, "RECONSTRUCTION · SILHOUETTE", font(MONO_B, 36), DIM)
    centered(d, 920, "'a neatly dressed man' with an attaché case", font(SERIF_I, 50), INK)
    save(img, name)


S1 = "Trial of Alfred Arthur Rouse (1931) · as reported"
nut("d01_nut.png")
feed("d02_feed.png")
scheme("m03_lane.png", "HARDINGSTONE LANE · SOUTH OF NORTHAMPTON", "lane")
big("c03_date.png", "6 NOVEMBER 1930", [("about 2 a.m.", INK), ("Bonfire Night just ended", ACCENT)])
lines_card("c05_three.png", "THIS FILE", ["the nut", "his own words", "the man with no name"])
C.title(P("c05_title.png"), "PRECINCT ARCHIVE", "The Blazing Car Murder · Hardingstone, 1930")
big("c07_home.png", "BUXTED ROAD · FRIERN BARNET", [("wife: Lily May", INK), ("commercial traveller", ACCENT)], "about four pounds a week, plus commission (as accounts put it)")
timeline("c08_war.png", "ALFRED ROUSE · THE WAR", [("Aug 1914", "enlisted"), ("May 1915", "wounded"), ("Feb 1916", "discharged")], hi=1)
doc("c09_medical.png", "MEDICAL FILE · AS REPORTED", [("1916", "'memory defective'"), ("1920", "head wound 'completely healed'")], "extracts as reported in later accounts · " + REC, hi=("1916", "1920"))
lines_card("c11_women.png", "POSING AS A SINGLE MAN", ["Nellie Tucker · Hendon", "Ivy Jenkins · Glamorgan", "and others"], AS)
big("c12_money.png", "BY 1930", [("maintenance orders", INK), ("debts", ACCENT)], "the figures vary between accounts")
headline("c13_paper.png", "EPSOM LANE MYSTERY", "June 1930", HEADL)
quote("c15_nobody.png", "He was the sort of man nobody would miss.", "Alfred Rouse, Daily Sketch, March 1931")
scheme("m16_north.png", "5 NOVEMBER 1930 · NORTH OUT OF LONDON", "england")
big("c17_source.png", "WHAT HAPPENED IN THE CAR", [("One source:", INK), ("Rouse's own accounts", ACCENT)], "and they changed")
scheme("m18_lane.png", "NORTHAMPTON · HARDINGSTONE", "lane")
silhouette("c20_man.png")
scheme("m21_walk.png", "ON THE LANE · ABOUT 2 A.M.", "walk")
big("c22_copping.png", "HARDINGSTONE", [("PC Harry Bertie Copping", INK)], "the village constable")
headline("c24_paper.png", "BLAZING CAR MYSTERY", "Police seek man seen on lane", HEADL)
lines_card("c25_lily.png", "LILY MAY ROUSE", ["not allowed to see the body", "shown scraps of clothing", "could not be sure"], AS)
timeline("c26_flight.png", "6 NOVEMBER 1930", [("early", "a lift to London"), ("6.20 a.m.", "home"), ("within the hour", "gone"), ("later", "train to Wales")], hi=3)
quote("c27_stolen.png", "Stolen in Northamptonshire.", "Rouse, to the Jenkins household, as reported")
scheme("m28_coach.png", "WALES TO LONDON", "wales")
quote("c29_glad.png", "I am glad it's all over. I was going to Scotland Yard about it. I was responsible.", "Rouse at Hammersmith, 7 November 1930, as reported")
lines_card("c30_story.png", "HIS FIRST STORY", ["a hitch-hiker on the Great North Road", "he stopped to relieve himself", "asked the man to fill the tank", "looked back: the car ablaze"], AS)
lines_card("c31_why.png", "THREE QUESTIONS", ["why walk away?", "why take the case?", "why say nothing to the two men?"], "interpretation, not a fact from the file", tag="ANALYSIS")
quote("c32_game.png", "I am very friendly with several women, but it is an expensive game.", "statement to Northamptonshire police, as reported")
big("c33_pm.png", "POST-MORTEM FINDINGS · AS REPORTED", [("alive but unconscious", INK), ("when the fire began", ACCENT)], "a scrap of trouser cloth soaked in petrol")
nut("d34_loose.png", turn=False, gap=True, sub="")
feed("d34_carb.png", top_missing=True)
timeline("c35_dates.png", "TO TRIAL", [("27 Nov 1930", "charged"), ("26 Jan 1931", "Northampton Winter Assizes"), ("31 Jan 1931", "verdict")], hi=1)
big("c38_buckle.png", "FOR THE CROWN", [("Colonel Cuthbert Buckle", INK), ("'human agency'", ACCENT)], "fire and insurance assessor")
feed("d39_crown.png", crown=True, top_missing=True)
big("c40_isaacs.png", "FOR THE DEFENCE", [("Arthur Isaacs", INK), ("'practical engineer'", ACCENT)], "a volunteer, after reading the newspapers")
quote("c41_brass.png", "What is the coefficient of the expansion of brass?", "Norman Birkett, cross-examining · as reported, wording varies")
tags("c42_weigh.png", [("CROWN", "Buckle; a garage mechanic; the carburettor top"), ("DEFENCE", "heat loosens such joints; raised again at appeal")], "ANALYSIS · WEIGHING THE NUT")
lines_card("c43_proves.png", "WHAT THE NUT PROVES", ["the joint was loose: yes", "a hand loosened it: open", "with the carburettor top off: it points that way"], "our reading, not a verdict", tag="ANALYSIS")
contested("c44_mallet.png", "The mallet", "the Crown's theory · his confession says otherwise", "post-mortem evidence, as reported; Daily Sketch, 1931")
lines_card("c45_box.png", "ROUSE IN THE WITNESS BOX", ["'the car was stolen'", "'I reported it to the police'", "'I lost my head'"], AS)
quote("c46_folly.png", "If he is an innocent man he has created a grave suspicion against himself by his own folly.", "Mr Justice Talbot, summing up, as reported")
big("c47_verdict.png", "31 JANUARY 1931", [("jury out about 25 minutes", INK), ("GUILTY", ACCENT)], "'I am innocent, sir.'")
big("c48_appeal.png", "COURT OF CRIMINAL APPEAL · 23 FEBRUARY 1931", [("the women's evidence prejudiced the jury", INK), ("DISMISSED", ACCENT)])
tags("c49_what.png", [("THE NUT", "Buckle's evidence"), ("HIS WORDS", "'bonfire' · 'stolen' · 'harem' · 'I was responsible'")], "ANALYSIS · WHAT CONVICTED HIM?")
big("c50_bedford.png", "BEDFORD GAOL", [("Tuesday, 10 March 1931", INK)])
headline("c51_sketch.png", "ROUSE'S OWN STORY", "Daily Sketch · March 1931", HEADL)
tags("c52_account.png", [("CROWN", "a mallet"), ("CONFESSION", "his hands"), ("THE NUT", "both agree")], "ONE MORE ACCOUNT")
lines_card("c53_desc.png", "THE MAN · AS ROUSE DESCRIBED HIM", ["about forty", "five foot six to five foot eight", "a light overcoat", "'the appearance of a clerk'"], "Rouse's description, unverified")
big("c54_grave.png", "ST EDMUND'S CHURCHYARD · HARDINGSTONE", [("In Memory of an Unknown Man", INK), ("Died Nov. 6, 1930", ACCENT)], "the inscription on his grave")
big("c55_briggs.png", "2012 · A FAMILY'S REQUEST", [("William Thomas Briggs", INK), ("missing since November 1930", ACCENT)], "as reported")
doc("c56_dna.png", "THE 2014 DNA TEST", [("who", "University of Leicester, with Northumbria University"), ("sample", "a tissue slide from the 1930 post-mortem"), ("method", "mitochondrial DNA"), ("result", "not consistent: Briggs EXCLUDED")], "University of Leicester, January 2014, as reported", hi=("EXCLUDED",))
lines_card("c57_two.png", "TWO MEN WITHOUT AN ENDING", ["the unknown man of Hardingstone", "William Thomas Briggs, still missing"])
big("c58_close.png", "THE FILE", [("a mechanism", INK), ("a motive", INK), ("no name", ACCENT)])
big("c59_name.png", "HARDINGSTONE · 6 NOVEMBER 1930", [("An Unknown Man", INK)])
C.title(P("c60_end.png"), "PRECINCT ARCHIVE", "Case file closed")
print("done")
