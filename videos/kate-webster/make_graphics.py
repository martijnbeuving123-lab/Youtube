"""Cards, timelines and schematic maps for the Kate Webster video (our own graphics).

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
SRC = "Sources: Old Bailey Proceedings t18790630-653; Trial of Kate Webster (1925)"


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



# ---------- Kate Webster video cards ----------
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
NEWS = "as reported, BBC News / Daily Telegraph, 5 July 2011"

big("c01_site.png", "PARK ROAD, RICHMOND · 22 OCTOBER 2010", [("Building works", INK), ("behind an empty pub", ACCENT)], "the old Hole in the Wall")
doc("c02_object.png", "REPORTED · OCTOBER 2010", [("found", "'a dark circular object'"), ("where", "site of the old stables, Hole in the Wall"), ("under", "foundations at least forty years old")], NEWS, hi=("dark circular object",))
doc("c03_open.png", "INQUEST · BARNES · MARCH 1879", [("remains", "from a box in the Thames"), ("identity", "unknown"), ("verdict", "OPEN")], "Wikipedia summary of contemporary reports", hi=("OPEN",))
tags("c04_chain.png", [("SILK DRESS", "her employer's"), ("A BOX", "over Richmond Bridge"), ("A VAN", "18 March"), ("A LETTER", "in the clothes")], "PROVED BY CIRCUMSTANCE")
tags("c05_tests.png", [("1650–1880", "carbon date"), ("VICTORIAN", "a layer of tiles"), ("NO DNA", "no relatives traced")], "2011")
C.title(P("c06_title.png"), "PRECINCT ARCHIVE", "The murder of Julia Martha Thomas · Richmond, 1879")
analysis("c06b_question.png", "What did the jury have?", "when no one could name the dead")
big("c08_thomas.png", "2 MAYFIELD COTTAGES · 1879", [("Julia Martha Thomas", INK)], "about 54 · former schoolteacher · twice widowed")
quote("c09_temper.png", "An excitable temperament.", "Elliott O'Donnell, summarising contemporary accounts, 1925")
timeline("c10_record.png", "KATE WEBSTER'S RECORD", [("1864", "Wexford: larceny"), ("1868", "Liverpool: four years"), ("1875", "Teddington: 36 charges"), ("1877", "twelve months")], hi=2)
lines_card("c11_names.png", "ONE WOMAN, FIVE NAMES", ["Webb", "Webster", "Gibbs · Gibbons", "Lawler (born Kate Lawler)"], "names used, as recorded")
big("c13_hired.png", "29 JANUARY 1879", [("Miss Loder recommends her.", INK), ("Engaged on the spot.", ACCENT)], "no inquiry into her character")
quote("c14_trying.png", "At first I thought her a nice old lady … but I found her very trying.", "Kate Webster, statement, July 1879")
doc("c15_diary.png", "DIARY OF JULIA MARTHA THOMAS · LAST ENTRY", [("February 1879", "Gave Katherine warning to leave")], REC, hi=("warning",))
timeline("c16_days.png", "THE LAST DAYS", [("28 Feb", "due to leave"), ("Sun 2 Mar", "half-day; back late"), ("9 p.m.", "Mrs Thomas home")], hi=1)
quote("c17_agitated.png", "The neglect of her servant to return home at the proper time.", "Mrs Thomas to a fellow member of the congregation, 2 March 1879, as reported")
big("c18_source.png", "WHAT HAPPENED NEXT", [("One source:", INK), ("her own statement, 28 July 1879", ACCENT)], "a quarrel · a fall · the throat")
big("c19_days.png", "2–4 MARCH 1879", [("the scullery copper", INK), ("the kitchen fire", INK)], "Monday was washing day")
tags("c20_bag.png", [("GLADSTONE BAG", "black · never found"), ("BONNET-BOX", "corded, wooden")], "WHAT SHE PACKED")
big("c21_mrsthomas.png", "HAMMERSMITH · TUESDAY 4 MARCH 1879", [("'Mrs Thomas'", ACCENT)], "in her employer's silk dress")
doc("c24_wheatley.png", "BARNES RAILWAY BRIDGE · 5 MARCH 1879", [("before 7 a.m.", "Henry Wheatley, coal porter"), ("in shallow water", "a wooden box"), ("inside", "human remains, in brown paper")], "evidence summarised from the trial record")
quote("c25_doctor.png", "A young person with very dark hair.", "the examining doctor, March 1879 (wrong: Mrs Thomas was about 54)")
doc("c26_inquest.png", "INQUEST · 10–11 MARCH 1879", [("verdict", "open"), ("burial", "Barnes Cemetery, 19 March 1879"), ("name", "none")], "Wikipedia summary of contemporary reports", hi=("none",))
big("c26b_press.png", "THE PRESS · MARCH 1879", [("THE BARNES MYSTERY", ACCENT)], "a dissecting-room prank?")
lines_card("c27_why.png", "WHY NOBODY ASKED", ["she lived alone", "she went away for weeks at a time", "a maid still answered the door"], "inference, not a fact from the file", tag="ANALYSIS")
contested("c28_legend.png", "A story told later", "no evidence of it was offered at the trial · several versions", "'no acceptable evidence' · L. R. Gribble, 1957")
doc("c29_sale.png", "SALE OF FURNITURE · 9 MARCH 1879", [("buyer", "John Church, the Rising Sun, Hammersmith"), ("price", "£68, £18 in advance"), ("seller", "'Mrs Thomas'")], "summarised from the trial record", hi=("'Mrs Thomas'",))
big("c30_van.png", "TUESDAY 18 MARCH 1879", [("'Who ordered this?'", INK), ("'Mrs Thomas.'", ACCENT)], "the removal van at the door")
doc("c32_letter.png", "IN THE CLOTHES IN THE VAN", [("a letter addressed to", "Mrs Thomas: the real one")], REC, hi=("real one",))
lines_card("c33_search.png", "SEARCH · 2 MAYFIELD COTTAGES", ["stains", "burned fragments in the hearth", "traces behind the copper", "a letter with her address in Ireland"], "as reported")
big("c34_ric.png", "ROYAL IRISH CONSTABULARY · WEXFORD", [("Known here since 1864.", INK), ("Arrested: 29 March 1879", ACCENT)], "at her uncle's farm, Killanne")
lines_card("c36_problem.png", "THE CROWN'S PROBLEM", ["the accused: in custody", "the victim: missing", "the remains: no name, an open verdict"], "", tag="ANALYSIS")
big("c37_cleared.png", "ACCUSED BY HER", [("John Church · Henry Porter", INK), ("innocent · cleared", ACCENT)], "both had solid alibis")
big("c38_trial.png", "CENTRAL CRIMINAL COURT · 2–8 JULY 1879", [("The Queen v. Webster", INK)], "six days")
timeline("c39_chain.png", "THE CROWN'S CHAIN", [("2 Mar", "last seen"), ("4 Mar", "her dress, her name"), ("4–5 Mar", "a box in, a box out"), ("18 Mar", "the van, the flight")], hi=2)
lines_card("c40_defence.png", "THE DEFENCE", ["no one saw a killing", "no one could name the remains", "her devotion to her son"], "Warner Sleigh, for the prisoner")
doc("c41_durden.png", "MARIA DURDEN, BONNET-MAKER · EVIDENCE", [("a week before 2 March", "Webster spoke of going to Birmingham"), ("to sell", "property, jewellery, and a house her aunt had left her")], "summarised from the trial record", hi=("aunt",))
lines_card("c42_proved.png", "WHAT THE CHAIN PROVED", ["Mrs Thomas vanished on a Sunday night", "her maid took her clothes, name and furniture", "the maid ran when the van exposed her"], "our reading", tag="ANALYSIS")
lines_card("c43_weak.png", "THE WEAK LINK", ["Robert Porter's box at Richmond Bridge", "= Henry Wheatley's box at Barnes?", "the only medical description: 'young, very dark hair'"], "an inference the jury made", tag="ANALYSIS")
big("c44_verdict.png", "VERDICT", [("GUILTY", ACCENT)], "after about an hour and a quarter")
quote("c45_lawtimes.png", "A scene of uncertainty, if not of confusion.", "The Law Times, 1879")
lines_card("c46_matrons.png", "A JURY OF MATRONS", ["twelve women from the court", "a surgeon named Bond", "the question: 'quick with child'?", "the answer: no"], "an old procedure, protested at the time")
timeline("c47_confess.png", "TWO CONFESSIONS", [("first", "blames Strong"), ("28 July", "sole responsibility")], hi=1)
big("c48_exec.png", "WANDSWORTH · 29 JULY 1879", [("9 a.m.", INK)], "hangman: William Marwood")
lines_card("c49_graves.png", "TWO GRAVES", ["Barnes Cemetery: unidentified, plot not recorded", "Wandsworth: unmarked, a prison yard"], "")
timeline("c50_parkroad.png", "PARK ROAD, RICHMOND", [("1879", "the murder"), ("1952", "the Attenboroughs move in"), ("2007", "the pub closes"), ("2010", "the skull")], hi=3)
tags("c52_tests.png", [("1650–1880", "carbon date, Edinburgh"), ("VICTORIAN", "on a layer of tiles"), ("FRACTURES", "consistent with a fall"), ("COLLAGEN", "low: consistent with heat")], "THE 2011 TESTS")
big("c52b_nodna.png", "WHAT THE TESTS COULD NOT DO", [("NO DNA", ACCENT)], "no children · no relatives traced · her burial plot unrecorded")
lines_card("c53_could.png", "WHAT THE TESTS COULD PROVE", ["old · Victorian · a fall · heat", "none of them names anyone", "the place does: a short walk from her door"], "interpretation", tag="ANALYSIS")
big("c54_two.png", "OUR READING", [("1879: circumstance named the killer", INK), ("2011: circumstance named the victim", ACCENT)])
doc("c55_coroner.png", "CORONER'S CONCLUSION · JULY 2011", [("the skull", "Julia Martha Thomas"), ("verdict", "unlawful killing"), ("replaces", "the open verdict of 1879")], NEWS, hi=("unlawful killing",))
quote("c55b_police.png", "Good old-fashioned detective work, historical records and technological advances came together to solve the 'Barnes Mystery'.", "the police, July 2011, as reported")
big("c57_close.png", "THE BARNES MYSTERY", [("1879  CONVICTED", INK), ("2011  NAMED", ACCENT)], "solved twice")
big("c58_memory.png", "IN MEMORY", [("Julia Martha Thomas", INK)], "Richmond · 1879")
C.title(P("c59_end.png"), "PRECINCT ARCHIVE", "This case file is closed")
