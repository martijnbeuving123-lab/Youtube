"""Crops of the downloaded pictures and newspaper pages into render-ready images. Arg: folder with the hi-res newspaper pages."""
import sys, os
from PIL import Image, ImageOps, ImageFilter, ImageFile
ImageFile.LOAD_TRUNCATED_IMAGES = True
P = sys.argv[1]; A = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets/img")
def cut(src, dst, box, up=1.0, blur=0, paper=True):
    im = Image.open(src).convert("RGB"); w, h = im.size
    im = im.crop((int(box[0]*w), int(box[1]*h), int(box[2]*w), int(box[3]*h)))
    if blur: im = im.filter(ImageFilter.GaussianBlur(blur))
    if paper: im = ImageOps.autocontrast(im.convert("L"), cutoff=(1, 3)).convert("RGB")
    if im.width < 1500: up = max(up, 1500/im.width) if up != 1.0 else up
    if up != 1.0: im = im.resize((int(im.width*up), int(im.height*up)), Image.LANCZOS)
    im.save(f"{A}/{dst}.jpg", quality=93)
pg = lambda k: f"{P}/{k}.jpg"
S = lambda n: f"{A}/{n}.jpg"
EW14, EW28, EW01 = pg("1906-11-14_sn83030193_3"), pg("1906-11-28_sn83030193_2"), pg("1906-12-01_sn83030193_8"); G, G2, G3 = S("glen1"), S("g2007661119"), S("g2007661121")
C = [  # source, name, box, paper?
 (G, "hotel_w", (.115, .02, .385, .95), 0), (G, "hotel_porch", (.17, .30, .32, .80), 0), (G, "hotel_crowd", (.10, .45, .26, .93), 0), (G, "hotel_road", (.005, .05, .22, .95), 0), (G, "steamer_dock", (.545, .35, .68, .92), 0), (G, "boathouse", (.63, .25, .85, .94), 0), (G, "lake_dock", (.80, .25, .99, .92), 0), (G, "lake_trees", (.41, .05, .495, .95), 0),
 (G2, "glen2_w", (.13, .20, .36, .80), 0), (G2, "launch", (.60, .30, .80, .80), 0), (G2, "lake_hill", (.70, .33, .935, .80), 0), (G2, "shore", (.505, .30, .72, .80), 0), (G2, "glen2_lawn", (.17, .48, .33, .79), 0), (G3, "lodge_w", (.14, .06, .43, .95), 0), (G3, "lodge_woods", (.51, .06, .79, .95), 0), (G3, "woods_lake", (.76, .06, .99, .95), 0),
 (S("g2016800978"), "fourthlake_w", (.04, .22, .95, .87), 0), (S("g2016803721"), "eaglebay_w", (.04, .24, .95, .90), 0), (S("g2016803721"), "eaglebay_hotel", (.28, .50, .70, .80), 0), (S("g2016817790"), "island_w", (.06, .28, .95, .90), 0),
 (S("raquette"), "raq_w", (.05, .30, .95, .92), 0), (S("antlers"), "antlers_w", (.04, .28, .95, .90), 0), (S("camp"), "camp_w", (.04, .22, .95, .86), 0), (S("camp"), "camp_boats", (.30, .52, .88, .92), 0), (S("raq2"), "raq2_w", (.04, .20, .95, .86), 0), (S("raq3"), "raq3_w", (.05, .22, .95, .88), 0), (S("lilypond"), "lily_w", (.05, .28, .95, .92), 0), (S("lilypond"), "lily_boat", (.22, .38, .68, .72), 0), (S("lilypond"), "lily_water", (.08, .62, .80, .97), 0), (S("nehasac"), "nehasac_w", (.05, .26, .95, .90), 0), (S("nehasac"), "nehasac_boat", (.58, .30, .98, .60), 0), (S("panther"), "panther_w", (.04, .36, .95, .96), 0), (S("panther"), "panther_boats", (.05, .64, .62, .98), 0), (S("raqdog"), "raqlake", (.06, .22, .95, .60), 0),
 (S("saranacst"), "station_w", (.04, .28, .95, .92), 0), (S("clearwater"), "clearwater_w", (.05, .06, .95, .88), 0), (S("clearwater"), "clearwater_deck", (.25, .22, .90, .70), 0), (S("carryrr"), "train_w", (.04, .05, .95, .84), 0), (S("carryrr"), "train_eng", (.45, .15, .85, .70), 0), (S("carryrr2"), "train2_w", (.08, .22, .97, .80), 0), (S("rrboat"), "train3_w", (.05, .06, .95, .86), 0), (S("syrtrain"), "syr_w", (.03, .06, .97, .80), 0),
 (S("herkmain"), "herk_w", (.04, .06, .96, .78), 0), (S("herkbridge"), "herkbr_w", (.03, .20, .97, .82), 0), (S("herksouth"), "herkmill_w", (.04, .10, .96, .84), 0), (S("jail2"), "jail_w", (.03, .06, .97, .86), 0), (S("jail2"), "jail_door", (.38, .06, .82, .72), 0), (S("salina"), "salina_w", (.03, .16, .97, .90), 0),
 (S("hotelutica"), "utica_w", (.08, .16, .90, .92), 0), (S("uticalobby"), "lobby_w", (.04, .28, .96, .96), 0), (S("oberlin"), "oberlin_w", (.10, .10, .48, .92), 0), (S("oberlin"), "oberlin_crowd", (.52, .40, .82, .92), 0), (S("hughes"), "hughes_w", (.04, .12, .96, .82), 0), (S("hughes"), "hughes_hats", (.05, .50, .95, .97), 0), (S("g2012646356"), "chair_w", (.05, .20, .92, .95), 0), (S("g2012646356"), "chair_near", (.33, .25, .63, .92), 0),
 (S("casesman"), "case_real", (.33, .44, .74, .72), 0), (S("casesman"), "case_near", (.36, .47, .60, .68), 0), (S("tennisdress"), "litho_racket", (.17, .44, .82, .78), 0), (S("waterlil"), "lilies_oars", (.05, .10, .97, .95), 0), (S("chateaugay"), "path_w", (.12, .30, .92, .95), 0), (S("paulsmith"), "smith_w", (.03, .30, .97, .90), 0),
 (S("racket_ink"), "racket_paper", (.02, .20, .98, .66), 1), (S("racket_ink"), "racket_ed", (.0, .0, 1, .36), 1), (S("boat_ink"), "boat_up", (.17, .16, .96, .80), 1), (S("boat_ink"), "boat_q", (.50, .18, .82, .66), 1),
 (EW28, "court_w", (.155, .125, .74, .355), 1), (EW28, "court_ward", (.35, .14, .57, .265), 1), (EW28, "court_family", (.24, .245, .50, .335), 1), (EW28, "court_boat", (.26, .155, .46, .265), 1), (EW28, "court_crowd", (.60, .19, .705, .345), 1), (EW28, "court_judge", (.155, .145, .36, .245), 1), (EW28, "court_gill", (.52, .165, .70, .27), 1), (EW28, "gill_three", (.27, .368, .60, .61), 1), (EW28, "gill_draw", (.375, .37, .55, .55), 1), (EW28, "ew_never", (.02, .03, .76, .39), 1),
 (EW14, "gill_seat", (.25, .365, .48, .558), 1), (EW14, "grace_ew", (.325, .10, .55, .42), 1), (EW14, "ew_fate", (.14, .045, .66, .30), 1),
 (pg("1906-12-28_sn91059411_3"), "pair_ew", (.365, .045, .665, .285), 1), (pg("1906-12-28_sn91059411_3"), "letters_head", (.09, .04, .60, .25), 1), (pg("1906-12-28_sn91059411_3"), "letters_page", (.09, .22, .60, .48), 1),
 (pg("1906-11-30_sn83030193_1"), "ew_confess", (0, .04, 1, .52), 1), (pg("1906-12-04_sn83030193_1"), "ew_jury", (0, 0, 1, .48), 1), (pg("1906-12-10_sn83030193_1"), "ew_innocent", (.055, .225, .275, .36), 1), (pg("1906-12-05_sn83030193_2"), "ew_chair", (.25, .045, .485, .16), 1), (pg("1906-12-01_sn83030193_1"), "ew_breaks", (.0, .205, .245, .325), 1),
 (S("chester"), "chester_f", (.02, .0, .98, .72), 0), (S("chester"), "chester_eyes", (.12, .22, .92, .52), 0), (S("chester"), "chester_full", (0, 0, 1, .80), 0), (S("grace"), "grace_f", (.02, .0, .98, .72), 0), (S("grace"), "grace_eyes", (.12, .22, .88, .50), 0), (S("grace"), "grace_full", (0, .02, 1, .82), 0), (S("grace"), "grace_lace", (.02, .52, .98, .95), 0)]
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    def go(c):
        try: cut(c[0], c[1], c[2], up=1.01, blur=(.8 if c[1].startswith(("chester", "grace_")) and c[1] != "grace_ew" else 0), paper=bool(c[3])); return None
        except Exception as e: return c[1], repr(e)
    with ProcessPoolExecutor(3) as ex: print([r for r in ex.map(go, C) if r])
