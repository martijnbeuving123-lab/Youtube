"""Cards and schematic maps for the Thompson & Bywaters video (our own graphics).

    python3 videos/thompson-bywaters/make_graphics.py

Writes videos/thompson-bywaters/assets/cards/*.png (1920x1080). Words and figures from research.md
(Trial of Frederick Bywaters and Edith Thompson, NBT 1923). Maps schematic.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gfx_map import *
import cards as C

NBT = "Trial of Bywaters and Thompson (NBT, 1923)"
TY = "our typed transcription · " + NBT

big("c01_open.png", "THE CROWN'S CASE", [("held the knife: NOT ALLEGED", INK), ("Edith Thompson · hanged · 9 January 1923", ACCENT)], "why?", ACCENT)
lines_card("c02_who.png", "ILFORD · 1922", ["Edith Thompson · 28 · book-keeper and manageress, Aldersgate Street", "Frederick Bywaters · 20 · laundry steward, SS Morea", "Percy Thompson · 32 · shipping clerk"])
doc("c03_letters.png", "THE LETTERS", [("found by police", "62 letters and telegrams"), ("put in at the trial", "32"), ("one line", "'I used the \"light bulb\" three times'")], "our summary · " + NBT, hi=("32",))
doc("c04_score.png", "THE LETTERS SAID · THE BODY SHOWED", [("glass", "no glass"), ("poison", "no sign of poisoning")], "Spilsbury's post-mortem, 3 November 1922 · " + NBT, hi=("no glass", "no sign of poisoning"))
map_card("m05_ilford.png", ["Ilford", "City of London", "Tilbury", "Holloway"], title="ILFORD · 3–4 OCTOBER 1922", hi="Ilford", places={"Ilford": (0.070, 51.559)})
C.title(P("t05_title.png"), "PRECINCT ARCHIVE", "Case file: Ilford, 1922 · the letters and the body")
big("c06_percy.png", "PERCY THOMPSON", [("32 · shipping clerk", INK), ("London Scottish, 1916", ACCENT)], "the man who died on Belgrave Road")
big("c07_house.png", "41 KENSINGTON GARDENS, ILFORD", [("bought July 1920", INK)])
lines_card("c08_route.png", "FROM THE STATION", ["Ilford station → York Road → Belgrave Road", "De Vere Gardens · Endsleigh Gardens · Kensington Gardens", "Dr Maudsley · corner of Courtland Avenue"], "schematic · after PC Taylor's plan")
big("c09_morea.png", "SS MOREA · P&O", [("Frederick Bywaters", INK), ("laundry steward · writer", ACCENT)], "Shanklin, Isle of Wight · June 1921")
timeline("c10_time.png", "1921", [("June", "holiday · lodger at No. 41"), ("August", "quarrel · he leaves"), ("9 Sept", "sails in the Morea"), ("after", "the letters begin")], hi=3)
big("c11_cuttings.png", "ENCLOSED WITH THE LETTERS", [("about 50 press cuttings", INK), ("e.g. 'The Poisoned Curate'", ACCENT)])
letter("c12_bulb.png", "LETTER · 24 APRIL 1922", "I used the \"light bulb\" three times but the third time—he found a piece—so I have given it up—until you come home.", TY, hi=("light bulb",))
letter("c13_effect.png", "LETTER · 1 MAY 1922", "I used a lot—big pieces too—not powdered—and it has no effect", TY, hi=("it has no effect",))
tags("c14_two.png", [("A RECORD", "of what she did?"), ("A STORY", "told to keep him?")], "'mere melodrama' — Bywaters, in evidence")
timeline("c15_days.png", "SEPTEMBER – OCTOBER 1922", [("Sat 23 Sept", "Morea docks, Tilbury"), ("Mon 25 Sept", "they meet"), ("Mon 2 Oct", "lunch"), ("Tue 3 Oct", "tea at Fuller's")], hi=3)
letter("c16_tearoom.png", "THE LAST LETTER · OCTOBER 1922", "Don't forget what we talked in the Tea Room, I'll still risk and try if you will—we only have 3¾ years left darlingest.", TY, hi=("Tea Room",))
quote("c16b_freedom.png", "What had you discussed in the tearoom? — My freedom.", "Edith Thompson, in evidence")
big("c17_theatre.png", "CRITERION THEATRE, PICCADILLY", [("Tuesday 3 October 1922", INK), ("'an ordinary happy theatre party'", ACCENT)], "John Laxton, her uncle, in evidence")
LOC = {"Ilford station": (0.20, 51.44), "York Road": (0.08, 51.47), "Belgrave Road · the dark part": (-0.02, 51.52), "No. 41 Kensington Gardens": (-0.13, 51.56)}
map_card("m18_road.png", list(LOC), route=list(LOC), places=LOC, regions=False, title="THE WALK HOME · ILFORD", hi="Belgrave Road · the dark part", foot="dark part of the road · about 54 yards from No. 41 (PC Taylor's plan) · schematic")
big("c19_midnight.png", "BELGRAVE ROAD", [("shortly before midnight", INK)])
quote("c20_pittard.png", "Oh, my God! Will you help me; my husband is ill, he is bleeding.", "Edith Thompson, as Dora Pittard recalled it · Old Bailey")
quote("c21_dont.png", "Oh, don't; oh, don't.", "heard by John Webber, 59 De Vere Gardens · 'in a most piteous manner'")
quote("c22_sooner.png", "Why did you not come sooner and save him?", "Edith Thompson to Dr Maudsley · as he recalled it")
quote("c23_why.png", "Why did he do it? I did not want him to do it.", "Ilford police station, 5 October 1922 · as recorded by Inspector Sellars")
letter("c24_statement.png", "STATEMENT OF EDITH THOMPSON · EXHIBIT 4", "The man whom I know as Freddie Bywaters was running away.", TY, hi=("Freddie Bywaters",))
doc("c25_charge.png", "CHARGE", [("wilful murder of", "Percy Thompson"), ("accused", "F. E. F. Bywaters"), ("accused", "E. J. Thompson")], "our summary · " + NBT, hi=("E. J. Thompson",))
quote("c25b_why.png", "Why her? Mrs. Thompson was not aware of my movements.", "Frederick Bywaters, to the police")
lines_card("c26_night.png", "AGAINST EDITH THOMPSON, FOR THE NIGHT ITSELF", ["she was there", "she did not name him at first", "?"], tag="ANALYSIS")
big("c27_court.png", "CENTRAL CRIMINAL COURT · OLD BAILEY", [("Wednesday 6 December 1922", INK), ("Mr Justice Shearman", ACCENT)])
quote("c28_surprise.png", "absolutely consistent with Mrs. Thompson having been taken by surprise", "Curtis-Bennett, discussion on the letters, 6 December 1922")
quote("c29_admit.png", "admissible as evidence of intention and evidence of motive, and I shall admit them", "Mr Justice Shearman · 62 found · 32 put in")
quote("c30_mind.png", "it was her mind that conceived the crime", "the Solicitor-General, opening for the Crown")
big("c31_exhume.png", "3 NOVEMBER 1922 · EXHUMATION", [("post-mortem: Dr Bernard Spilsbury", INK), ("Dr Drought present", ACCENT)])
doc("c32_score.png", "THE LETTERS SAID · THE BODY SHOWED", [("'the light bulb three times'", "no glass, large or powdered"), ("'big pieces too'", "no scars in the intestines"), ("poisons named", "no signs of poisoning")], "our summary of the medical evidence · " + NBT, hi=("no glass, large or powdered",))
big("c33_webster.png", "JOHN WEBSTER · HOME OFFICE ANALYST", [("'a small trace' of morphine", INK), ("aromatic tincture of opium, in the bedroom", ACCENT)], "the Crown: of no significance")
quote("c34_spilsbury.png", "Is the negative result consistent with glass having been administered? — Some time previously, yes.", "Spilsbury, cross-examined · Old Bailey")
doc("c35_asked.png", "WHAT THE JURY WAS ASKED", [("poisoning?", "not charged"), ("incitement · agreement?", "the question")], "our reading", hi=("the question",))
quote("c36_appeal.png", "it really is of comparatively little importance", "Court of Criminal Appeal, Rex v. Thompson, 21 December 1922")
tags("c37_gap.png", [("DID SHE WANT HIM GONE?", "the letters"), ("DID SHE KNOW?", "Belgrave Road")], "THE GAP · our reading")
quote("c38_melodrama.png", "I thought it was mere melodrama.", "Frederick Bywaters, in evidence")
quote("c39_negative.png", "You cannot prove a negative.", "Filson Young, editor, NBT 1923 · the advice not to testify: later account (1937)")
quote("c40_never.png", "Did you at any time use the light bulb? — Never at all.", "Edith Thompson, in evidence")
quote("c42_morals.png", "Thank God, this is not a Court of morals", "Curtis-Bennett, closing speech, 9 December 1922")
tags("c43_dont.png", [("'OH, DON'T'", "horror at a surprise attack · the defence"), ("'OH, DON'T'", "a plea as something foreseen began? · another reading")], "ONE CRY · TWO READINGS")
quote("c44_charge.png", "a common or ordinary charge of a wife and an adulterer murdering the husband", "Mr Justice Shearman, charge to the jury")
quote("c45_disgust.png", "I am certain that you, like any other right-minded persons, will be filled with disgust at such a notion.", "Mr Justice Shearman, charge to the jury")
tags("c46_tone.png", [("THE LAW", "did they agree? did she know?"), ("THE TONE", "'wicked' · 'disgust'")], "our reading")
timeline("c47_jury.png", "MONDAY 11 DECEMBER 1922", [("3.32 pm", "jury out"), ("5.43 pm", "back · guilty"), ("then", "'Edith Thompson is not guilty'")], hi=2)
lines_card("c48_appeal.png", "AFTER THE VERDICT", ["21 December 1922 · Court of Criminal Appeal · both appeals dismissed", "petition for reprieve · 'extensively signed'", "reportedly close to a million signatures"])
big("c49_dawn.png", "TUESDAY 9 JANUARY 1923 · 9 A.M.", [("Pentonville · Frederick Bywaters", INK), ("Holloway · Edith Thompson", ACCENT)], "about half a mile apart")
timeline("c50_graves.png", "WHERE SHE LAY", [("1923", "Holloway, inside the walls"), ("1971", "Brookwood Cemetery, Surrey"), ("22 Nov 2018", "?")], hi=2)
big("c51_2018.png", "CITY OF LONDON CEMETERY · NOVEMBER 2018", [("buried beside her parents", INK)], "a few miles from Belgrave Road")
lines_card("c52_ccrc.png", "2023", ["pardon application referred to the Criminal Cases Review Commission", "'as a potential miscarriage of justice'", "conviction: stands"])
doc("c53_score.png", "THE LETTERS SAID · THE BODY SHOWED", [("glass", "no glass"), ("poison", "no sign of poisoning"), ("the question", "did she agree to it?")], "our reading", hi=("did she agree to it?",))
C.title(P("t55_end.png"), "PRECINCT ARCHIVE", "The Ilford file is closed. The argument is not.")
