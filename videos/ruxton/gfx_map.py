"""Schematic map Lancaster -> Moffat (ours; positions approximate, not to scale)."""
from gfx_lib import *

PLACES = {"Lancaster": (-2.80, 54.05), "Kendal": (-2.75, 54.33), "Penrith": (-2.75, 54.66), "Carlisle": (-2.93, 54.89),
          "Gretna": (-3.07, 54.99), "Moffat": (-3.44, 55.33), "Edinburgh": (-3.19, 55.95), "Morecambe": (-2.87, 54.07),
          "Glasgow": (-4.25, 55.86), "Gardenholme Linn": (-3.40, 55.38)}
# rough west coast line (lon, lat), schematic
COAST = [(-3.05, 53.75), (-3.0, 54.0), (-2.9, 54.15), (-3.2, 54.1), (-3.4, 54.35), (-3.6, 54.6), (-3.35, 54.85), (-3.3, 54.95),
         (-3.6, 54.9), (-4.4, 54.85), (-4.9, 54.7), (-5.1, 55.0), (-4.85, 55.4), (-4.65, 55.6), (-4.9, 55.9)]


def xy(lon, lat):
    x = 260 + (lon + 5.2) / 3.0 * 1400
    y = 980 - (lat - 53.7) / 2.4 * 860
    return x, y


def map_card(name, show, route=None, title="", hi=None, foot="schematic · positions approximate"):
    img, d = canvas()
    if title:
        label(d, title, 70)
    d.text(xy(-4.6, 54.3), "Irish Sea", font=font(SERIF_I, 40), fill=(90, 100, 110))
    d.line([xy(-3.6, 54.97), xy(-3.05, 55.0), xy(-2.6, 55.15), xy(-2.2, 55.5), xy(-2.0, 55.8)], fill=(90, 86, 80), width=3)
    d.text((xy(-2.4, 55.2)[0], xy(-2.4, 55.2)[1]), "SCOTLAND", font=font(MONO_B, 34), fill=DIM)
    d.text((xy(-2.4, 54.5)[0], xy(-2.4, 54.5)[1]), "ENGLAND", font=font(MONO_B, 34), fill=DIM)
    if route:
        rp = [xy(*PLACES[r]) for r in route]
        d.line(rp, fill=ACCENT, width=8)
    for n in show:
        x, y = xy(*PLACES[n])
        col = ACCENT if n == hi else INK
        d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=col)
        d.text((x + 26, y - 30), n, font=font(SERIF_B, 50), fill=col)
    centered(d, 1010, foot, font(SERIF_I, 30), DIM)
    save(img, name)
