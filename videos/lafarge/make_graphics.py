"""Cards, scoreboards, timelines, maps and the Marsh diagram for the Marie Lafarge video (our own graphics).

    python3 videos/lafarge/make_graphics.py

Writes videos/lafarge/assets/cards/*.png (1920x1080). Facts from research.md; maps schematic.
"""
from gfx_extra import *

# the five analyses, in the order the video reveals them
SB = [("Brive · January 1840", "his stomach · older methods", "ARSENIC (challenged)"),
      ("Tulle · Dubois & Dupuytren", "his stomach · Marsh test", "NONE"),
      ("Tulle · after exhumation", "his remains · Marsh test", "NONE"),
      ("Tulle · the same chemists", "the food kept from his sickroom", "ARSENIC"),
      ("Mathieu Orfila · from Paris", "his remains · Marsh test", "ARSENIC")]


def scoreboard(name, rows, hi=None, foot="", head="CHARLES LAFARGE · ARSENIC?"):
    img, d = canvas()
    label(d, head, 90)
    y = 260
    for i in rows:
        who, what, res = SB[i]
        col = ACCENT if res.startswith("ARSENIC") else INK
        dim = (i != hi) and hi is not None
        c1 = DIM if dim else INK
        d.text((180, y), who, font=font(MONO_B, 40), fill=c1)
        d.text((180, y + 56), what, font=font(SERIF_I, 38), fill=DIM)
        f = font(MONO_B, 54)
        w = d.textlength(res, font=f)
        d.text((1740 - w, y + 14), res, font=f, fill=(DIM if dim else col))
        if i == hi:
            d.line((1740 - w, y + 84, 1740, y + 84), fill=ACCENT, width=5)
        d.line((180, y + 118, 1740, y + 118), fill=(60, 56, 50), width=2)
        y += 140
    if foot:
        centered(d, 990, foot, font(SERIF_I, 34), DIM)
    save(img, name)


SRCN = "as reported · accounts differ in detail"

# cold open
scoreboard("s01.png", [1, 2], hi=2)
scoreboard("s02.png", [1, 2, 3, 4], hi=4)
big("c04_marsh.png", "JAMES MARSH · WOOLWICH", [("a test for arsenic", INK), ("1836", ACCENT)], "four years before the trial")
lines_card("c05_file.png", "THIS FILE", ["why the same test gave two answers", "who was trusted to read it", "what it could never tell a jury"])
# background
big("c06_born.png", "MARIE CAPPELLE", [("born Paris", INK), ("15 January 1816", ACCENT)])
lines_card("c07_aunt.png", "AFTER HER PARENTS DIED", ["taken in by an aunt", "an uncle by marriage at the Bank of France", "schooled among the daughters of the rich"], SRCN)
big("c08_dowry.png", "1839", [("dowry: 90,000 francs", INK), ("unmarried at 23", INK), ("a marriage broker", ACCENT)])
big("c09_charles.png", "CHARLES POUCH-LAFARGE", [("aged 28 · the Corrèze", INK), ("presented as a wealthy ironmaster", ACCENT)], "no portrait of him in the sources used here")
france("m10_france.png", show=("Paris", "Limoges", "Le Glandier"), route=("Paris", "Limoges", "Le Glandier"), title="PARIS TO THE CORRÈZE · 1839")
timeline("c11_wed.png", "1839", [("the opera", "a 'chance' meeting"), ("4 days later", "engaged"), ("10 Aug", "married")], hi=2)
tags("c13_wills.png", [("HER WILL", "everything to him"), ("HIS WILL", "everything to her"), ("HIS SECOND WILL", "the estate to his mother")], "DECEMBER 1839")
lines_card("c14_parcel.png", "A PARCEL TO PARIS", ["a portrait", "letters", "a cake"], "accounts differ about the box, and about who packed it")
timeline("c15_ill.png", "WINTER 1839-1840", [("Dec 1839", "ill in Paris"), ("early Jan", "back at Le Glandier"), ("14 Jan", "dies")], hi=2)
doc("c16_rx.png", "A PRESCRIPTION · AS REPORTED", [("for", "Marie Lafarge"), ("item", "arsenic"), ("purpose", "for the rats")], "Dr Bardon · " + SRCN, hi=("for the rats",))
tags("c17_two.png", [("EMMA PONTIER", "a young cousin"), ("ANNA BRUN", "staying with the family")], "IN THE SICKROOM")
lines_card("c19_cups.png", "PUT ASIDE BY ANNA BRUN", ["the eggnog", "a bowl of soup", "sugar water"], "Anna Brun's account, as reported")
timeline("c20_jan.png", "JANUARY 1840", [("12 Jan", "family told"), ("13 Jan", "poison suspected"), ("14 Jan", "Charles dies")], hi=2)
contested("c21_will.png", "The will", "the one she believed in had been superseded", "as reported")
france("m22_brive.png", show=("Le Glandier", "Tulle", "Brive"), inset=True, title="15 JANUARY 1840 · THE MAGISTRATE FROM BRIVE")
big("c23_paste.png", "THE RAT PASTE · ANALYSED", [("flour · water · soda", INK), ("NO ARSENIC", ACCENT)], SRCN)
scoreboard("s24.png", [0], hi=0, foot="the older methods were challenged by the defence")
big("c25_arrest.png", "BRIVE · 1840", [("Marie Lafarge", INK), ("arrested", ACCENT)], "defence: Paillet, with the young Charles Lachaud")
big("c26_diamonds.png", "A SECOND CHARGE", [("the diamonds of the Vicomtesse de Léautaud", INK), ("missing since 1839", ACCENT)], SRCN)
big("c27_theft.png", "1840 · THE THEFT CASE", [("convicted", INK), ("two years", ACCENT)], "place and date vary between accounts")
big("c28_tulle.png", "COUR D'ASSISES · TULLE", [("3 September 1840", INK), ("the trial opens", ACCENT)])
big("c29_orfila.png", "MATHIEU ORFILA", [("dean of the Paris Faculty of Medicine", INK), ("the authority on poisons", ACCENT)])
quote("c30_orfila.png", "Done so poorly that they proved nothing.", "Orfila's opinion of the Brive tests · paraphrase, as reported")
scoreboard("s31.png", [0, 1], hi=1)
scoreboard("s32.png", [0, 1, 2], hi=2, foot="the body was exhumed")
marsh("d33_flask.png", 1, "THE MARSH TEST · 1 · THE FLASK (OURS)")
marsh("d34_gas.png", 2, "THE MARSH TEST · 2 · THE GAS (OURS)")
marsh("d35_mirror.png", 3, "THE MARSH TEST · 3 · THE MIRROR (OURS)")
tags("c36_needs.png", [("WHAT IT NEEDS", "clean zinc · clean acid"), ("WHAT GOES WRONG", "a false stain · a lost trace")], "ONLY AS CLEAN AS ITS MATERIALS")
scoreboard("s37.png", [0, 1, 2, 3], hi=3, foot="the eggnog alone 'enough to poison ten people', as reported")
tags("c38_split.png", [("THE BODY", "NONE"), ("THE FOOD", "ARSENIC")], "TULLE · SEPTEMBER 1840")
big("c39_paris.png", "SEPTEMBER 1840", [("from Paris to Tulle", INK), ("Orfila arrives", ACCENT)])
scoreboard("s41.png", [0, 1, 2, 3, 4], hi=4, foot="the quantity: very small · later accounts: a fraction of a milligram")
quote("c42_testing.png", "The test was not at fault. The testing was.", "the substance of Orfila's evidence · paraphrase, as reported")
lines_card("c43_shows.png", "WHAT THE TEST SHOWED", ["arsenic was in the body: yes", "how it got there: no", "when, or by whose hand: no"], "our reading, not a verdict", tag="ANALYSIS")
timeline("c44_normal.png", "'NORMAL ARSENIC'?", [("1839", "traces reported in healthy bodies"), ("1840", "Tulle"), ("1841", "Academy: experimental error")], hi=1)
quote("c45_bertomeu.png", "The more sensitive the test, the more the result depended on trusting the man who ran it.", "after José Ramón Bertomeu-Sánchez, historian of science · paraphrase")
big("c46_raspail.png", "FRANÇOIS-VINCENT RASPAIL", [("for the defence", INK), ("arrived after the verdict", ACCENT)], "the timing as reported")
big("c47_lachaud.png", "CLOSING SPEECHES · TULLE", [("Charles Lachaud", INK), ("pleads for her", ACCENT)], "before Raspail could arrive")
big("c48_verdict.png", "19 SEPTEMBER 1840", [("GUILTY", ACCENT), ("hard labour for life", INK)], "extenuating circumstances, by the usual account")
lines_card("c49_against.png", "AGAINST HER", ["arsenic bought, for the rats", "rat paste with no arsenic in it", "arsenic in her box", "powder seen in his drink", "arsenic in the food and in the body"], tag="ANALYSIS")
lines_card("c50_for.png", "FOR HER", ["a family that disliked her", "a witness who disliked her", "the box and the cake never explained", "rats in a ruined house", "a test still argued over"], tag="ANALYSIS")
tags("c51_two.png", [("THE CHEMISTRY", "arsenic in the body"), ("EVERYTHING ELSE", "who gave it")], "ANALYSIS · OUR READING")
tags("c52_split.png", [("THE VERDICT", "stands"), ("THE DOUBTERS", "George Sand · Raspail · later writers")], "WHAT HISTORIANS DISAGREE ABOUT")
big("c53_commuted.png", "KING LOUIS-PHILIPPE", [("commuted", INK), ("life imprisonment · Montpellier", ACCENT)])
lines_card("c54_salons.png", "AFTER TULLE · THE MARSH TEST", ["in lecture halls", "in fashionable salons", "in plays that restaged the case"])
timeline("c55_time.png", "THE TEST AND THE COURTS", [("1836", "Marsh's test"), ("1840", "Tulle"), ("1841", "'normal arsenic' dismissed"), ("after", "experts disputed in court")], hi=1)
big("c56_end.png", "1852", [("released in June", INK), ("died 7 November · aged 36", ACCENT)], "Ussat-les-Bains, in the Pyrenees")
scoreboard("s58.png", [0, 1, 2, 3, 4], foot="two answers · one test · one verdict")
contested("c18_powder.png", "A white powder", "Anna Brun's account · Marie said: orange-blossom sugar", "as reported")
print("done")
