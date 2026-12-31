"""Cards, timelines and schematic maps for the Müller video (our own graphics).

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
SRC = "Source: Old Bailey Proceedings, t18641024-920"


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



# ---------- Müller video cards ----------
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

big("c01_carriage.png", "NORTH LONDON RAILWAY · CARRIAGE No. 69", [("A hat under the seat.", INK), ("Not the dead man's.", ACCENT)], "first-class compartment · Saturday 9 July 1864")
quote("c03_lambert.png", "He said it was not his father's hat.", "PC Lewis Lambert, of Briggs's son · Old Bailey record")
tags("c04_objects.png", [("A HAT", "left under the seat"), ("A BOX", "named 'Death'"), ("A CHAIN", "exchanged in Cheapside"), ("A WATCH", "sewn into leather"), ("A HAT", "cut down")], "THE FIRST MURDER ON A BRITISH TRAIN")
C.title(P("c05_title.png"), "PRECINCT ARCHIVE", "Thomas Briggs and Franz Müller · North London Railway, 1864")
big("c06_saturday.png", "SATURDAY 9 JULY 1864", [("Thomas Briggs, 69", INK), ("a clerk at Robarts & Co.", DIM)], "dinner with family in Peckham · home to Clapton Square")
quote("c07_buchan.png", "…to see whether he was in time for the train.", "David Buchan, on Mr Briggs checking his watch · Old Bailey record")
lines_card("c09_compartment.png", "A COMPARTMENT CARRIAGE, 1864", ["separate doors to the outside", "no corridor", "no way to reach the guard"], "Our diagram from the record")
lines_card("c10_timetable.png", "THE 9.50 FROM FENCHURCH STREET", ["left Bow 10.01", "left Hackney Wick 10.05", "1 mile 414 yards: 'three minutes or three minutes and a half'"], "Benjamin Ames, guard · " + SRC)
big("c12_mitford.png", "THE MITFORD CASTLE · OLD FORD", [("A man on the line", INK), ("between Hackney Wick and Bow", ACCENT)], "1,434 yards from Bow · 740 yards from Hackney Wick")
doc("c13_search.png", "PC DOUGAN'S SEARCH · REMOVED FROM THE VICTIM", [("money", "four sovereigns · a florin · 10s 6d"), ("other", "silver snuff-box · diamond ring, little finger"), ("ticket", "half a first-class ticket"), ("missing", "gold watch and chain · 'a patent fastening'")], R, hi=("missing",))
tags("c14_takenleft.png", [("TAKEN", "gold watch · gold chain"), ("LEFT", "sovereigns · diamond ring · snuff-box"), ("ON THE MAT", "one small link")], "ANALYSIS · WHAT A ROBBER TOOK")
doc("c15_letheby.png", "DR HENRY LETHEBY · CARRIAGE No. 69, FIRST COMPARTMENT", [("finding", "'all the characteristics of human blood'"), ("where", "off-side door: handle, step, footboard")], R)
quote("c16_greenwood.png", "As if the hat had been pressed down hard on the head, and pulled off.", "George Greenwood, station-master, Chalk Farm · Old Bailey record")
big("c17_reward.png", "REWARD", [("£100 Government", INK), ("£100 Robarts & Co.", INK), ("£100 North London Railway", INK), ("= £300", ACCENT)], "Hold on to that")
big("c18_cheapside.png", "MONDAY 11 JULY · JUST BEFORE 10 A.M.", [("55 Cheapside", INK), ("John Death, jeweller", ACCENT)])
doc("c19_exchange.png", "THE EXCHANGE · 55 CHEAPSIDE", [("brought in", "a gold chain, valued £3 10s"), ("taken away", "a new chain, £3 5s · 'a finger ring'"), ("the ring", "white cornelian, a head rudely engraved")], R)
big("c20_death.png", "A SMALL CARD BOX", [("DEATH", ACCENT), ("55 Cheapside", INK)], "the jeweller's name, printed on the lid")
big("c21_parkterrace.png", "16 PARK TERRACE · OLD FORD ROAD", [("Franz Müller, 23", INK), ("journeyman tailor", DIM)], "lodging with Mr and Mrs Blyth · near Victoria Park")
quote("c22_haffa.png", "He went out with a slipper on his foot.", "John Haffa, journeyman tailor · Old Bailey record")
quote("c23_repsch.png", "His old one was smashed, and he had thrown it in the dust-hole.", "Elizabeth Repsch · Old Bailey record")
quote("c24_eliza.png", "It is a different hat.", "Eliza Matthews, wife of Jonathan Matthews, cab driver · Old Bailey record")
doc("c25_pawn.png", "PAWN TICKETS AND A PASSAGE", [("watch and chain", "his own · Cox's, Leicester Square · £4"), ("coat", "the Minories · 6s"), ("passage", "to New York · Grinnell & Co., London Docks · £4"), ("ship", "Victoria, sailed Friday 15 July")], R, hi=("Victoria",))
contested("c26_readings.png", "Two readings", "'He had not money enough to go to America'", "John Henry Glass · Old Bailey record · interpretation")
big("c27_handbill.png", "MONDAY 18 JULY · NINE DAYS AFTER", [("A cab driver", INK), ("reads a handbill", ACCENT)])
quote("c28_matthews.png", "It is the box that I put my foot on, on the Tuesday morning.", "Jonathan Matthews · Old Bailey record")
big("c29_walker.png", "THE HATTER", [("Walker", INK), ("49 Crawford Street", ACCENT)], "Marylebone")
doc("c33_berth.png", "ON BOARD THE VICTORIA · BERTH No. 9", [("box", "a large black box · key from his waistcoat pocket"), ("the watch", "'sewn up in a piece of leather'"), ("the hat", "'standing in the box'")], R, hi=("the hat",))
big("c34_nine.png", "JOHN DEATH ON THE VICTORIA", [("Nine men", INK), ("'There were eight others'", ACCENT)], "Inspector Richard Tanner · Old Bailey record")
quote("c35_cheapside.png", "I bought it in Cheapside, and gave seven shillings and sixpence for it.", "Franz Müller, as reported by Inspector Tanner")
tags("c36_ring.png", [("TO THE REPSCHES", "bought at the docks"), ("TO TANNER", "bought in Cheapside"), ("JOHN DEATH", "55 Cheapside · price 5s")], "ANALYSIS · ONE RING, TWO SHOPS")
lines_card("c37_cutdown.png", "BRIGGS'S HAT, AS FOUND IN NEW YORK", ["1 to 1½ inches removed", "the band cut away", "'silk pasted down to hide the stitching'"], R)
lines_card("c40_chain.png", "THE CROWN'S CHAIN", ["Briggs's chain → Death's counter → Death's box → Matthews's daughter", "carriage hat → Matthews → Walker's lining", "Briggs's watch + cut-down hat → Müller's box"], "Our diagram · " + SRC)
quote("c41_lining.png", "One of about 500 linings that I bought, all French samples.", "Thomas Henry Walker, hatter · Old Bailey record")
big("c42_strongest.png", "ANALYSIS · STRONGEST LINK", [("a rare lining", INK), ("described in advance", INK), ("it fitted", ACCENT)])
lines_card("c43_limits.png", "AND ITS LIMITS", ["Walker's former foreman: 'three or four of that particular pattern'", "Matthews: 'I find I am in error about my hats altogether'"], "Old Bailey record · interpretation", tag="ANALYSIS")
quote("c44_entitled.png", "If I am entitled to it, I shall expect it.", "Jonathan Matthews, cross-examined by Serjeant Parry")
lines_card("c45_remove.png", "WHAT A DOUBTFUL WITNESS CANNOT REMOVE", ["the box: Eliza Matthews, John Death", "the watch and the cut-down hat: found by the police"], "interpretation", tag="ANALYSIS")
quote("c46_digance.png", "If the piece which has been cut off had been now on it, it would have enabled me to speak positively.", "Daniel Digance, hatter · Old Bailey record")
quote("c47_lee.png", "Good-night, Tom.", "Thomas Lee, at Bow station · Old Bailey record")
lines_card("c48_lee.png", "THOMAS LEE", ["saw two men with the victim minutes before", "did not go to the police", "'I know what a bother it is in prosecution cases'"], "interpretation", tag="ANALYSIS")
lines_card("c49_alibi.png", "THE DEFENCE · THE ROUTE", ["Jewry Street, Aldgate", "→ Vassall Road, Camberwell", "→ Camberwell Gate → London Bridge", "→ Fenchurch Street"], SRC)
timeline("c50_times.png", "SATURDAY 9 JULY · THE ALIBI'S CLOCK", [("9.30", "Camberwell door (Jones)"), ("9.45", "Briggs's ticket, Fenchurch St"), ("9.50", "train leaves"), ("9.55", "last omnibus, Camberwell Gate")], hi=2)
lines_card("c51_alibi.png", "THE ALIBI WEIGHED", ["a kitchen clock", "a telegram found 'two or three weeks ago'", "not called at the police court or the inquest"], "interpretation", tag="ANALYSIS")
big("c52_guilty.png", "SATURDAY 29 OCTOBER 1864", [("GUILTY.", INK), ("DEATH.", ACCENT)], SRC)
quote("c54_gethan.png", "Ich habe es gethan. (I have done it.)", "reported by Dr Louis Cappel · not in the trial record")
contested("c55_confession.png", "The confession", "one witness · reported after the execution · never tested in court", "the verdict came first · interpretation")
big("c56_act.png", "REGULATION OF RAILWAYS ACT 1868", [("a means of communication", INK), ("between passengers and the guard", ACCENT)], "and the small windows between compartments, 'Müller's lights'")
big("c57_twohats.png", "TWO HATS", [("one left behind", INK), ("one cut down", INK), ("Thomas Briggs, 1864", ACCENT)])
C.title(P("c58_end.png"), "PRECINCT ARCHIVE", "This case file is closed")
