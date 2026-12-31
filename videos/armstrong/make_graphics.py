"""Cards, plans and schematic maps for the Armstrong (Hay, 1921-22) video (our own graphics).

    python3 videos/armstrong/make_graphics.py

Writes videos/armstrong/assets/cards/*.png (1920x1080). Words and figures from research.md
(Trial of Herbert Rowse Armstrong, Notable British Trials, 1927). Maps and plans are schematic.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gfx_lib as G
from gfx_lib import *

G.SRC = "Source: Trial of Herbert Rowse Armstrong (Notable British Trials, 1927)"
NBT = "Trial of Herbert Rowse Armstrong (NBT, 1927)"
TY = "our typed transcription · " + NBT


def street(name, title, left, right, extra=(), dots=0, dusk=False, foot="schematic · positions approximate"):
    img, d = canvas()
    label(d, title, 80)
    road = (40, 37, 32) if not dusk else (24, 22, 20)
    d.rectangle((160, 470, 1760, 610), fill=road)
    d.text((820, 515), "BROAD STREET", font=font(MONO_B, 40), fill=DIM)
    for (x0, y0, x1, y1, txt) in ((260, 200, 900, 450, left), (1020, 630, 1660, 880, right)):
        d.rectangle((x0, y0, x1, y1), outline=CREAM, width=4, fill=(30, 27, 23))
        for i in range(3):
            wx = x0 + 60 + i * 190
            lit = (220, 190, 110) if not dusk else (60, 55, 45)
            d.rectangle((wx, y0 + 40, wx + 120, y0 + 110), fill=lit)
        para(d, x0 + 30, y0 + 140, txt, font(SERIF_B, 42), INK, 26, 50)
    if dots:
        for i in range(dots):
            x = 600 + i * 22
            d.ellipse((x, 530 - (i % 2) * 20, x + 10, 540 - (i % 2) * 20), fill=ACCENT)
        d.text((1400, 380), "≈ 20 invitations", font=font(SERIF_B, 52), fill=ACCENT)
    for (x, y, t) in extra:
        d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=ACCENT)
        d.text((x + 24, y - 28), t, font=font(SERIF_I, 40), fill=INK)
    centered(d, 1010, foot, font(SERIF_I, 30), DIM)
    save(img, name)


def wye_map(name):
    img, d = canvas()
    label(d, "HAY · ON THE WELSH BORDER", 80)
    d.line([(300, 900), (600, 700), (900, 640), (1200, 520), (1600, 300)], fill=(70, 100, 120), width=18)
    d.text((1300, 300), "River Wye", font=font(SERIF_I, 44), fill=(120, 150, 170))
    d.line([(1000, 160), (1040, 400), (980, 640), (1060, 960)], fill=DIM, width=4)
    for y in range(160, 960, 40):
        pass
    d.text((620, 200), "WALES", font=font(MONO_B, 48), fill=DIM)
    d.text((1150, 200), "ENGLAND", font=font(MONO_B, 48), fill=DIM)
    for (x, y, t, c) in ((900, 640, "Hay", ACCENT), (1080, 700, "railway station", INK), (1010, 820, "Cusop · Mayfield", INK)):
        d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=c)
        d.text((x + 26, y - 30), t, font=font(SERIF_B, 46), fill=c)
    centered(d, 1010, "schematic · border line approximate", font(SERIF_I, 30), DIM)
    save(img, name)


def scoreboard(name, cols, foot="Analysis · our reading"):
    img, d = canvas()
    n = len(cols); bw = 520 if n == 2 else 480; gap = (W - n * bw) / (n + 1)
    for i, (h, body) in enumerate(cols):
        x = gap + i * (bw + gap)
        d.rounded_rectangle((x, 240, x + bw, 820), 18, outline=CREAM, width=4, fill=(30, 27, 23))
        d.text((x + 36, 280), h, font=font(MONO_B, 44), fill=ACCENT)
        para(d, x + 36, 400, body, font(SERIF_B, 54), INK, 16, 68)
    centered(d, 940, foot, font(SERIF_I, 34), DIM)
    save(img, name)


def tally(name):
    img, d = canvas()
    label(d, "INVITATIONS TO TEA · AUTUMN 1921", 150, DIM)
    for i in range(20):
        x = 210 + (i % 10) * 155; y = 330 + (i // 10) * 170
        col = ACCENT if i == 19 else DIM
        d.rounded_rectangle((x, y, x + 90, y + 80), 10, outline=col, width=5, fill=(30, 27, 23) if i < 19 else ACCENT)
        d.arc((x + 80, y + 15, x + 120, y + 60), 270, 90, fill=col, width=5)
    centered(d, 720, "accepted: 1 · Wednesday 26 October", font(SERIF_B, 70), INK)
    centered(d, 830, "Oswald Martin · solicitor, Hay", font(SERIF_I, 50), DIM)
    centered(d, 990, "about twenty, by Martin's evidence · " + NBT, font(SERIF_I, 30), DIM)
    save(img, name)


def tea_plan(name):
    img, d = canvas()
    label(d, "THE DRAWING ROOM, MAYFIELD · 26 OCTOBER 1921", 80, DIM)
    d.rectangle((360, 200, 1560, 900), outline=CREAM, width=4)
    d.arc((760, 140, 1160, 260), 180, 360, fill=CREAM, width=4)
    d.text((880, 160), "bay window", font=font(SERIF_I, 36), fill=DIM)
    d.ellipse((860, 470, 1060, 670), outline=INK, width=4); d.text((890, 690), "tea table", font=font(SERIF_I, 36), fill=DIM)
    for r in (30, 55, 80):
        d.ellipse((1180 - r, 420 - r, 1180 + r, 420 + r), outline=ACCENT, width=3)
    d.text((1120, 520), "cake stand", font=font(SERIF_I, 36), fill=DIM)
    d.rectangle((560, 330, 700, 450), outline=INK, width=4); d.text((520, 460), "Martin's chair", font=font(SERIF_B, 38), fill=INK)
    centered(d, 1000, "schematic · after the evidence · not to scale", font(SERIF_I, 30), DIM)
    save(img, name)


def packets(name):
    img, d = canvas()
    label(d, "THE PACKETS · HIS ACCOUNT", 80)
    d.rectangle((830, 180, 1090, 330), outline=CREAM, width=5, fill=(222, 210, 182))
    d.text((850, 220), "¼ lb white", font=font(MONO_B, 40), fill=(40, 30, 24)); d.text((850, 270), "arsenic", font=font(MONO_B, 40), fill=(40, 30, 24))
    d.line((960, 330, 560, 470), fill=DIM, width=4); d.line((960, 330, 1360, 470), fill=DIM, width=4)
    d.text((380, 480), "half → about 20 packets", font=font(SERIF_B, 46), fill=INK)
    d.text((1220, 480), "half → bureau drawer", font=font(SERIF_B, 46), fill=INK)
    for i in range(20):
        x = 240 + (i % 10) * 62; y = 580 + (i // 10) * 80
        d.rectangle((x, y, x + 40, y + 30), fill=(222, 210, 182))
        d.line((x + 20, y + 34, x + 20, y + 60), fill=DIM, width=2)
    d.text((240, 780), "→ one per dandelion", font=font(SERIF_I, 42), fill=DIM)
    d.rectangle((1300, 600, 1560, 720), outline=ACCENT, width=5); d.text((1320, 630), "drawer", font=font(SERIF_I, 42), fill=ACCENT)
    centered(d, 980, "his evidence, April 1922 · " + NBT, font(SERIF_I, 30), DIM)
    save(img, name)


def bureau(name):
    img, d = canvas()
    label(d, "THE BUREAU IN THE STUDY · MAYFIELD", 80, DIM)
    d.rectangle((560, 220, 1360, 880), outline=CREAM, width=5, fill=(30, 27, 23))
    for x in (760, 1160):
        d.rectangle((x - 20, 260, x + 20, 600), outline=INK, width=4)
    for i in range(3):
        d.rectangle((600, 640 + i * 75, 1320, 700 + i * 75), outline=DIM, width=3)
    d.rectangle((820, 400, 1100, 480), outline=ACCENT, width=7)
    d.text((1120, 410), "← the little drawer", font=font(SERIF_B, 44), fill=ACCENT)
    centered(d, 1000, "schematic · after the evidence", font(SERIF_I, 30), DIM)
    save(img, name)


def pocket_packet(name):
    img, d = canvas()
    label(d, "HAY POLICE STATION · 4 JANUARY 1922 · PARCEL OPENED", 120, DIM)
    d.polygon([(760, 380), (1160, 380), (1220, 560), (700, 560)], outline=CREAM, fill=(222, 210, 182))
    d.line((760, 380, 960, 470, 1160, 380), fill=(120, 90, 70), width=3)
    centered(d, 640, "exhibit 32 · white arsenic · 3–3½ grains", font(SERIF_B, 62), INK)
    centered(d, 740, "folded 'as a chemist would fold teething powder'", font(SERIF_I, 46), DIM)
    centered(d, 840, "a possible fatal dose: 2 grains", font(SERIF_B, 52), ACCENT)
    centered(d, 990, "drawing (ours) · " + NBT, font(SERIF_I, 30), DIM)
    save(img, name)


def bars(name):
    img, d = canvas()
    label(d, "ARSENIC IN THE PARTS TESTED · MILLIGRAMS", 100)
    rows = [("liver", 138), ("caecum", 37.6), ("kidneys", 13.2)]
    for i, (k, v) in enumerate(rows):
        y = 300 + i * 140
        d.text((300, y), k, font=font(SERIF_B, 52), fill=INK)
        d.rectangle((620, y + 5, 620 + v * 7, y + 65), fill=ACCENT)
        d.text((640 + v * 7, y), f"{v:g}", font=font(MONO_B, 46), fill=INK)
    centered(d, 760, "total recovered: about 208 mg ≈ 3¼ grains", font(SERIF_B, 62), INK)
    centered(d, 850, "'the largest amount he had ever found' — John Webster", font(SERIF_I, 42), DIM)
    centered(d, 990, "other organs not shown · " + NBT, font(SERIF_I, 30), DIM)
    save(img, name)


def dandelions(name):
    img, d = canvas()
    label(d, "JUNE 1921 · HIS ACCOUNT, GIVEN IN APRIL 1922", 100, DIM)
    import random
    r = random.Random(3)
    d.rectangle((0, 560, W, H), fill=(28, 34, 24))
    for i in range(26):
        x = r.randint(100, 1820); y = r.randint(620, 960)
        d.ellipse((x - 18, y - 18, x + 18, y + 18), fill=(200, 170, 60))
        d.line((x, y + 18, x, y + 50), fill=(70, 100, 60), width=4)
    centered(d, 330, "a separate packet for each weed", font(SERIF_B, 76), INK)
    centered(d, 450, "drawing (ours)", font(SERIF_I, 36), DIM)
    save(img, name)


def build():
    tally("c01_tally.png")
    street("m02_broad.png", "HAY · BROAD STREET", "Cheese & Armstrong · H. R. Armstrong", "Griffiths & Martin · O. N. Martin")
    doc("c03_cert.png", "DEATH CERTIFICATE · 22 FEBRUARY 1921", [("Katharine Mary Armstrong · Mayfield, Cusop", "heart disease · nephritis · gastritis"), ("", "certified natural")], TY, hi=("certified natural",))
    timeline("c04_time.png", "THE FILE", [("31 Dec 1921", "arrested · attempted murder of Martin"), ("2 Jan 1922", "exhumation, Cusop churchyard"), ("31 May 1922", "hanged, Gloucester")], hi=1)
    scoreboard("c05_score0.png", [("THE LIVING MAN", "—"), ("THE BODY", "—")], "two cases · one file")
    C.title(P("t05_title.png"), "PRECINCT ARCHIVE", "Case file: Hay, 1921 · the tea and the grave")
    wye_map("m06_wye.png")
    big("c06_who.png", "HERBERT ROWSE ARMSTRONG", [("b. 1869 · Cambridge M.A.", INK), ("solicitor 1895 · Hay 1906", ACCENT)])
    big("c07_kath.png", "KATHARINE MARY FRIEND", [("of Teignmouth", INK), ("married June 1907", ACCENT)], "Mayfield, Cusop · half a mile from Hay")
    lines_card("c08_men.png", "TWO SOLICITORS", ["Armstrong · Royal Engineers (Territorial) · home 1919 · 'Major Armstrong' · clerk to the justices", "Oswald Martin · Griffiths & Martin · London Scottish · wounded August 1918"])
    street("m09_broad.png", "BROAD STREET · 1921", "Armstrong's office", "Martin's office", extra=((1500, 420, "13 Broad St · Dr Hincks"),))
    tags("c10_wills.png", [("1917", "will in her own hand · provision for the children"), ("8 July 1920", "will in her husband's handwriting · all to him")], "TWO WILLS")
    doc("c11_poison.png", "POISON BOOK · ENTRIES", [("7 June 1919", "arsenic · ½ lb"), ("11 January 1921", "arsenic · ¼ lb · H. R. Armstrong")], TY, hi=("¼ lb",))
    timeline("c12_ill.png", "HER ILLNESS", [("May 1919", "pain in the right arm · 'neuritis'"), ("Aug 1920", "seriously ill"), ("22 Aug 1920", "Barnwood, near Gloucester")], hi=2)
    doc("c13_letter.png", "DR TOWNSEND, BARNWOOD · 13 JANUARY 1921", [("", "a leave of absence on trial for three months")], TY, hi=("on trial",))
    timeline("c13_time.png", "JANUARY 1921", [("11 Jan", "arsenic bought"), ("22 Jan", "she comes home"), ("27 Jan", "Nurse Eve Allen arrives")], hi=0)
    big("c14_gait.png", "DR HINCKS", [("'high-steppage gait'", INK), ("a sign he noted in her walk", DIM)])
    timeline("c15_feb.png", "FEBRUARY 1921 · NURSE'S EVIDENCE", [("13 Feb", "sickness begins"), ("16 Feb", "doctor daily"), ("18 Feb", "cannot leave her bed"), ("22 Feb", "dies")], hi=3)
    quote("q16_nurse.png", "Nurse, I am not going to die, am I, because I have everything to live for—my children and my husband.", "Katharine Armstrong, as recalled by Nurse Eve Allen in evidence")
    doc("c17_hincks.png", "IN EVIDENCE · DR HINCKS, TO THE JUDGE", [("Q.", "You did not then suspect that it had been introduced by somebody?"), ("A.", "Oh, no.")], TY)
    timeline("c18_1921.png", "1921", [("spring", "Italy"), ("Whitsun", "a proposal of marriage"), ("June", "the dandelions, by his account")], hi=1)
    dandelions("c19_dand.png")
    lines_card("c20_estate.png", "THE VELINEWYDD SALE", ["Armstrong acted for the seller · completion due February 1920", "deposits held by Armstrong: about £500", "Martin marries Constance Davies · 14 June 1921"])
    doc("c21_martin.png", "MARTIN TO ARMSTRONG · 29 SEPTEMBER 1921", [("", "unless completion takes place on or before 20th of October")], TY, hi=("20th of October",))
    timeline("c21_time.png", "OCTOBER 1921", [("20 Oct", "contracts rescinded"), ("21 Oct", "first invitation to tea"), ("26 Oct", "the tea at Mayfield")], hi=1)
    contested("c22_choc.png", "A box of chocolates", "not before the jury: the grand jury threw out that charge", "insufficient evidence to connect the prisoner · " + NBT)
    tea_plan("c23_plan.png")
    quote("q23_fingers.png", "Excuse my fingers.", "Armstrong, handing a scone, as Oswald Martin recalled in evidence")
    tags("c24_split.png", [("MARTIN", "a scone handed in the fingers"), ("ARMSTRONG", "'some scone on a plate… I also took some'")], "TWO ACCOUNTS · NEVER ANALYSED")
    timeline("c25_night.png", "26 OCTOBER 1921 · MARTIN", [("6.45 pm", "home"), ("7.30", "dinner"), ("9.10", "first sick"), ("night", "through the night")], hi=2)
    lines_card("c26_calls.png", "THURSDAY 27 OCTOBER", ["9.45 · Armstrong calls at Martin's office", "10.45 · again", "11.45 · again"], "Allan Preen, Martin's clerk, in evidence")
    doc("c27_sample.png", "THE SAMPLE", [("Sunday 30 October", "sample taken by Dr Hincks"), ("Monday 31 October", "sealed at Davies's shop · posted to the Clinical Research Association, London")], TY)
    big("c28_grain.png", "THE RESULT", [("1/33 grain of arsenic", ACCENT)], "'The whole thing depends upon that.' — Dr Hincks, cross-examined")
    tags("c29_analysis.png", [("WEBSTER", "'a good deal more than a trace'"), ("DEFENCE", "the bottle, the medicines, the analysis")], "ANALYSIS · OUR READING")
    lines_card("c30_wait.png", "NOVEMBER 1921", ["specimens kept under lock and key, London", "sent on Dr Hincks's telegram to John Webster", "Carmarthen, 1920: another solicitor tried for poisoning his wife · acquitted"])
    quote("q31_cruel.png", "It may seem a curious thing to say, but you will have another attack soon.", "Armstrong, as recalled by Oswald Martin in evidence ('a cruel thing' in one version)")
    street("m32_tea.png", "NOVEMBER–DECEMBER 1921", "Armstrong's office", "Martin's office", dots=30)
    quote("q32_wait.png", "Are you coming over to tea, which has been waiting for you for over half an hour?", "Armstrong to Martin, as recalled in evidence")
    tags("c33_tea.png", [("MARTIN", "brings his own tea to the office"), ("ARMSTRONG", "begins taking tea at his office")], "DECEMBER 1921")
    doc("c33_scones.png", "IN EVIDENCE · UNA BAKER, ARMSTRONG'S CLERK", [("Q.", "What did he tell you to get?"), ("A.", "Buttered scones.")], TY, hi=("Buttered scones",))
    big("c34_arrest.png", "SATURDAY 31 DECEMBER 1921", [("about 10 a.m.", INK), ("Broad Street, Hay", ACCENT)])
    doc("c34_stmt.png", "STATEMENT OF H. R. ARMSTRONG · 31 DECEMBER 1921", [("", "This arsenic I speak of is the only poison in my possession anywhere")], TY, hi=("only poison",))
    doc("c35_charge.png", "THE CHARGE", [("", "attempting to murder Oswald Norman Martin by administering arsenic · 26 October 1921"), ("reply", "'I am quite innocent.'")], TY)
    big("c36_exh.png", "MONDAY 2 JANUARY 1922", [("Cusop churchyard", INK), ("Dr Bernard Spilsbury · Dr Hincks", ACCENT)])
    pocket_packet("c37_packet.png")
    bars("c38_bars.png")
    timeline("c39_when.png", "WHAT THE BODY SHOWED · CROWN EXPERTS", [("Aug 1920", "consistent with arsenic"), ("Feb 1921", "repeated large doses"), ("last 24 h", "a final dose")], hi=2)
    big("c39_tonic.png", "THE BARNWOOD TONIC", [("4–5 grains over 31 days", INK), ("gone long before", ACCENT)])
    scoreboard("c40_score1.png", [("THE LIVING MAN", "1/33 grain · four days after"), ("THE BODY", "about 3¼ grains · ten months after")])
    quote("q40_innocent.png", "I am absolutely innocent.", "Armstrong, charged with his wife's murder · 19 January 1922")
    big("c41_court.png", "SHIRE HALL, HEREFORD", [("Monday 3 April 1922", INK), ("Mr Justice Darling", ACCENT)])
    quote("q42_cb.png", "Surely it is going a very long way…", "Curtis-Bennett, legal argument with the jury absent")
    quote("q43_appeal.png", "If he was wrong there was the Court of Appeal, which could set him right.", "Darling, as reported, 3 April 1922")
    tags("c44_cols.png", [("DEFENCE", "she took the arsenic herself"), ("CROWN", "in her last days she could not lift a cup")], "'Absolutely impossible.' — Dr Hincks")
    bureau("c45_bureau.png")
    doc("c45_qa.png", "IN EVIDENCE · CHIEF INSPECTOR CRUTCHETT", [("Q.", "Would it surprise you to know… that arsenic… at the back of that little drawer?"), ("A.", "It would surprise me.")], TY)
    packets("c46_packets.png")
    doc("c47_qa.png", "CROSS-EXAMINATION · THE ATTORNEY-GENERAL", [("Q.", "why… separate packets for each dandelion…?"), ("A.", "Well, it was more convenient"), ("Q.", "you might have dipped your penknife into the packet…?"), ("A.", "I might have done that; it did not occur to me.")], TY)
    doc("c48_qa.png", "FROM THE BENCH · MR JUSTICE DARLING", [("Q.", "How can you account for having forgotten all that arsenic—the only white arsenic you ever had?"), ("A.", "I cannot account for it.")], TY, hi=("cannot account",))
    doc("c49_qa.png", "FROM THE BENCH · MR JUSTICE DARLING", [("Q.", "Why make up twenty little packets, each a fatal dose for a human being, and put them in your pocket?"), ("A.", "At the time it seemed to me the most convenient way of doing it. I cannot give any other explanation.")], TY, hi=("fatal dose",))
    timeline("c50_chain.png", "ANALYSIS · OUR READING", [("Jan 1921", "¼ lb white arsenic bought"), ("June", "packets, by his account"), ("Dec", "one packet in his pocket")], hi=2)
    quote("q51_sum.png", "…then that is out of the case as absolutely as if the name had never been mentioned.", "Darling, summing up, on the Martin evidence")
    big("c52_verdict.png", "THURSDAY 13 APRIL 1922", [("jury out 5.08 pm · back 5.56 pm", INK), ("Anything to say? — 'Nothing.'", ACCENT)])
    doc("c53_appeal.png", "COURT OF CRIMINAL APPEAL · MAY 1922", [("", "amply sufficient to justify the verdict of the jury, even though nothing relating to Martin were taken into consideration")], TY, hi=("amply sufficient",))
    big("c53_end.png", "GLOUCESTER PRISON", [("31 May 1922", INK)])
    scoreboard("c54_score2.png", [("THE LIVING MAN", "opened the file"), ("THE BODY", "proved the poison"), ("THE PACKET", "joined them")])
    lines_card("c55_later.png", "AFTERWARDS", ["1995 · Martin Beales, Dead Not Buried · argued innocence", "2019 · a television review by a judge · not a court", "the conviction stands"], tag="CONTESTED")
    big("c56_kath.png", "KATHARINE MARY ARMSTRONG", [("died 22 February 1921", INK), ("'everything to live for'", ACCENT)])
    street("m57_dusk.png", "BROAD STREET · HAY", "Armstrong's office", "Martin's office", dusk=True)
    C.title(P("t57_end.png"), "PRECINCT ARCHIVE", "The Hay file goes back on the shelf")


if __name__ == "__main__":
    build()
    print(len(os.listdir(OUT)), "cards")
