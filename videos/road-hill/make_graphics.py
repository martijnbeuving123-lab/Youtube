"""Cards, timelines and schematic maps for the Road Hill video (our own graphics).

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
SRC = "Source: The Road Murder (1860), Wellcome Collection"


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



# ---------- Road Hill video cards ----------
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


RM = "The Road Murder (1860)"
REC = "RECONSTRUCTION from the 1860 evidence · not a facsimile"

big("c01_bowstreet.png", "BOW STREET, LONDON · APRIL 1865", [("A young woman", INK), ("asks to make a statement.", ACCENT)], "five years after Road")
big("c01b_twodates.png", "ROAD, WILTSHIRE", [("1860: a detective names her.", INK), ("1865: she confesses.", ACCENT)])
doc("c03_laundry.png", "LAUNDRY BOOK · ROAD HILL HOUSE", [("Monday 2 July 1860", "night gowns entered: 3"), ("received by the laundress", "2")], REC, hi=("2",))
quote("c03b_missing.png", "A nightgown was missing. Upon the strength of that one circumstance…", RM + ", p. 2")
big("c04_title.png", "1860", [("THE ROAD HILL", INK), ("HOUSE MURDER", ACCENT)], "widely remembered as one of the first great cases of a Scotland Yard detective in the country")
C.title(P("c05_title.png"), "PRECINCT ARCHIVE", "Francis Saville Kent and Jonathan Whicher · Road, Wiltshire, 1860–1865")
timeline("c05b_strip.png", "FIVE YEARS", [("1860", "named"), ("1865", "confessed")], hi=1)
lines_card("c07_family.png", "THE KENT HOUSEHOLD, 1860", ["first marriage: older daughters · Constance, 16 · William, 15", "second marriage: two small girls · Francis Saville, 3", "Samuel Kent, factory sub-inspector"], "names only · " + SRC)
timeline("c09_friday.png", "FRIDAY 29 JUNE 1860", [("8 p.m.", "children to bed"), ("11.05", "Francis seen asleep"), ("11.35", "nursery door shut"), ("night", "shutters fastened")], hi=1)
timeline("c10_saturday.png", "SATURDAY 30 JUNE 1860", [("5 a.m.", "the cot is empty"), ("7.15", "the alarm"), ("morning", "found in the servants' privy")], hi=0)
quote("c12_labyrinth.png", "A circuitous one, and, to a stranger … quite a labyrinth.", "local report, reprinted in " + RM + ", p. 5")
doc("c13_inquest.png", "CORONER'S INQUEST · ROAD", [("Monday 2 July 1860", "Red Lion Inn, then the Temperance Hall"), ("sittings", "one"), ("verdict", "open: no one named")], SRC)
lines_card("c13b_closedhouse.png", "A CLOSED HOUSE", ["doors locked and barred", "no window forced", "one drawing-room window found open", "twelve people inside, nine of them adults"], "our diagram · " + SRC)
big("c14_gough.png", "ELIZABETH GOUGH, NURSEMAID", [("Arrested. Examined.", INK), ("Released.", ACCENT)], "never charged again")
doc("c15_book.png", "LAUNDRY BOOK · MONDAY 2 JULY 1860", [("Miss Constance", "night gowns: 3"), ("arrived at the laundry", "2")], REC, hi=("Miss Constance",))
quote("c16_holley.png", "If I did not return it in forty-eight hours he would have me apprehended under a special warrant.", "Hester Holley, laundress · " + RM + ", p. 13")
big("c18_whicher.png", "DETECTIVE-INSPECTOR JONATHAN WHICHER", [("born Camberwell 1814", INK), ("constable 1837", INK), ("Detective Branch 1842", ACCENT)])
quote("c19_dickens.png", "A reserved and thoughtful air, as if he were engaged in deep arithmetical calculations.", "Charles Dickens, as quoted in later accounts")
lines_card("c20_detective.png", "A DETECTIVE, 1860", ["plain clothes", "paid by the state", "answerable to London, not to the county"], "interpretation · " + SRC)
quote("c21_inmate.png", "I have reason to believe that the said murder was perpetrated by an inmate of the house.", "Whicher's sworn information, 20 July 1860 · " + RM + ", p. 9")
doc("c22_linen.png", "CONSTANCE'S LINEN LIST · 16 JULY 1860", [("in her own hand", "3 night dresses")], REC, hi=("3 night dresses",))
timeline("c23_count.png", "THREE, THEN TWO", [("Sat 30 June", "one on her bed: 'very clean'"), ("Mon 2 July", "housemaid: 3 into the basket"), ("Mon 2 July", "laundress: 2 arrived")], hi=2)
tags("c24_three.png", [("No. 1", "worn that night?"), ("No. 2", "on the bed, very clean"), ("No. 3", "into the basket?")], "THREE NIGHTDRESSES")
quote("c24b_keene.png", "It by no means follows that it was the one worn the previous night.", "Keene's Bath Journal, 28 July 1860")
quote("c25_moody.png", "It may be to your home, but mine is different.", "Emma Moody, 17, schoolfellow, of Constance · " + RM + ", p. 11")
quote("c25b_moody.png", "The second family were treated better than the first.", "Emma Moody · " + RM + ", p. 11")
quote("c26_implicated.png", "I suspect that Miss Constance Kent is implicated in the crime.", "Whicher's information · " + RM)
quote("c27_warrant.png", "I am a police officer, and hold a warrant for your apprehension.", "Whicher's evidence · " + RM + ", p. 10")
big("c28_williamson.png", "A SECOND MAN FROM SCOTLAND YARD", [("Sergeant Williamson", INK)])
quote("c28b_tittle.png", "Not a tittle upon which a conviction could for a moment be expected against her. But let it be remembered, neither is there against anyone else.", "Keene's Bath Journal, 28 July 1860")
doc("c29_exam.png", "EXAMINATION · FRIDAY 27 JULY 1860", [("place", "Temperance Hall, Road"), ("witnesses", "Gough, Nutt, Moody, Parsons, Hatherell, Cox, Holley")], SRC)
quote("c29b_cox.png", "I cannot swear it was there when the baskets left the house.", "Sarah Cox, housemaid · " + RM)
quote("c30_edlin.png", "A paltry bedgown was missing.", "Peter Edlin, counsel for Constance Kent · " + RM + ", p. 13")
quote("c30b_reward.png", "Anxious for the reward that has been offered.", "Edlin, of the police · " + RM + ", p. 13")
quote("c31_position.png", "A young lady in the position of life of Miss Constance Kent.", "Edlin · " + RM + ", p. 13")
big("c31b_discharged.png", "FRIDAY 27 JULY 1860 · 7 P.M.", [("DISCHARGED", ACCENT), ("father's recognisance £200", INK)])
lines_card("c32_prove.png", "WHAT THE NIGHTDRESS COULD PROVE", ["a count that does not add up", "in a room where one girl slept alone", "it could not prove who took it, when, or why"], "interpretation", tag="ANALYSIS")
quote("c32b_transfer.png", "Her nightgown may have been removed in order to transfer suspicion to her.", "Keene's Bath Journal · " + RM + ", p. 31")
lines_card("c33_count.png", "THE COUNT", ["housemaid: three went in", "laundress: two came out", "nobody saw it leave", "the clean one on the bed: a switch, or just clean?"], "interpretation", tag="ANALYSIS")
lines_card("c34_why.png", "WHY THEY TURNED ON HIM", ["thin evidence", "'a young lady in the position of life'", "'anxious for the reward'", "a London policeman in a gentleman's house"], "our reading", tag="ANALYSIS")
quote("c35_rash.png", "Rash and cruel.", RM + ", p. 2")
quote("c35b_blunder.png", "The arrest of Constance Kent was a blunder.", RM + ", p. 4")
doc("c37_slack.png", "MR SLACK'S INQUIRY · AUTUMN 1860", [("who", "a Bath solicitor"), ("outcome", "the nursemaid examined again, and released")], SRC)
quote("c38_oath.png", "I do not know what has become of it. I had three nightdresses.", "Constance Kent, on oath, autumn 1860 · " + RM + ", p. 45")
quote("c39_heaven.png", "Locked up in the consciences of its perpetrators, and in the judgment-book of Heaven.", RM + ", p. 63")
timeline("c40_whicher.png", "JONATHAN WHICHER AFTER ROAD", [("1862", "Warsaw"), ("1863", "ill"), ("18 Mar 1864", "retired: 'congestion of the brain'")], hi=2)
big("c41_brighton.png", "BRIGHTON · 1864–65", [("St Paul's Church", INK), ("St Mary's Home", INK), ("the Rev. Arthur Wagner", ACCENT)])
big("c42_confession.png", "BOW STREET · 25 APRIL 1865", [("a written confession", ACCENT)], "before Sir Thomas Henry, chief magistrate")
quote("c43_westbury.png", "Is not privileged so as to decline to answer a question.", "Lord Westbury, Lord Chancellor, House of Lords, 1865")
big("c44_assizes.png", "WILTSHIRE ASSIZES · SALISBURY", [("July 1865", INK), ("GUILTY, on her own plea", ACCENT)], "the records differ by two days")
doc("c45_sentence.png", "SENTENCE · 1865", [("sentence", "death"), ("commuted", "penal servitude for life"), ("files", "HO 144/20/49113 · PCOM 4/62/23 · The National Archives")], "The National Archives catalogue")
doc("c46_statement.png", "HER STATEMENT · as published by Dr J. C. Bucknill", [("The Times", "28 August 1865"), ("she said", "a candle and matches · the drawing-room window · a razor"), ("the nightdress", "burned")], "her account, 1865 · never tested in court")
doc("c47_burned.png", "LAUNDRY BOOK · 1860", [("Miss Constance", "night gowns: 3 · arrived: 2"), ("1865", "BURNED, by her own account")], REC, hi=("BURNED",))
contested("c48_reliable.png", "How reliable is the confession?", "1865: 'a razor'  ·  1860, the surgeon: 'a long pointed knife'", "Joshua Parsons, surgeon · " + RM + ", p. 12")
quote("c48b_point.png", "Nothing but a direct point would do.", "Joshua Parsons, surgeon, 1860 · " + RM + ", p. 12")
contested("c49_plea.png", "A guilty plea", "no cross-examination · the motive never explained · 'no hatred or jealousy'", "interpretation")
contested("c50_alone.png", "Did she act alone?", "No one else was ever charged. The record does not answer it.", "interpretation")
timeline("c52_australia.png", "AFTER PRISON · 1885", [("England", "released 1885"), ("Tasmania", ""), ("Melbourne", ""), ("Sydney", "nurse Ruth Emilie Kaye")], hi=3)
timeline("c53_lives.png", "TWO LIVES", [("1860", "named"), ("1865", "confessed"), ("1881", "Whicher dies"), ("1885", "released"), ("1944", "she dies, aged 100")], hi=1)
big("c54_moonstone.png", "THE MOONSTONE · WILKIE COLLINS · 1868", [("Sergeant Cuff", INK), ("a missing nightdress", ACCENT), ("a laundry book", ACCENT)], "'detective-fever'")
big("c55_close.png", "ROAD HILL HOUSE", [("1860 NAMED", INK), ("1865 CONFESSED", ACCENT)], "between them, a detective's career")
big("c56_francis.png", "IN MEMORY", [("Francis Saville Kent", INK)], "Road, Wiltshire · 1860")
C.title(P("c57_end.png"), "PRECINCT ARCHIVE", "This case file is closed")
