"""Credits: only what is used, plus the newspapers and portraits. Run after crops.py and make_edit.py."""
import json, os, re, sys
sys.path.insert(0, "tools"); import credits as cr
V = "videos/gillette"; C = cr.load(V)
for k in ("clearwater", "carryrr", "carryrr2", "rrboat"): C[k]["license"] = "Public domain (published in the United States 1911-1913, before 1931)"
C["waterlil"]["license"] = "Public domain (P. H. Emerson, 1886; died 1936)"
W = "https://commons.wikimedia.org/wiki/File:"
C["chester"] = {"title": "Chester Gillette, portrait, 1906", "page": W+"Chester-Gillete.jpg", "license": "Public domain", "artist": "", "credit": "Wikimedia Commons"}
C["grace"] = {"title": "Grace Brown, portrait, before 1906", "page": W+"Grace_brown_photo.jpg", "license": "Public domain", "artist": "", "credit": "Wikimedia Commons"}
PD = "Public domain (newspaper published in the United States before 1931)"; LN = "Library of Congress, Chronicling America"
idx = json.load(open(sys.argv[1]))
def paper(name, key, title): C[name] = {"title": title, "page": idx[key][2], "license": PD, "artist": "", "credit": LN}
for n, k, t in [("ew28", "1906-11-28_sn83030193_2", "The Evening World, 28 November 1906: court sketch by Mortimer, portraits of Gillette"), ("ew14", "1906-11-14_sn83030193_3", "The Evening World, 14 November 1906: Grace Brown; Gillette in court"), ("ew01", "1906-12-01_sn83030193_8", "The Evening World, 1 December 1906: editorial, drawings of the racket and the boat"), ("ew30", "1906-11-30_sn83030193_1", "The Evening World, 30 November 1906"), ("ew04", "1906-12-04_sn83030193_1", "The Evening World, 4 December 1906"), ("letters", "1906-12-28_sn91059411_3", "Grace Brown to Chester Gillette, Kanabec County Times, 28 December 1906"), ("letters2", "1906-12-27_sn87057928_3", "Grace Brown to Chester Gillette, Audubon Republican, 27 December 1906"), ("kennebec", "1908-03-31_sn82014248_1", "Daily Kennebec Journal, 31 March 1908")] + [("sun"+k[5:7]+k[8:10]+k[-1], k, "The Sun, New York, "+k[:10]) for k in ("1906-07-15_sn83030272_1", "1906-11-20_sn83030272_2", "1906-11-22_sn83030272_1", "1906-11-22_sn83030272_2", "1906-11-23_sn83030272_6", "1906-11-29_sn83030272_5", "1906-12-01_sn83030272_2", "1906-12-05_sn83030272_1", "1906-12-05_sn83030272_2")]: paper(n, k, t)
C["racket_photo"] = {"title": "Kumagae [tennis], about 1915 (racket only, cut out, retouched)", "page": "https://www.loc.gov/item/2014702617/", "license": "No known restrictions on publication", "artist": "Bain News Service", "credit": "Library of Congress, Prints & Photographs Division"}
sys.argv = ["x", "."]; sys.path.insert(0, V); import crops
for src, name, *_ in crops.C:  # every crop carries the credit of its source
    b = os.path.basename(src)[:-4]; k = {"1906-11-28_sn83030193_2": "ew28", "1906-11-14_sn83030193_3": "ew14", "1906-12-01_sn83030193_8": "ew01", "racket_ink": "ew01", "boat_ink": "ew01", "1906-11-30_sn83030193_1": "ew30", "1906-12-04_sn83030193_1": "ew04", "1906-12-28_sn91059411_3": "letters"}.get(b, b)
    if k in C: C[name] = dict(C[k], title=C[k]["title"]+" (detail)")
cr.save(V, C); print(len(C), "credits;", len({c["page"] for c in C.values()}), "different sources")
