"""Builds edit.json for Percy Lefroy Mapleton (v2 live style). Run: python3 videos/lefroy/make_edit.py"""
import json, os
I = lambda n: f"assets/img/{n}.jpg"
SRC = "Brighton railway tragedy: notes in court, 1881 · Wellcome Collection"
def D(head, lines, hi="", circle="", foot="our card"):
    return {"anim": {"kind": "doc", "head": head, "lines": lines, "hi": hi, "circle": circle, "foot": foot}}
def B(text, sub=""): return {"anim": {"kind": "big", "text": text, "sub": sub}}
def T(text, sub): return {"anim": {"kind": "title", "text": text, "sub": sub}}
F = "assets/footage/"
CAP = {
 "lefroy_trial": SRC, "lefroy_dock": f"Percy Lefroy Mapleton in the dock · {SRC}", "lefroy_face": f"Percy Lefroy Mapleton · {SRC}",
 "mrs_gold": f"Mrs Gold, the widow, in the witness box · {SRC}", "mr_hall": f"Mr Hall, surgeon · {SRC}",
 "carriage_sketch": f"'The Carriage' · {SRC}", "judge": f"the judge, Lord Coleridge · {SRC}",
 "defence": f"Montagu Williams, for the defence · {SRC}", "prosecution": f"for the prosecution · {SRC}",
 "prosecution2": f"for the prosecution · {SRC}", "jury": f"the jury · {SRC}", "court": f"the court at Maidstone · {SRC}",
 "croydon_train": "a train on the London and Croydon Railway · lithograph · illustrative · Wellcome Collection",
 "summit_tunnel": "a locomotive leaving a tunnel · lithograph · illustrative · Wellcome Collection",
 "foxwood_tunnel": "a railway tunnel mouth · lithograph · illustrative · Wellcome Collection",
 "constables_telegraph": "police constables sending a telegraph report · engraving · Wellcome Collection",
 "station_porters": "porters on a railway platform · wood engraving · illustrative · Wellcome Collection",
 "pullman_interior": "a railway carriage interior, c. 1880 · photograph · illustrative · Wellcome Collection",
 "brighton_beach": "Brighton beach · lithograph · Wellcome Collection",
 "southwark_bridge": "Southwark and London Bridge · etching · illustrative · Wellcome Collection",
 "express_loco": "an express locomotive · lithograph · illustrative · Wellcome Collection",
 "two_trains": "passenger trains · engraving · illustrative · Wellcome Collection",
 "pawnbroker": "a London pawnbroker's counter · engraving · illustrative · Wellcome Collection",
 "wentworth_st": "an East End street · illustrative · Wellcome Collection",
 "newgate": "a London gaol · engraving · illustrative · Wellcome Collection",
}
FCAP = {F + "tunnel.mp4": "a train in a tunnel, 1898 · illustrative · Library of Congress",
        F + "line.mp4": "a railway line, 1898 · illustrative · Library of Congress",
        F + "train_pass.mp4": "a passing train, 1898 · illustrative · Library of Congress",
        F + "train_arrive.mp4": "a train arriving, 1897 · illustrative · Library of Congress",
        F + "london_crowd.mp4": "a London crowd, 1910 · illustrative · Library of Congress",
        F + "london_carriage.mp4": "a London street, 1910 · illustrative · Library of Congress"}
