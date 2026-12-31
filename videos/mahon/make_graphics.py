"""Cards, schematic maps and diagrams for the Mahon (the Crumbles, 1924) video (our own graphics).

    python3 videos/mahon/make_graphics.py

Writes videos/mahon/assets/cards/*.png (1920x1080). Words from research.md (The Trial of Patrick
Mahon, ed. Edgar Wallace, Famous Trials series, 1928). Maps and diagrams are schematic.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gfx_lib as G
from gfx_lib import *

G.SRC = "Source: The Trial of Patrick Mahon (ed. Edgar Wallace, 1928)"
TR = "The Trial of Patrick Mahon (1928)"
TY = "our typed transcription · " + TR


def opening(name):
    img, d = canvas()
    y = 300
    for t in ("No body.", "No name.", "No crime reported."):
        centered(d, y, t, font(MONO_B, 80), INK); y += 120
    centered(d, y + 30, "Scotland Yard · Friday 2 May 1924", font(SERIF_I, 44), DIM)
    centered(d, y + 140, "Only a bag.", font(MONO_B, 80), ACCENT)
    save(img, name)


def coast(name):
    img, d = canvas()
    label(d, "EAST SUSSEX · THE CRUMBLES", 80)
    sea = (40, 60, 75)
    d.polygon([(0, 760), (300, 720), (560, 690), (820, 700), (1100, 640), (1400, 560), (1700, 470), (1920, 420), (1920, 1080), (0, 1080)], fill=sea)
    d.text((900, 900), "English Channel", font=font(SERIF_I, 46), fill=(120, 150, 170))
    for (x, y, t, c) in ((420, 640, "Eastbourne", INK), (800, 690, "the Crumbles (shingle)", DIM), (1080, 630, "Officer's House", ACCENT),
                         (1420, 470, "Pevensey Bay", INK), (1330, 330, "Pevensey · Westham", INK)):
        d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=c)
        d.text((x + 24, y - 64) if t != "the Crumbles (shingle)" else (x - 120, y + 30), t, font=font(SERIF_B, 46), fill=c)
    centered(d, 1010, "schematic · positions approximate", font(SERIF_I, 30), DIM)
    save(img, name)


def scales(name, right=(), head="HIS ACCOUNT · THE EVIDENCE"):
    img, d = canvas()
    label(d, head, 90)
    d.line((960, 240, 960, 860), fill=CREAM, width=8)
    d.polygon([(880, 880), (1040, 880), (960, 830)], fill=CREAM)
    tilt = 40 if right else 0
    d.line((560, 300 + tilt, 1360, 300 - tilt), fill=CREAM, width=8)
    for (cx, cy, t) in ((560, 300 + tilt, "his account"), (1360, 300 - tilt, "the evidence")):
        d.line((cx - 150, cy + 220, cx, cy), fill=DIM, width=3)
        d.line((cx + 150, cy + 220, cx, cy), fill=DIM, width=3)
        d.chord((cx - 190, cy + 160, cx + 190, cy + 300), 0, 180, fill=(50, 45, 38), outline=CREAM, width=4)
        w = d.textlength(t, font=font(SERIF_I, 46)); d.text((cx - w / 2, cy + 320), t, font=font(SERIF_I, 46), fill=INK)
    y = 720 - tilt
    for r in right:
        w = d.textlength(r, font=font(MONO_B, 36)); d.text((1360 - w / 2, y), r, font=font(MONO_B, 36), fill=ACCENT); y += 50
    save(img, name)


def cauldron(name, labels=(), bent=False, foot="diagram (ours) · from the evidence"):
    img, d = canvas()
    label(d, "THE COAL CAULDRON", 90, DIM)
    cx, cy = 760, 520
    d.ellipse((cx - 230, cy - 60, cx + 230, cy + 60), outline=CREAM, width=6)
    d.arc((cx - 230, cy - 180, cx + 230, cy + 260), 0, 180, fill=CREAM, width=6)
    d.line((cx - 230, cy, cx - 230, cy + 40), fill=CREAM, width=6); d.line((cx + 230, cy, cx + 230, cy + 40), fill=CREAM, width=6)
    for i, x in enumerate((cx - 160, cx, cx + 160)):
        if bent and i == 2:
            d.line((x, cy + 230, x + 40, cy + 330), fill=ACCENT, width=6); d.line((x + 40, cy + 330, x + 120, cy + 380), fill=ACCENT, width=6)
        else:
            d.line((x, cy + 230, x, cy + 400), fill=CREAM, width=6)
    y = 300
    for t in labels:
        d.text((1150, y), t, font=font(SERIF_B, 50), fill=INK); y += 110
    centered(d, 1010, foot, font(SERIF_I, 30), DIM)
    save(img, name)


def knives(name):
    img, d = canvas()
    label(d, "TWO KNIVES", 90, DIM)
    for (y, t, s) in ((330, "Exhibit 104 · the bungalow's carving knife", "\"a very blunt knife\""),
                      (650, "the cook's knife from Staines, Victoria Street", "bought 12 April · found in the Waterloo bag")):
        d.rectangle((300, y + 40, 620, y + 90), fill=(90, 70, 50))
        d.polygon([(620, y + 40), (1100, y + 50), (1140, y + 65), (1100, y + 90), (620, y + 90)], outline=CREAM, width=4)
        d.text((300, y - 60), t, font=font(SERIF_B, 48), fill=INK)
        d.text((300, y + 120), s, font=font(SERIF_I, 42), fill=ACCENT)
    centered(d, 1010, "diagram (ours) · " + TR, font(SERIF_I, 30), DIM)
    save(img, name)


def build():
    opening("c01_open.png")
    doc("c02_bag.png", "EXHIBIT 22 · GLADSTONE BAG", [("Waterloo cloakroom", "left 28 April 1924 · locked"), ("contents", "women's clothing, torn · blood-stained · Sanitas · a cook's knife · racquet case 'E.B.K.'")], TY, hi=("blood-stained",))
    quote("q03_dogs.png", "I am fond of dogs, I must have carried meat for the dogs in it.", "Patrick Mahon to Chief Inspector Savage, 2 May 1924 (trial evidence)")
    timeline("c04_silence.png", "CANNON ROW · 2 MAY 1924", [("15 min", "silence"), ("30 min", "silence"), ("15 min", "silence"), ("then", "a statement")], hi=3)
    quote("q04_truth.png", "I suppose you know everything. I will tell you the truth.", "Patrick Mahon, 2 May 1924 (trial evidence)")
    coast("m05_coast.png")
    scales("c05_scales.png")
    lines_card("c06_mahon.png", "PATRICK HERBERT MAHON", ["sales manager · Consols Automatic Aerators Ltd, Sunbury", "married in 1910 · lived in Richmond, Surrey", "his wife: secretary of the same company"])
    doc("c07_kaye.png", "EMILY BEILBY KAYE", [("born", "26 November 1885"), ("work", "typist · clerk · secretary"), ("lived", "Green Cross Club, Guilford Street, London")], "evidence of her sister, Mrs Elizabeth Harrison · " + TR)
    tags("c08_placid.png", [("ADA SMITH", "club secretary: 'placid'"), ("EDITH WARREN", "friend: 'placid'"), ("MRS HARRISON", "sister: 'placid'")], "HER FRIENDS, IN EVIDENCE")
    timeline("c09_money.png", "HER SAVINGS · 1924", [("Jan", "invested: rather over £600"), ("Feb–Apr", "securities sold"), ("4 × £100", "notes drawn"), ("April", "£70 left in the bank")], hi=2)
    tags("c10_money.png", [("MAHON", "speculation in francs · 'fifty-fifty'"), ("THE CROWN", "her savings · cashed under false names"), ("HE AGREED", "he 'did not sign my own name'")], "ANALYSIS · TWO ACCOUNTS OF THE MONEY")
    doc("c11_hotel.png", "SOUTH WESTERN HOTEL, SOUTHAMPTON · 27 MARCH 1924", [("register", "\"Mr. and Mrs. P. H. Mahon, of Richmond, Surrey\""), ("bought", "a diamond and sapphire ring · £12 10s")], TY, hi=("Mr. and Mrs.",))
    quote("q12_cape.png", "a good post in South Africa—Cape Town", "what Emily Kaye told her friends of 'Pat', as recalled in evidence")
    doc("c13_let.png", "OFFICER'S HOUSE, THE CRUMBLES", [("tenant", "\"Waller\""), ("rent", "three and a half guineas a week"), ("term", "11 April to 6 June 1924")], TY, hi=("Waller",))
    quote("q14_love.png", "…where she would convince me with her love that I could be perfectly happy with her.", "Mahon's statement, 5 May 1924 — his account, tested by no other witness")
    doc("c15_invoice.png", "STAINES KITCHEN EQUIPMENT CO. · VICTORIA STREET", [("duplicate invoice", "12 April 1924 · after 1 p.m."), ("goods", "a cook's knife · a saw")], TY, hi=("12 April 1924",))
    timeline("c16_days.png", "APRIL 1924 · THE BUNGALOW", [("Sat 12", "they arrive"), ("Sun 13", ""), ("Mon 14", ""), ("Tue 15", "")], hi=0)
    letter("c17_letter.png", "KENILWORTH COURT HOTEL, EASTBOURNE · MONDAY", "Pat arrived intact, but his arm in a sling … He particularly wants to get to Paris for Easter … Gay old Paris. Yours ever, Peter.", "Emily Kaye's last letter, read at the trial · " + TY, hi=("Gay old Paris.",))
    doc("c18_post.png", "THE ENVELOPE", [("postmark", "London S.W.1 · April 16th · 10.15 p.m."), ("posted by", "Patrick Mahon")], TY, hi=("April 16th",))
    timeline("c19_15th.png", "TUESDAY 15 APRIL 1924", [("day", "to London by train"), ("afternoon", "Passport Office? not visited"), ("evening", "back to the bungalow"), ("night", "her death · his corrected date")], hi=3)
    doc("c20_telegram.png", "TELEGRAM · TO ETHEL DUNCAN", [("text", "\"Charing Cross 7 to-morrow sure Pat.\""), ("received", "Tuesday 15 April · between 4 and 5 p.m.")], "ANALYSIS · sent hours before the death · " + TY, hi=("to-morrow",))
    cauldron("c22_cauldron.png", ["his account: a fall", "against the cauldron"])
    quote("q23_phone.png", "There was a telephone in the house; there was a neighbour… There is no call by the Prisoner for assistance.", "Mr Justice Avory, summing up, 19 July 1924")
    lines_card("c24_cal.png", "AFTER 15 APRIL", ["16 Apr · London: dines with Ethel Duncan", "18–21 Apr · Ethel Duncan stays at the bungalow", "19 Apr · Plumpton races", "28 Apr · the bag left at Waterloo"], "one bedroom kept locked")
    doc("c25_lee.png", "TELEGRAM · PLUMPTON, 19 APRIL", [("to", "Waller, Officer's House, Pevensey, Eastbourne"), ("text", "\"Important see you on Tuesday morning, nine, Cheapside. Lee.\""), ("sent by", "Mahon, to himself")], TY, hi=("Lee.",))
    lines_card("c26_versions.png", "HOW THE BAG WAS FOUND", ["1928 introduction: 'By some means she gained possession of the cloak-room ticket' · a friend 'formerly connected… with the railway police'", "later accounts: a former detective inspector, John Beard · the ticket in a suit pocket"], "never examined at the trial", tag="CONTESTED")
    quote("q27_avory.png", "We cannot have that. We really must keep somewhere within the rules of evidence.", "Mr Justice Avory, at the trial — the jury never heard how the bag was found")
    timeline("c28_savage.png", "SAVAGE · MAY 1924", [("1 May", "opens the bag from the ends"), ("watch", "the cloakroom watched"), ("2 May", "arrest"), ("3 May", "2.30 a.m. statement signed")], hi=0)
    letter("c29_stmt.png", "STATEMENT OF P. H. MAHON · 2 MAY 1924", "I came up to London on the morning of the 17th April … taking with me a knife which I bought in a shop in Town in Victoria Street, I believe it was a Staines shop. I also bought at the same shop a small saw.", TY, hi=("17th April",))
    lines_card("c31_scene.png", "THE SCENE · MAY 1924", ["sitting-room, 3 May: 'Not a complete examination.'", "the cauldron in court: a newspaper inside dated 'The 23rd May'", "Savage: 'Can you explain…?' — 'No.'"], "ANALYSIS · our inference: the scene was not sealed", tag="ANALYSIS")
    lines_card("c32_court.png", "LEWES ASSIZES · JULY 1924", ["the judge: Mr Justice Avory", "for the Crown: Sir Henry Curtis Bennett KC", "for the defence: J. D. Cassels KC"])
    tags("c33_charge.png", [("MURDER", "killing with malice"), ("MANSLAUGHTER", "killing without malice"), ("NOT GUILTY", "only if self-defence")], "THE CHARGE TO THE JURY · 19 JULY 1924")
    cauldron("c34_cauldron.png", ["\"Quite light\"", "legs \"thin and hollow\"", "\"quite easy\" to bend", "blood: \"two tiny spots\""], bent=True)
    doc("c35_door.png", "THE DOOR · IN EVIDENCE", [("Q.", "any mark … consistent with an axe?"), ("A.", "No."), ("found", "two places where paint had been knocked off")], TY)
    big("c36_spils.png", "THE PATHOLOGIST", [("Sir Bernard Spilsbury", INK), ("Honorary Pathologist to the Home Office", ACCENT)])
    quote("q37_preg.png", "…she was pregnant… and in the early stage of pregnancy.", "Sir Bernard Spilsbury, in evidence, July 1924 — whether she knew was argued at the appeal")
    quote("q38_crumple.png", "…a sufficiently severe blow to produce such injury would have crumpled up the cauldron.", "Sir Bernard Spilsbury, in evidence")
    tags("c39_read.png", [("RULED OUT", "a fatal fall on this cauldron · a hidden natural cause"), ("NOT RULED OUT", "strangulation"), ("IN COURT", "'You can only go upon speculation?—Yes.'")], "ANALYSIS · OUR READING")
    knives("c40_knives.png")
    quote("q41_never.png", "Did you desire the death of Miss Kaye?—Never at any time.", "Patrick Mahon, in evidence, July 1924")
    lines_card("c42_route.png", "VICTORIA STREET · 12 APRIL, BY HIS ACCOUNT", ["an outfitter: handkerchiefs, a shirt", "across the road: Staines — \"We are closed.\"", "\"That will do as a carving knife.\"", "the saw: for \"fixing on the lock\""])
    quote("q43_remember.png", "When did you remember that you bought that knife and saw upon the 12th April?—Not until my statement was read in Hailsham Police Court.", "cross-examination of Patrick Mahon")
    quote("q44_futile.png", "It is all so futile, when you come to think of it.", "Patrick Mahon, in evidence")
    quote("q44_avory.png", "He never corrected the statement which he had made on the 2nd May until he came here into the witness-box.", "Mr Justice Avory, summing up")
    tags("c45_interp.png", [("THE PURCHASE", "a knife and a saw · ordinary kitchen goods"), ("THE MOVED DATE", "12 April → '17th April', twice"), ("THE QUESTION", "which one carried the weight?")], "ANALYSIS · THIS IS INTERPRETATION")
    quote("q46_skull.png", "…why take this meticulous care to destroy every fragment of the skull…?", "Mr Justice Avory, summing up")
    tags("c46_placid.png", [("HER FRIENDS", "'placid'"), ("HIS ACCOUNT", "'beginning to get the better of me'"), ("HER HEIGHT", "5 ft 7 in")], "TWO PICTURES OF EMILY KAYE")
    lines_card("c47_storm.png", "EDITOR VERSUS TRANSCRIPT", ["1928 introduction: thunder during his evidence; he 'shrank into a corner of the dock'", "the transcript: no record of it"], tag="ANALYSIS")
    timeline("c48_jury.png", "SATURDAY 19 JULY 1924", [("12.07", "jury out"), ("12.52", "jury back"), ("verdict", "guilty of wilful murder")], hi=2)
    quote("q48_guilty.png", "Guilty of wilful murder.", "the foreman of the jury, 19 July 1924")
    quote("q49_designed.png", "There can be no question that you deliberately designed the death of this woman.", "Mr Justice Avory, passing sentence — Mahon: 'I did not.'")
    doc("c50_appeal.png", "COURT OF CRIMINAL APPEAL · 19 AUGUST 1924", [("grounds", "accident not put to the jury · knife evidence · women excluded from the jury · she knew she was pregnant"), ("result", "\"The appeal is dismissed.\"")], TY, hi=("dismissed",))
    big("c51_end.png", "WANDSWORTH PRISON", [("3 September 1924", INK)], "a confession (1928 introduction)? innocence to the end (later accounts)? · contested")
    contested("c52_bag.png", "The \"murder bag\"", "widely described as a result of this case", "source: later accounts (Savage) · not in the trial record")
    scales("c53_scales.png", ["the cauldron", "the door", "the blunt knife", "the telegram", "the invoice · 12 April"], "ANALYSIS · WHAT DECIDED IT")
    big("c56_closed.png", "CASE FILE", [("The Crumbles, 1924", INK), ("CLOSED", ACCENT)], "Precinct Archive")


if __name__ == "__main__":
    build()
    print("ok", len(os.listdir(G.OUT)))
